from django.shortcuts import render,redirect
import re,random,os
from django.contrib.auth.models import User,auth
from .models import CustomeUser

from django.contrib import messages

from django.core.mail import send_mail
from django.conf import settings

from django.contrib.auth import login

from django.http import JsonResponse
# Create your views here.
def index(request):
    return render(request,'index.html')
def loginpage(request):
    return render(request,'loginpage.html')
def login_fun(request):
    executive=CustomeUser.objects.filter(usertype=4)
    tl=CustomeUser.objects.filter(usertype=3)

    if request.method == 'POST':
        uname=request.POST['uname']
        password=request.POST['password']
        user=auth.authenticate(username=uname,password=password)
        if user is not None:
            if user.is_staff:
                login(request,user)
                request.session['user']=user.username
                return render(request,'admindashboard.html',{'tl':tl})
            else:
                c_user=CustomeUser.objects.get(user=user)
                user_type=c_user.usertype
                if user_type == 2:
                    return redirect('clientdashboard')
                elif user_type == 3:
                    return render(request,'tldashboard.html',{'ex':executive})
                elif user_type == 4:
                    return redirect('executivedashboard')
                else:
                    messages.info(request,"User not found")
                    return redirect('loginpage')
        else:
            messages.info(request,'Invalid username or password')
            return redirect('loginpage')
    return redirect('loginpage')


def register(request):
    return render(request,'register.html')
def register_fun(request):
    if request.method == 'POST':
        role=request.POST['role']
        fname=request.POST['fname']
        lname=request.POST['lname']
        uname=request.POST['username']
        address=request.POST['address']
        phone=request.POST['phn']
        email=request.POST['email']
        age=request.POST['age']
        img=request.FILES.get('img')

        if CustomeUser.objects.filter(phone=phone).exists():
            return redirect('register')
        if not re.match(r'^\d{10}$',phone):
            return redirect('register')
        if not re.match(r'^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$',email):
            return redirect('register')
        if User.objects.filter(username=uname) or User.objects.filter(email=email).exists():
            return redirect('register')
        else:
            if role == '2':
                password=str(random.randint(100000,999999))
                usr=User.objects.create_user(first_name=fname,last_name=lname,username=uname,email=email,password=password)
                usr.save()
                client=CustomeUser(user=usr,age=age,address=address,phone=phone,image=img,status=1,usertype=2)
                client.save()
                subject='Account Created Successfully'
                message='Username : '+str(uname)+'\n'+'Password : '+str(password)+'\n'+'Email : '+str(email)
                send_mail(subject,message,settings.EMAIL_HOST_USER,{email})
                messages.success(request,'Account Created Successfully')
                return redirect('register')
            if role == '3':
                usr=User.objects.create_user(first_name=fname,last_name=lname,username=uname,email=email)
                usr.save()
                tl=CustomeUser(user=usr,age=age,address=address,phone=phone,image=img,usertype=3)
                tl.save()
                subject='Registration Confirmation - Team Lead'
                message='Registration Successfully Completed, Please wait for admin approval'
                send_mail(subject,message,settings.EMAIL_HOST_USER,{email})
                messages.success(request,"Registration Successfully Completed. Please wait for admin approval..")
                return redirect('register')
            if role == '4':
                usr=User.objects.create_user(first_name=fname,last_name=lname,username=uname,email=email)
                usr.save()
                executive=CustomeUser(user=usr,age=age,address=address,phone=phone,image=img,usertype=4)
                executive.save()
                subject='Registration Confirmation - Executive'
                message='Registration Successfully Completed, Please wait for admin approval'
                send_mail(subject,message,settings.EMAIL_HOST_USER,{email})
                messages.success(request,"Registration Successfully Completed. Please wait for admin approval..")
                return redirect('register')
    return render(request,'register.html')    
def check_user_exists(request):
    email=request.GET.get("email")
    uname=request.GET.get("uname")
    phn=request.GET.get("phn")
    

    exists=False
    if email and User.objects.filter(email=email).exists():
        exists=True
    elif uname and User.objects.filter(username=uname).exists():
        exists=True
    elif phn and CustomeUser.objects.filter(phone=phn).exists():
        exists=True
    
    return JsonResponse({"exists":exists})





def admindashboard(request):
    tl=CustomeUser.objects.filter(usertype=3)
    return render(request,'admindashboard.html',{'tl':tl})
def admin_approve(request,pk):
    tl=CustomeUser.objects.get(id=pk)
    tl.status=1
    tl.save()
    pas=str(random.randint(100000,999999))
    user=tl.user
    user.set_password(pas)
    user.save()
    mail=user.email
    name=user.username
    subject='Request approved'
    message='Username : '+str(name)+"\n"+"password : "+str(pas)+"\n"+"Email : "+str(mail)
    send_mail(subject,message,settings.EMAIL_HOST_USER,[user.email])
    messages.info(request,'Approved')
    
    tl1=CustomeUser.objects.filter(usertype=3)
    return render(request,'admindashboard.html',{'tl':tl1})
def admin_disapprove(request,pk):
    tl=CustomeUser.objects.get(id=pk)
    tl.status=2
    tl.save()
    mail=tl.user.email
    subject="Request Disapproved"
    message=f"Dear {tl.user.first_name} {tl.user.last_name}\nWe regret to inform you that your request has been disapproved"
    send_mail(subject,message,settings.EMAIL_HOST_USER,[mail])
    messages.info(request,'Disapproved')

    tl1=CustomeUser.objects.filter(usertype=3)
    return render(request,'admindashboard.html',{'tl':tl1}) 

def executivedashboard(request):
    return render(request,'executivedashboard.html')

def tldashboard(request):
    executive=CustomeUser.objects.filter(usertype=4)
    return render(request,'tldashboard.html',{'ex':executive})
def tl_approve(request,pk):
    ex=CustomeUser.objects.get(id=pk)
    ex.status=1
    ex.save()
    pas=str(random.randint(100000,999999))
    user=ex.user
    user.set_password(pas)
    user.save()
    mail=user.email
    name=user.username
    subject='Request Approved'
    message='Username : '+str(name)+'\n'+'Password : '+str(pas)+'\n'+'Email : '+str(mail)
    send_mail(subject,message,settings.EMAIL_HOST_USER,[user.email])
    messages.info(request,'Approved')
    
    executive=CustomeUser.objects.filter(usertype=4)
    return render(request,'tldashboard.html',{'ex':executive})
def tl_disapprove(request,pk):
    ex=CustomeUser.objects.get(id=pk)
    ex.status=2
    ex.save()
    mail=ex.user.email
    subject="Request Dispproved"
    message=f"Dear {ex.user.first_name} {ex.user.last_name}\nWe regret to inform you that your request has been disapproved"
    send_mail(subject,message,settings.EMAIL_HOST_USER,[mail])
    messages.info(request,'Disapproved')

    executive=CustomeUser.objects.filter(usertype=4)
    return render(request,'tldashboard.html',{'ex':executive})

def clientdashboard(request):
    return render(request,'clientdashboard.html')

def logoutfun(request):
    auth.logout(request)
    return redirect('index')