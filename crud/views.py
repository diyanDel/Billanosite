from django.core.paginator import Paginator
from django.http import JsonResponse, HttpResponse
from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from .models import Genders, Users, Residents, Blotter, Officials, Announcements, CertificateRequest
from django.contrib.auth.hashers import make_password


# ─────────────────────────────────────────
# GENDER VIEWS
# ─────────────────────────────────────────

@login_required(login_url='/login')
def gender_list(request):
    try:
        genders = Genders.objects.all()
        data = {'genders': genders}
        return render(request, 'gender/GendersList.html', data)
    except Exception as e:
        return HttpResponse(f'Error occured during load genders: {e}')


@login_required(login_url='/login')
def add_gender(request):
    try:
        if request.method == 'POST':
            gender = request.POST.get('gender')
            Genders.objects.create(gender=gender).save()
            messages.success(request, 'Gender added successfully!')
            return redirect('/gender/list')
        else:
            return render(request, 'gender/AddGender.html')
    except Exception as e:
        return HttpResponse(f'Error occured during add gender {e}')


@login_required(login_url='/login')
def edit_gender(request, genderId):
    try:
        genderObj = Genders.objects.get(pk=genderId)
        if request.method == 'POST':
            genderObj.gender = request.POST.get('gender')
            genderObj.save()
            messages.success(request, 'Gender updated successfully!')
        data = {'gender': genderObj}
        return render(request, 'gender/EditGender.html', data)
    except Exception as e:
        return HttpResponse(f'Error occured during edit gender: {e}')


@login_required(login_url='/login')
def delete_gender(request, genderId):
    try:
        genderObj = Genders.objects.get(pk=genderId)
        if request.method == 'POST':
            genderObj.delete()
            messages.success(request, 'Gender deleted successfully!')
        return redirect('/gender/list')
    except Exception as e:
        return HttpResponse(f'Error occured during delete gender: {e}')


# ─────────────────────────────────────────
# USER VIEWS
# ─────────────────────────────────────────

@login_required(login_url='/login')
def user_list(request):
    try:
        return render(request, 'user/UsersList.html')
    except Exception as e:
        return HttpResponse(f'Error occured during load users {e}')


@login_required(login_url='/login')
def user_list_api(request):
    try:
        page   = int(request.GET.get('page', 1))
        search = request.GET.get('search', '').strip()
        users  = Users.objects.select_related('gender')
        if search:
            users = users.filter(full_name__icontains=search)      | \
                    users.filter(gender__gender__icontains=search)  | \
                    users.filter(address__icontains=search)         | \
                    users.filter(contact_number__icontains=search)  | \
                    users.filter(email__icontains=search)
        paginator = Paginator(users, 10)
        page_obj  = paginator.get_page(page)
        data = {
            'users': [
                {
                    'user_id'        : u.user_id,
                    'full_name'      : u.full_name,
                    'gender'         : u.gender.gender if u.gender else '',
                    'birth_date'     : str(u.birth_date),
                    'address'        : u.address,
                    'contact_number' : u.contact_number,
                    'email'          : u.email,
                    'profile_picture': u.profile_picture.url if u.profile_picture else None,
                }
                for u in page_obj
            ],
            'has_next': page_obj.has_next(),
            'page'    : page,
        }
        return JsonResponse(data)
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)


@login_required(login_url='/login')
def add_user(request):
    try:
        genders = Genders.objects.all()
        if request.method == 'POST':
            fullName        = request.POST.get('full_name')
            gender          = request.POST.get('gender')
            birthDate       = request.POST.get('birth_date')
            address         = request.POST.get('address')
            contactNumber   = request.POST.get('contact_number')
            email           = request.POST.get('email')
            username        = request.POST.get('username')
            password        = request.POST.get('password')
            confirmPassword = request.POST.get('confirm_password')
            if password != confirmPassword:
                return render(request, 'user/AddUser.html', {
                    'genders': genders, 'form_data': request.POST,
                    'error': 'Passwords do not match!',
                })
            if Users.objects.filter(user_name=username).exists():
                return render(request, 'user/AddUser.html', {
                    'genders': genders, 'form_data': request.POST,
                    'error': 'Username is already taken.',
                })
            if email and Users.objects.filter(email=email).exists():
                return render(request, 'user/AddUser.html', {
                    'genders': genders, 'form_data': request.POST,
                    'error': 'An account with this email already exists.',
                })
            if Users.objects.filter(contact_number=contactNumber).exists():
                return render(request, 'user/AddUser.html', {
                    'genders': genders, 'form_data': request.POST,
                    'error': 'This contact number is already registered.',
                })
            newUser = Users(
                full_name=fullName, gender=Genders.objects.get(pk=gender),
                birth_date=birthDate, address=address,
                contact_number=contactNumber, email=email,
                user_name=username, password=make_password(password)
            )
            if request.FILES.get('profile_picture'):
                newUser.profile_picture = request.FILES['profile_picture']
            newUser.save()
            messages.success(request, 'User added successfully!')
            return redirect('/user/list')
        return render(request, 'user/AddUser.html', {'genders': genders})
    except Exception as e:
        return HttpResponse(f'Error occured during add user: {e}')


@login_required(login_url='/login')
def edit_user(request, user_id):
    try:
        userObj = Users.objects.get(pk=user_id)
        genders = Genders.objects.all()
        if request.method == 'POST':
            userObj.full_name      = request.POST.get('full_name')
            userObj.gender         = Genders.objects.get(pk=request.POST.get('gender'))
            userObj.birth_date     = request.POST.get('birth_date')
            userObj.address        = request.POST.get('address')
            userObj.contact_number = request.POST.get('contact_number')
            userObj.email          = request.POST.get('email')
            if request.FILES.get('profile_picture'):
                userObj.profile_picture = request.FILES['profile_picture']
            userObj.save()
            messages.success(request, 'User updated successfully!')
            return redirect('/user/list')
        return render(request, 'user/EditUser.html', {'user': userObj, 'genders': genders})
    except Exception as e:
        return HttpResponse(f'Error occured during edit user: {e}')


@login_required(login_url='/login')
def delete_user(request, user_id):
    try:
        page    = request.GET.get('page', 1)
        userObj = Users.objects.get(pk=user_id)
        userObj.delete()
        messages.success(request, 'User deleted successfully!')
        return redirect(f'/user/list?page={page}')
    except Exception as e:
        return HttpResponse(f'Error occured during delete user: {e}')


@login_required(login_url='/login')
def delete_user_picture(request, user_id):
    try:
        userObj = Users.objects.get(pk=user_id)
        if userObj.profile_picture:
            userObj.profile_picture.delete()
            userObj.profile_picture = None
            userObj.save()
            messages.success(request, 'Profile picture removed successfully!')
        return redirect(f'/user/edit/{user_id}')
    except Exception as e:
        return HttpResponse(f'Error occured during delete user picture: {e}')


# ─────────────────────────────────────────
# RESIDENT VIEWS
# ─────────────────────────────────────────

@login_required(login_url='/login')
def resident_list(request):
    try:
        return render(request, 'resident/ResidentsList.html')
    except Exception as e:
        return HttpResponse(f'Error: {e}')


@login_required(login_url='/login')
def resident_list_api(request):
    try:
        page      = int(request.GET.get('page', 1))
        search    = request.GET.get('search', '').strip()
        residents = Residents.objects.select_related('gender')
        if search:
            residents = residents.filter(full_name__icontains=search) | \
                        residents.filter(purok__icontains=search)      | \
                        residents.filter(address__icontains=search)
        paginator = Paginator(residents, 10)
        page_obj  = paginator.get_page(page)
        data = {
            'residents': [
                {
                    'resident_id'   : r.resident_id,
                    'full_name'     : r.full_name,
                    'gender'        : r.gender.gender if r.gender else '',
                    'birth_date'    : str(r.birth_date),
                    'civil_status'  : r.civil_status,
                    'address'       : r.address,
                    'purok'         : r.purok,
                    'contact_number': r.contact_number,
                    'occupation'    : r.occupation,
                    'is_voter'      : r.is_voter,
                }
                for r in page_obj
            ],
            'has_next': page_obj.has_next(),
            'page'    : page,
        }
        return JsonResponse(data)
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)


@login_required(login_url='/login')
def add_resident(request):
    try:
        genders = Genders.objects.all()
        if request.method == 'POST':
            Residents.objects.create(
                full_name      = request.POST.get('full_name'),
                birth_date     = request.POST.get('birth_date'),
                gender         = Genders.objects.get(pk=request.POST.get('gender')),
                civil_status   = request.POST.get('civil_status'),
                address        = request.POST.get('address'),
                purok          = request.POST.get('purok'),
                contact_number = request.POST.get('contact_number'),
                occupation     = request.POST.get('occupation'),
                is_voter       = request.POST.get('is_voter') == 'on',
            )
            messages.success(request, 'Resident added successfully!')
            return redirect('/resident/list')
        return render(request, 'resident/AddResident.html', {'genders': genders})
    except Exception as e:
        return HttpResponse(f'Error: {e}')


@login_required(login_url='/login')
def edit_resident(request, resident_id):
    try:
        residentObj = Residents.objects.get(pk=resident_id)
        genders     = Genders.objects.all()
        if request.method == 'POST':
            residentObj.full_name      = request.POST.get('full_name')
            residentObj.birth_date     = request.POST.get('birth_date')
            residentObj.gender         = Genders.objects.get(pk=request.POST.get('gender'))
            residentObj.civil_status   = request.POST.get('civil_status')
            residentObj.address        = request.POST.get('address')
            residentObj.purok          = request.POST.get('purok')
            residentObj.contact_number = request.POST.get('contact_number')
            residentObj.occupation     = request.POST.get('occupation')
            residentObj.is_voter       = request.POST.get('is_voter') == 'on'
            residentObj.save()
            messages.success(request, 'Resident updated successfully!')
            return redirect('/resident/list')
        return render(request, 'resident/EditResident.html', {
            'resident': residentObj,
            'genders' : genders
        })
    except Exception as e:
        return HttpResponse(f'Error: {e}')


@login_required(login_url='/login')
def delete_resident(request, resident_id):
    try:
        Residents.objects.get(pk=resident_id).delete()
        messages.success(request, 'Resident deleted successfully!')
        return redirect('/resident/list')
    except Exception as e:
        return HttpResponse(f'Error: {e}')


# ─────────────────────────────────────────
# BLOTTER VIEWS
# ─────────────────────────────────────────

@login_required(login_url='/login')
def blotter_list(request):
    try:
        return render(request, 'blotter/BlotterList.html')
    except Exception as e:
        return HttpResponse(f'Error: {e}')


@login_required(login_url='/login')
def blotter_list_api(request):
    try:
        page     = int(request.GET.get('page', 1))
        search   = request.GET.get('search', '').strip()
        blotters = Blotter.objects.select_related('complainant', 'respondent').order_by('-created_at')
        if search:
            blotters = blotters.filter(complainant__full_name__icontains=search) | \
                       blotters.filter(respondent__full_name__icontains=search)  | \
                       blotters.filter(status__icontains=search)
        paginator = Paginator(blotters, 10)
        page_obj  = paginator.get_page(page)
        data = {
            'blotters': [
                {
                    'blotter_id'      : b.blotter_id,
                    'complainant'     : b.complainant.full_name if b.complainant else '—',
                    'respondent'      : b.respondent.full_name if b.respondent else '—',
                    'incident_details': b.incident_details,
                    'incident_date'   : str(b.incident_date),
                    'status'          : b.status,
                }
                for b in page_obj
            ],
            'has_next': page_obj.has_next(),
            'page'    : page,
        }
        return JsonResponse(data)
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)


@login_required(login_url='/login')
def add_blotter(request):
    try:
        residents = Residents.objects.all()
        if request.method == 'POST':
            Blotter.objects.create(
                complainant      = Residents.objects.get(pk=request.POST.get('complainant')),
                respondent       = Residents.objects.get(pk=request.POST.get('respondent')),
                incident_details = request.POST.get('incident_details'),
                incident_date    = request.POST.get('incident_date'),
                status           = request.POST.get('status'),
            )
            messages.success(request, 'Blotter record added successfully!')
            return redirect('/blotter/list')
        return render(request, 'blotter/AddBlotter.html', {'residents': residents})
    except Exception as e:
        return HttpResponse(f'Error: {e}')


@login_required(login_url='/login')
def edit_blotter(request, blotter_id):
    try:
        blotterObj = Blotter.objects.get(pk=blotter_id)
        residents  = Residents.objects.all()
        if request.method == 'POST':
            blotterObj.complainant      = Residents.objects.get(pk=request.POST.get('complainant'))
            blotterObj.respondent       = Residents.objects.get(pk=request.POST.get('respondent'))
            blotterObj.incident_details = request.POST.get('incident_details')
            blotterObj.incident_date    = request.POST.get('incident_date')
            blotterObj.status           = request.POST.get('status')
            blotterObj.save()
            messages.success(request, 'Blotter record updated successfully!')
            return redirect('/blotter/list')
        return render(request, 'blotter/EditBlotter.html', {
            'blotter'  : blotterObj,
            'residents': residents
        })
    except Exception as e:
        return HttpResponse(f'Error: {e}')


@login_required(login_url='/login')
def delete_blotter(request, blotter_id):
    try:
        Blotter.objects.get(pk=blotter_id).delete()
        messages.success(request, 'Blotter record deleted successfully!')
        return redirect('/blotter/list')
    except Exception as e:
        return HttpResponse(f'Error: {e}')


# ─────────────────────────────────────────
# OFFICIALS VIEWS
# ─────────────────────────────────────────

@login_required(login_url='/login')
def officials_list(request):
    try:
        return render(request, 'officials/OfficialsList.html')
    except Exception as e:
        return HttpResponse(f'Error: {e}')


@login_required(login_url='/login')
def officials_list_api(request):
    try:
        page      = int(request.GET.get('page', 1))
        search    = request.GET.get('search', '').strip()
        officials = Officials.objects.select_related('resident').order_by('position')
        if search:
            officials = officials.filter(resident__full_name__icontains=search) | \
                        officials.filter(position__icontains=search)             | \
                        officials.filter(status__icontains=search)
        paginator = Paginator(officials, 10)
        page_obj  = paginator.get_page(page)
        data = {
            'officials': [
                {
                    'official_id': o.official_id,
                    'full_name'  : o.resident.full_name if o.resident else '—',
                    'position'   : o.position,
                    'term_start' : str(o.term_start),
                    'term_end'   : str(o.term_end),
                    'status'     : o.status,
                }
                for o in page_obj
            ],
            'has_next': page_obj.has_next(),
            'page'    : page,
        }
        return JsonResponse(data)
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)


@login_required(login_url='/login')
def add_official(request):
    try:
        residents = Residents.objects.all()
        if request.method == 'POST':
            Officials.objects.create(
                resident   = Residents.objects.get(pk=request.POST.get('resident')),
                position   = request.POST.get('position'),
                term_start = request.POST.get('term_start'),
                term_end   = request.POST.get('term_end'),
                status     = request.POST.get('status'),
            )
            messages.success(request, 'Official added successfully!')
            return redirect('/officials/list')
        return render(request, 'officials/AddOfficial.html', {'residents': residents})
    except Exception as e:
        return HttpResponse(f'Error: {e}')


@login_required(login_url='/login')
def edit_official(request, official_id):
    try:
        officialObj = Officials.objects.get(pk=official_id)
        residents   = Residents.objects.all()
        if request.method == 'POST':
            officialObj.resident   = Residents.objects.get(pk=request.POST.get('resident'))
            officialObj.position   = request.POST.get('position')
            officialObj.term_start = request.POST.get('term_start')
            officialObj.term_end   = request.POST.get('term_end')
            officialObj.status     = request.POST.get('status')
            officialObj.save()
            messages.success(request, 'Official updated successfully!')
            return redirect('/officials/list')
        return render(request, 'officials/EditOfficial.html', {
            'official' : officialObj,
            'residents': residents
        })
    except Exception as e:
        return HttpResponse(f'Error: {e}')


@login_required(login_url='/login')
def delete_official(request, official_id):
    try:
        Officials.objects.get(pk=official_id).delete()
        messages.success(request, 'Official deleted successfully!')
        return redirect('/officials/list')
    except Exception as e:
        return HttpResponse(f'Error: {e}')


# ─────────────────────────────────────────
# ANNOUNCEMENTS VIEWS
# ─────────────────────────────────────────

@login_required(login_url='/login')
def announcements_list(request):
    try:
        return render(request, 'announcements/AnnouncementsList.html')
    except Exception as e:
        return HttpResponse(f'Error: {e}')


@login_required(login_url='/login')
def announcements_list_api(request):
    try:
        page          = int(request.GET.get('page', 1))
        search        = request.GET.get('search', '').strip()
        announcements = Announcements.objects.select_related('posted_by').order_by('-created_at')
        if search:
            announcements = announcements.filter(title__icontains=search)    | \
                            announcements.filter(category__icontains=search) | \
                            announcements.filter(content__icontains=search)
        paginator = Paginator(announcements, 10)
        page_obj  = paginator.get_page(page)
        data = {
            'announcements': [
                {
                    'announcement_id': a.announcement_id,
                    'title'          : a.title,
                    'category'       : a.category,
                    'content'        : a.content[:100] + '...' if len(a.content) > 100 else a.content,
                    'posted_by'      : a.posted_by.full_name if a.posted_by else '—',
                    'created_at'     : a.created_at.strftime('%b %d, %Y'),
                }
                for a in page_obj
            ],
            'has_next': page_obj.has_next(),
            'page'    : page,
        }
        return JsonResponse(data)
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)


@login_required(login_url='/login')
def add_announcement(request):
    try:
        officials = Officials.objects.select_related('resident').filter(status='Active')
        if request.method == 'POST':
            Announcements.objects.create(
                title     = request.POST.get('title'),
                content   = request.POST.get('content'),
                category  = request.POST.get('category'),
                posted_by = Residents.objects.get(pk=request.POST.get('posted_by')),
            )
            messages.success(request, 'Announcement posted successfully!')
            return redirect('/announcements/list')
        return render(request, 'announcements/AddAnnouncement.html', {'officials': officials})
    except Exception as e:
        return HttpResponse(f'Error: {e}')


@login_required(login_url='/login')
def edit_announcement(request, announcement_id):
    try:
        announcementObj = Announcements.objects.get(pk=announcement_id)
        officials       = Officials.objects.select_related('resident').filter(status='Active')
        if request.method == 'POST':
            announcementObj.title     = request.POST.get('title')
            announcementObj.content   = request.POST.get('content')
            announcementObj.category  = request.POST.get('category')
            announcementObj.posted_by = Residents.objects.get(pk=request.POST.get('posted_by'))
            announcementObj.save()
            messages.success(request, 'Announcement updated successfully!')
            return redirect('/announcements/list')
        return render(request, 'announcements/EditAnnouncement.html', {
            'announcement': announcementObj,
            'officials'   : officials
        })
    except Exception as e:
        return HttpResponse(f'Error: {e}')


@login_required(login_url='/login')
def delete_announcement(request, announcement_id):
    try:
        Announcements.objects.get(pk=announcement_id).delete()
        messages.success(request, 'Announcement deleted successfully!')
        return redirect('/announcements/list')
    except Exception as e:
        return HttpResponse(f'Error: {e}')


# ─────────────────────────────────────────
# DASHBOARD VIEWS
# ─────────────────────────────────────────

@login_required(login_url='/login')
def dashboard(request):
    try:
        return render(request, 'dashboard/Dashboard.html')
    except Exception as e:
        return HttpResponse(f'Error: {e}')


@login_required(login_url='/login')
def dashboard_api(request):
    try:
        from django.db.models import Count
        total_residents     = Residents.objects.count()
        total_blotters      = Blotter.objects.count()
        total_officials     = Officials.objects.count()
        total_announcements = Announcements.objects.count()
        total_certificates  = CertificateRequest.objects.count()
        pending_certificates= CertificateRequest.objects.filter(status='Pending').count()
        open_blotters       = Blotter.objects.filter(status='Open').count()
        registered_voters   = Residents.objects.filter(is_voter=True).count()
        male_count          = Residents.objects.filter(gender__gender__icontains='male').exclude(gender__gender__icontains='fe').count()
        female_count        = Residents.objects.filter(gender__gender__icontains='female').count()
        civil_status_data   = list(
            Residents.objects.values('civil_status')
            .annotate(count=Count('civil_status'))
            .order_by('civil_status')
        )
        recent_blotters = list(
            Blotter.objects.select_related('complainant', 'respondent')
            .order_by('-created_at')[:5]
            .values('blotter_id', 'complainant__full_name', 'respondent__full_name', 'status', 'incident_date')
        )
        recent_announcements = list(
            Announcements.objects.select_related('posted_by')
            .order_by('-created_at')[:5]
            .values('announcement_id', 'title', 'category', 'posted_by__full_name')
        )
        data = {
            'total_residents'     : total_residents,
            'total_blotters'      : total_blotters,
            'total_officials'     : total_officials,
            'total_announcements' : total_announcements,
            'total_certificates'  : total_certificates,
            'pending_certificates': pending_certificates,
            'open_blotters'       : open_blotters,
            'registered_voters'   : registered_voters,
            'male_count'          : male_count,
            'female_count'        : female_count,
            'civil_status_data'   : civil_status_data,
            'recent_blotters'     : recent_blotters,
            'recent_announcements': recent_announcements,
        }
        return JsonResponse(data)
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)


# ─────────────────────────────────────────
# AUTH VIEWS
# ─────────────────────────────────────────

def login_view(request):
    try:
        if request.user.is_authenticated:
            return redirect('/dashboard')
        if request.method == 'POST':
            username = request.POST.get('username')
            password = request.POST.get('password')
            user     = authenticate(request, username=username, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, f'Welcome back, {user.username}! 👋')
                return redirect('/dashboard')
            else:
                return render(request, 'auth/Login.html', {
                    'error': 'Invalid username or password.'
                })
        return render(request, 'auth/Login.html')
    except Exception as e:
        return HttpResponse(f'Error: {e}')


def logout_view(request):
    messages.success(request, 'You have been logged out successfully.')
    logout(request)
    return redirect('/login')

# ─────────────────────────────────────────
# RESIDENT PORTAL VIEWS
# ─────────────────────────────────────────

def resident_register(request):
    try:
        genders = Genders.objects.all()
        if request.method == 'POST':
            full_name      = request.POST.get('full_name')
            birth_date     = request.POST.get('birth_date')
            gender_id      = request.POST.get('gender')
            civil_status   = request.POST.get('civil_status')
            address        = request.POST.get('address')
            purok          = request.POST.get('purok')
            contact_number = request.POST.get('contact_number')
            occupation     = request.POST.get('occupation')
            username       = request.POST.get('username')
            password       = request.POST.get('password')
            confirm        = request.POST.get('confirm_password')

            if password != confirm:
                return render(request, 'resident_portal/Register.html', {
                    'genders': genders,
                    'error'  : 'Passwords do not match!'
                })

            if Residents.objects.filter(username=username).exists():
                return render(request, 'resident_portal/Register.html', {
                    'genders': genders,
                    'error'  : 'Username is already taken!'
                })

            Residents.objects.create(
                full_name      = full_name,
                birth_date     = birth_date,
                gender         = Genders.objects.get(pk=gender_id),
                civil_status   = civil_status,
                address        = address,
                purok          = purok,
                contact_number = contact_number,
                occupation     = occupation,
                username       = username,
                password       = make_password(password),
            )
            return redirect('/resident/login?registered=1')
        return render(request, 'resident_portal/Register.html', {'genders': genders})
    except Exception as e:
        return HttpResponse(f'Error: {e}')


def resident_login_view(request):
    try:
        if request.session.get('resident_id'):
            return redirect('/resident/portal')
        registered = request.GET.get('registered')
        if request.method == 'POST':
            username = request.POST.get('username')
            password = request.POST.get('password')
            try:
                resident = Residents.objects.get(username=username)
                from django.contrib.auth.hashers import check_password
                if check_password(password, resident.password):
                    request.session['resident_id']   = resident.resident_id
                    request.session['resident_name'] = resident.full_name
                    return redirect('/resident/portal')
                else:
                    return render(request, 'resident_portal/Login.html', {
                        'error': 'Invalid username or password.'
                    })
            except Residents.DoesNotExist:
                return render(request, 'resident_portal/Login.html', {
                    'error': 'Invalid username or password.'
                })
        return render(request, 'resident_portal/Login.html', {
            'registered': registered
        })
    except Exception as e:
        return HttpResponse(f'Error: {e}')


def resident_logout_view(request):
    request.session.flush()
    return redirect('/resident/login')


def resident_portal(request):
    try:
        resident_id = request.session.get('resident_id')
        if not resident_id:
            return redirect('/resident/login')
        resident      = Residents.objects.get(pk=resident_id)
        announcements = Announcements.objects.order_by('-created_at')[:5]
        return render(request, 'resident_portal/Portal.html', {
            'resident'     : resident,
            'announcements': announcements,
        })
    except Exception as e:
        return HttpResponse(f'Error: {e}')


def resident_portal_profile(request):
    try:
        resident_id = request.session.get('resident_id')
        if not resident_id:
            return redirect('/resident/login')
        resident = Residents.objects.get(pk=resident_id)
        return render(request, 'resident_portal/Profile.html', {
            'resident': resident,
        })
    except Exception as e:
        return HttpResponse(f'Error: {e}')
    
# ─────────────────────────────────────────
# CERTIFICATE REQUEST VIEWS
# ─────────────────────────────────────────

def request_certificate(request):
    try:
        resident_id = request.session.get('resident_id')
        if not resident_id:
            return redirect('/resident/login')
        resident = Residents.objects.get(pk=resident_id)
        if request.method == 'POST':
            CertificateRequest.objects.create(
                resident         = resident,
                certificate_type = request.POST.get('certificate_type'),
                purpose          = request.POST.get('purpose'),
            )
            return redirect('/resident/certificate/list?success=1')
        return render(request, 'resident_portal/RequestCertificate.html', {
            'resident': resident
        })
    except Exception as e:
        return HttpResponse(f'Error: {e}')


def my_certificates(request):
    try:
        resident_id = request.session.get('resident_id')
        if not resident_id:
            return redirect('/resident/login')
        resident     = Residents.objects.get(pk=resident_id)
        certificates = CertificateRequest.objects.filter(
            resident=resident
        ).order_by('-created_at')
        return render(request, 'resident_portal/MyCertificates.html', {
            'resident'    : resident,
            'certificates': certificates,
        })
    except Exception as e:
        return HttpResponse(f'Error: {e}')


@login_required(login_url='/login')
def admin_certificates(request):
    try:
        return render(request, 'certificates/CertificateList.html')
    except Exception as e:
        return HttpResponse(f'Error: {e}')


@login_required(login_url='/login')
def admin_certificates_api(request):
    try:
        page     = int(request.GET.get('page', 1))
        search   = request.GET.get('search', '').strip()
        status   = request.GET.get('status', '').strip()
        requests = CertificateRequest.objects.select_related('resident').order_by('-created_at')

        if search:
            requests = requests.filter(
                resident__full_name__icontains=search
            ) | requests.filter(
                certificate_type__icontains=search
            )
        if status:
            requests = requests.filter(status=status)

        paginator = Paginator(requests, 10)
        page_obj  = paginator.get_page(page)

        data = {
            'requests': [
                {
                    'request_id'      : r.request_id,
                    'resident'        : r.resident.full_name,
                    'certificate_type': r.certificate_type,
                    'purpose'         : r.purpose,
                    'status'          : r.status,
                    'remarks'         : r.remarks or '—',
                    'created_at'      : r.created_at.strftime('%b %d, %Y'),
                }
                for r in page_obj
            ],
            'has_next': page_obj.has_next(),
            'page'    : page,
        }
        return JsonResponse(data)
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)


@login_required(login_url='/login')
def approve_certificate(request, request_id):
    try:
        cert = CertificateRequest.objects.get(pk=request_id)
        cert.status  = 'Approved'
        cert.remarks = request.POST.get('remarks', 'Your certificate is ready for pickup.')
        cert.save()
        messages.success(request, 'Certificate approved successfully!')
        return redirect('/admin/certificates')
    except Exception as e:
        return HttpResponse(f'Error: {e}')


@login_required(login_url='/login')
def reject_certificate(request, request_id):
    try:
        cert = CertificateRequest.objects.get(pk=request_id)
        cert.status  = 'Rejected'
        cert.remarks = request.POST.get('remarks', 'Your request has been rejected.')
        cert.save()
        messages.success(request, 'Certificate rejected.')
        return redirect('/admin/certificates')
    except Exception as e:
        return HttpResponse(f'Error: {e}')