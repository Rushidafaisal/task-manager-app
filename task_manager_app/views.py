
from django.shortcuts import render,redirect,get_object_or_404
from .forms import TaskForm
from .models import Task
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login,logout,authenticate

# Create your views here.

# def signup(request):
#     if request.method=='POST':
#         email=request.POST('email')
#         password=request.POST('password')
#         cpassword=request.POST('cpassword')
        
        

#     return render(request,'signup.html')

# def login(request):
    
#       if request.method=='POST':
#         email=request.POST('email')
#         password=request.POST('password')
#         user=authenticate(request,email=email,password=password)
       
#         if user is not None:
#             login(request,user)

#       return render(request,'login.html')

# def logout(request):
#     logout(request)

#     return redirect('login')



# @login_required
def dashboard(request):
    return render(request,'dashboard.html')

def addtask(request):
    if request.method=='POST':
        form=TaskForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('tasklist')
            
    else:
        form=TaskForm()
    return render(request,'addtask.html',{'form':form})

def tasklist(request):
    task=Task.objects.all()
    return render(request,'tasklist.html',{'task':task})

def edit(request,id):
    task=get_object_or_404(Task,id=id)
    if request.method=='POST':
        form=TaskForm(request.POST,instance=task)
        if form.is_valid():
            form.save()
            return redirect('tasklist')
    else:
        form=TaskForm(instance=task)

    return render(request,'edit.html',{'form':form})

def delete(request,id):
    form=get_object_or_404(Task,id=id)
    form.delete()
    return redirect('tasklist')