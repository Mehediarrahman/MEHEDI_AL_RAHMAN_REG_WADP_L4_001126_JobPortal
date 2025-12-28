from django import forms
from .models import *

class RecruiterForm(forms.ModelForm):
    class Meta:
        model = RecruterModel
        fields = '__all__'
        exclude = ['user']

class JobseekerForm(forms.ModelForm):
    class Meta:
        model = JobSeekerModel
        fields = '__all__'
        exclude = ['user']

class JobPostForm(forms.ModelForm):
    class Meta:
        model = JobPostModel
        fields = '__all__'
        exclude =['user']


