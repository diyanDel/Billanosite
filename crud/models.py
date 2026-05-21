from django.db import models

class Genders(models.Model):
    class Meta:
        db_table = 'tbl_Genders'

    gender_id  = models.BigAutoField(primary_key=True, blank=False)
    gender     = models.CharField(max_length=55, blank=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateField(auto_now=True)


class Users(models.Model):
    class Meta:
        db_table = 'tbl_Users'

    user_id        = models.AutoField(primary_key=True, blank=False)
    full_name      = models.CharField(max_length=55, blank=False)
    gender         = models.ForeignKey(Genders, on_delete=models.CASCADE)
    birth_date     = models.DateField(blank=False)
    address        = models.CharField(max_length=255, blank=False)
    contact_number = models.CharField(max_length=55, blank=False)
    email          = models.EmailField(max_length=55, blank=True)
    user_name      = models.CharField(max_length=55, blank=False, unique=True)
    password       = models.CharField(max_length=55, blank=False)
    profile_picture= models.ImageField(upload_to='profile_pictures/', blank=True, null=True)
    created_at     = models.DateTimeField(auto_now_add=True)
    updated_at     = models.DateField(auto_now=True)


class Residents(models.Model):
    CIVIL_STATUS_CHOICES = [
        ('Single', 'Single'),
        ('Married', 'Married'),
        ('Widowed', 'Widowed'),
        ('Separated', 'Separated'),
    ]

    class Meta:
        db_table = 'tbl_Residents'

    resident_id    = models.AutoField(primary_key=True)
    full_name      = models.CharField(max_length=100)
    birth_date     = models.DateField()
    gender         = models.ForeignKey(Genders, on_delete=models.SET_NULL, null=True)
    civil_status   = models.CharField(max_length=20, choices=CIVIL_STATUS_CHOICES)
    address        = models.CharField(max_length=255)
    purok          = models.CharField(max_length=50)
    contact_number = models.CharField(max_length=20, blank=True)
    occupation     = models.CharField(max_length=100, blank=True)
    is_voter       = models.BooleanField(default=False)
    username   = models.CharField(max_length=50, unique=True, null=True, blank=True)
    password   = models.CharField(max_length=255, null=True, blank=True)
    created_at     = models.DateTimeField(auto_now_add=True)
    updated_at     = models.DateField(auto_now=True)

    def __str__(self):
        return self.full_name
class Blotter(models.Model):

    STATUS_CHOICES = [
        ('Open', 'Open'),
        ('Under Investigation', 'Under Investigation'),
        ('Resolved', 'Resolved'),
    ]

    class Meta:
        db_table = 'tbl_Blotter'

    blotter_id       = models.AutoField(primary_key=True)
    complainant      = models.ForeignKey(Residents, on_delete=models.SET_NULL, null=True, related_name='complaints')
    respondent       = models.ForeignKey(Residents, on_delete=models.SET_NULL, null=True, related_name='responses')
    incident_details = models.TextField()
    incident_date    = models.DateField()
    status           = models.CharField(max_length=30, choices=STATUS_CHOICES, default='Open')
    created_at       = models.DateTimeField(auto_now_add=True)
    updated_at       = models.DateField(auto_now=True)

    def __str__(self):
        return f"Blotter #{self.blotter_id}"
    
class Officials(models.Model):

    POSITION_CHOICES = [
        ('Barangay Captain', 'Barangay Captain'),
        ('Barangay Kagawad', 'Barangay Kagawad'),
        ('SK Chairman', 'SK Chairman'),
        ('Barangay Secretary', 'Barangay Secretary'),
        ('Barangay Treasurer', 'Barangay Treasurer'),
    ]

    STATUS_CHOICES = [
        ('Active', 'Active'),
        ('Inactive', 'Inactive'),
    ]

    class Meta:
        db_table = 'tbl_Officials'

    official_id = models.AutoField(primary_key=True)
    resident    = models.ForeignKey(Residents, on_delete=models.SET_NULL, null=True)
    position    = models.CharField(max_length=50, choices=POSITION_CHOICES)
    term_start  = models.DateField()
    term_end    = models.DateField()
    status      = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Active')
    created_at  = models.DateTimeField(auto_now_add=True)
    updated_at  = models.DateField(auto_now=True)

    def __str__(self):
        return f"{self.resident.full_name} - {self.position}"
    
class Announcements(models.Model):

    CATEGORY_CHOICES = [
        ('General', 'General'),
        ('Health', 'Health'),
        ('Safety', 'Safety'),
        ('Event', 'Event'),
        ('Emergency', 'Emergency'),
    ]

    class Meta:
        db_table = 'tbl_Announcements'

    announcement_id = models.AutoField(primary_key=True)
    title           = models.CharField(max_length=200)
    content         = models.TextField()
    category        = models.CharField(max_length=30, choices=CATEGORY_CHOICES, default='General')
    posted_by       = models.ForeignKey(Residents, on_delete=models.SET_NULL, null=True)
    created_at      = models.DateTimeField(auto_now_add=True)
    updated_at      = models.DateField(auto_now=True)

    def __str__(self):
        return self.title
    
class CertificateRequest(models.Model):

    CERTIFICATE_TYPES = [
        ('Barangay Clearance', 'Barangay Clearance'),
        ('Certificate of Residency', 'Certificate of Residency'),
        ('Indigency Certificate', 'Indigency Certificate'),
    ]

    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Approved', 'Approved'),
        ('Rejected', 'Rejected'),
    ]

    class Meta:
        db_table = 'tbl_CertificateRequests'

    request_id       = models.AutoField(primary_key=True)
    resident         = models.ForeignKey(Residents, on_delete=models.CASCADE)
    certificate_type = models.CharField(max_length=50, choices=CERTIFICATE_TYPES)
    purpose          = models.TextField()
    status           = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Pending')
    remarks          = models.TextField(blank=True, null=True)
    created_at       = models.DateTimeField(auto_now_add=True)
    updated_at       = models.DateField(auto_now=True)

    def __str__(self):
        return f"{self.resident.full_name} - {self.certificate_type}"