from django.db import models
from django.contrib.auth.models import AbstractUser

class CustomUserModel(AbstractUser):
    USER = [
        ('Recruiter','Recruiter'),
        ('Job_Seeker','Job_Seeker'),
    ]

    name = models.CharField(max_length=150, null=True)
    user_type = models.CharField(choices=USER,max_length=150, null=True)

    def __str__(self):
        return self.username

class RecruterModel(models.Model):
    user = models.OneToOneField(CustomUserModel, on_delete=models.CASCADE, null=True, related_name='recruiter_info')
    name = models.CharField(max_length=200,null=True)
    company_name = models.CharField(max_length=200,null=True)
    company_location = models.CharField(max_length=200,null=True)
    recruter_address = models.TextField(null=True)

    def __str__(self):
        return self.name

class JobPostModel(models.Model):
    user = models.ForeignKey(CustomUserModel, on_delete=models.CASCADE, null=True, related_name='job_details')
    title = models.CharField(max_length=150, null=True)
    number_of_openings = models.CharField(max_length=150, null=True)
    catagory = models.CharField(max_length=150, null=True)
    job_description = models.TextField(null=True)
    location = models.CharField(max_length=5000, null=True)
    skills = models.CharField(max_length=5000, null=True)
    def __str__(self):
        return self.title



class JobSeekerModel(models.Model):
    user = models.OneToOneField(CustomUserModel, on_delete=models.CASCADE, null=True, related_name='seeker_info')
    name = models.CharField(max_length=200,null=True)
    skills = models.CharField(max_length=200,null=True)
    resume = models.FileField(upload_to='media/resume', null=True)

    def __str__(self):
        return self.name


class ApplyJobModel(models.Model):
    seeker = models.ForeignKey(CustomUserModel,on_delete=models.CASCADE, null=True)
    job = models.ForeignKey(JobPostModel,on_delete=models.CASCADE,null=True)

    def __str__(self):
        return self.job

    

    