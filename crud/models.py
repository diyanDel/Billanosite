from django.db import models

class Genders(models.Model):
    class Meta:
        db_table = 'tbl_Genders'
 
    gender_id = models.BigAutoField(primary_key=True, blank=False)
    gender = models.CharField(max_length=55, blank=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateField(auto_now=True)

class Users(models.Model):
    class Meta:
        db_table = 'tbl_Users'
  
    user_id = models.AutoField(primary_key=True, blank=False)
    full_name = models.CharField(max_length=55, blank=False)
    gender = models.ForeignKey(Genders, on_delete=models.CASCADE)
    birth_date = models.DateField(blank=False) 
    address = models.CharField(max_length=255, blank=False)
    contact_number = models.CharField(max_length=55, blank=False)
    email = models.EmailField(max_length=55, blank=True)
    user_name = models.CharField(max_length=55, blank=False, unique=True)
    password = models.CharField(max_length=55, blank=False)
    profile_picture = models.ImageField(upload_to='profile_pictures/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateField(auto_now=True)