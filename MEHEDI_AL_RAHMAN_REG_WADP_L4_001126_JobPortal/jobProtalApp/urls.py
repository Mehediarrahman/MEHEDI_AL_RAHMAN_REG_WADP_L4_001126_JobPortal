from django.urls import path
from .views import *

urlpatterns = [
    path('',homePage,name='home'),
    path('register/',regsiterPage,name='register'),
    path('login/',loginPage,name='login'),
    path('logout/',logoutPage,name='logout'),
    path('recruiter/',recruiterProfile,name='recruiter'),

    path('dashboard/',dashboardPage,name='dashboard'),
   
    
    path('recruiter/',recruiterProfile,name='recruiter'),
    path('jobseeker/',jobseekerProfile,name='jobseeker'),


    path('postJob/',postJobPage,name='postJob'),
    path('editJob/<int:id>',editJobPage,name='editJob'),

    path('jobDetail/<int:id>',jobDetailsPage,name='jobDetail'),
    path('applyjob/<int:id>',applyJobpage,name='applyjob'),
    
    path('myapply/',myapplyPage,name='myapply'),



]