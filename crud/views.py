from django.core.paginator import Paginator  # ADD THIS
from django.http import JsonResponse         # ADD THIS
from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.contrib import messages
from .models import Genders, Users
from django.contrib.auth.hashers import make_password

def gender_list(request):
    try:
        genders = Genders.objects.all()
        data = {
            'genders': genders
        }
        return render(request, 'gender/GendersList.html', data)
    except Exception as e:
        return HttpResponse(f'Error occured during load genders: {e}')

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

def edit_gender(request, genderId):
    try:
        genderObj = Genders.objects.get(pk=genderId)

        if request.method == 'POST':
            gender = request.POST.get('gender')
            genderObj.gender = gender
            genderObj.save()
            messages.success(request, 'Gender updated successfully!')

        data = {
            'gender': genderObj
        }

        return render(request, 'gender/EditGender.html', data)
    except Exception as e:
        return HttpResponse(f'Error occured during edit gender: {e}')

def delete_gender(request, genderId):
    try:
        genderObj = Genders.objects.get(pk=genderId)

        if request.method == 'POST':
            genderObj.delete()
            messages.success(request, 'Gender deleted successfully!')
            return redirect('/gender/list')

        data = {
            'gender': genderObj
        }

        return render(request, 'gender/DeleteGender.html', data)
    except Exception as e:
        return HttpResponse(f'Error occured during delete gender: {e}')

# MODIFIED — no longer passes users to template
def user_list(request):
    try:
        return render(request, 'user/UsersList.html')
    except Exception as e:
        return HttpResponse(f'Error occured during load users {e}')

# ADD THIS NEW FUNCTION
def user_list_api(request):
    try:
        page = int(request.GET.get('page', 1))
        search = request.GET.get('search', '').strip()

        users = Users.objects.select_related('gender')

        if search:
            users = users.filter(full_name__icontains=search) | \
                    users.filter(gender__gender__icontains=search) | \
                    users.filter(address__icontains=search) | \
                    users.filter(contact_number__icontains=search) | \
                    users.filter(email__icontains=search)

        paginator = Paginator(users, 10)
        page_obj = paginator.get_page(page)

        data = {
            'users': [
                {
                    'user_id': u.user_id,
                    'full_name': u.full_name,
                    'gender': u.gender.gender if u.gender else '',
                    'birth_date': str(u.birth_date),
                    'address': u.address,
                    'contact_number': u.contact_number,
                    'email': u.email,
                }
                for u in page_obj
            ],
            'has_next': page_obj.has_next(),
            'page': page,
        }
        return JsonResponse(data)
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)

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
                    'genders': genders,
                    'form_data': request.POST,
                    'error': 'Passwords do not match!',
                })

            Users.objects.create(
                full_name=fullName,
                gender=Genders.objects.get(pk=gender),
                birth_date=birthDate,
                address=address,
                contact_number=contactNumber,
                email=email,
                user_name=username,
                password=make_password(password)
            )
            messages.success(request, 'User added successfully!')
            return redirect('/user/list')

        return render(request, 'user/AddUser.html', {'genders': genders})

    except Exception as e:
        return HttpResponse(f'Error occured during add user: {e}')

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

        data = {
            'user': userObj,
            'genders': genders
        }
        return render(request, 'user/EditUser.html', data)

    except Exception as e:
        return HttpResponse(f'Error occured during edit user: {e}')

def delete_user(request, user_id):
    try:
        userObj = Users.objects.get(pk=user_id)
        userObj.delete()
        messages.success(request, 'User deleted successfully!')
        return redirect('/user/list')

    except Exception as e:
        return HttpResponse(f'Error occured during delete user: {e}')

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