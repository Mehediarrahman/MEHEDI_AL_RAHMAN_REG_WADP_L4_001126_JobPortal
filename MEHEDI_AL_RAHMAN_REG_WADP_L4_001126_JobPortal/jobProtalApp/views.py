from django.shortcuts import render,redirect
from .models import *
from .forms import *
from django.contrib.auth import login,logout,authenticate
from django.contrib.auth.decorators import login_required




def regsiterPage(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        name = request.POST.get('name')
        email = request.POST.get('email')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')
        user_type = request.POST.get('user_type')

        user_exist = CustomUserModel.objects.filter(username=username).exists()
        email_exist = CustomUserModel.objects.filter(email=email).exists()

        if user_exist or email_exist:
            return redirect('register')
        else:
            if password == confirm_password:
                user  = CustomUserModel.objects.create_user(
                    username = username,
                    name = name,
                    email = email,
                    password = password,
                    user_type = user_type,
                   )

                if user_type == 'Recruiter':
                    RecruterModel.objects.create(
                        user = user,
                    )
                elif user_type == 'Job_Seeker':
                    JobSeekerModel.objects.create(
                        user = user,
                    )
                return redirect('login')


    return render(request,'auth/register.html')



def loginPage(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user:
            login(request,user)
            return redirect('dashboard')
        

    return render(request,'auth/login.html')


def logoutPage(request):
    logout(request)
    return redirect('login')


from django.db.models import Q
@login_required
def dashboardPage(request):
    if request.method == 'POST':
        query = request.POST.get('query')    
        jobs = JobPostModel.objects.filter(Q(skills__icontains=query))
    else:
        jobs = JobPostModel.objects.all()
    context = {
        'jobs':jobs,
        
    }
    return render(request,'dashboard.html',context)

def homePage(request):
    if request.method == 'POST':
        query = request.POST.get('query')    
        jobs = JobPostModel.objects.filter(Q(skills__icontains=query))
    else:
        jobs = JobPostModel.objects.all()
    context = {
        'jobs':jobs,
        
    }
    return render(request,'home.html',context)

@login_required
def recruiterProfile(request):
    get_user = RecruterModel.objects.get(user=request.user)
    if request.method == 'POST':
        form_data = RecruiterForm(request.POST,instance=get_user)
        if form_data.is_valid():
            form_data.save()
    else:
        form_data = RecruiterForm(instance=get_user)

    context = {
        'form_data':form_data
    }

    return render(request,'profile/profile.html',context)

@login_required
def jobseekerProfile(request):
    get_user = JobSeekerModel.objects.get(user=request.user)
    if request.method == 'POST':
        form_data = JobseekerForm(request.POST,instance=get_user)
        if form_data.is_valid():
            form_data.save()
    else:
        form_data = JobseekerForm(instance=get_user)

    context = {
        'form_data':form_data
    }

    return render(request,'profile/profile.html',context)

@login_required
def postJobPage(request):
    if request.method == 'POST':
        form_data = JobPostForm(request.POST)
        if form_data.is_valid():
            saveData = form_data.save(commit=False)
            saveData.user = request.user
            saveData.save()
            return redirect('dashboard')
    else:
        form_data = JobPostForm()

    context = {
        'form_data':form_data,
        'title': 'Post A job'
    }

    return render(request,'job/job_post_edit.html',context)

@login_required
def editJobPage(request,id):
    get_id = JobPostModel.objects.get(id=id)
    if request.method == 'POST':
        form_data = JobPostForm(request.POST,instance=get_id)
        if form_data.is_valid():
            saveData = form_data.save(commit=False)
            saveData.user = request.user
            saveData.save()
    else:
        form_data = JobPostForm(instance=get_id)

    context = {
        'form_data':form_data,
        'title': 'Edit job'
    }

    return render(request,'job/job_post_edit.html',context)

@login_required
def jobDetailsPage(request,id):
    get_job = JobPostModel.objects.filter(id=id)
    
    

    context = {
        'get_job':get_job
    }
    

    return render(request,'job/job_details.html',context)


@login_required
def applyJobpage(request,id):
    get_job = JobPostModel.objects.get(id=id)
    ApplyJobModel.objects.create(
        job = get_job,
        seeker = request.user,

    )
    return redirect('myapply')


@login_required
def myapplyPage(request):
    myApply = ApplyJobModel.objects.filter(seeker = request.user)

    context ={
        'myApply':myApply
    }
    return render(request, 'tables/table.html',context)