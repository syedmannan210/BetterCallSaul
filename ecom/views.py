from django.shortcuts import render, redirect, reverse
from django.http import HttpResponse, HttpResponseRedirect
from Service.models import Service
from Contact.models import Contact
from Home.models import Home
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required



def home(request):
    serviceData=Service.objects.all().order_by('service_title')[:3] #Limiting Query Implemented with the help of slicing
    homeData=Home.objects.all()
    data={
        'serviceData':serviceData,
        'homeData':homeData
    }
    return render(request,'home.html', data)

def services(request):
    serviceData=Service.objects.all()
    data={
        'serviceData':serviceData
    }
    return render(request, 'services.html',data)

def contact(request):
    result=""
    data={}
    try:
        if request.method=="POST":
            name=request.POST.get('name')
            email=request.POST.get('email')
            subject=request.POST.get('subject')
            message=request.POST.get('message')
            result=name+email+message
            data={'n1':name, 'e1':email,'m1':message,'output':result}
            url = '/services/?output={}'.format(result)
            return redirect(url)

        # name=request.GET.get('name') ///////GET METHOD
        # email=request.GET.get('email')
        # message=request.GET.get('message')
        # # print(name,email,message)
        # result=name,email,message
    except:
        pass
    return render(request, 'contact.html',data)

from django.core.mail import send_mail
from django.conf import settings

def send_test_email():
    subject = "Hello from Django"
    message = "This is a test email from Django SMTP setup."
    email_from = settings.EMAIL_HOST_USER
    recipient_list = ["syedmannan210@gmail.com"]

    send_mail(subject, message, email_from, recipient_list)


def contactus(request):
    if request.method == "POST":
        try:
            name = request.POST.get('contact_name')
            email = request.POST.get('contact_email')
            subject = request.POST.get('contact_subject')
            message = request.POST.get('contact_message')

            # Save to DB
            Contact.objects.create(
                contact_name=name,
                contact_email=email,
                contact_subject=subject,
                contact_message=message
            )

            # Send email to admin
            full_message = f"Message from {name} ({email}):\n\n{message}"
            send_mail(
                subject,
                full_message,
                settings.EMAIL_HOST_USER,            # FROM
                [email],        # TO (your recipient)
                fail_silently=False,
            )

            print("Email sent successfully")

        except Exception as e:
            print("Error in contactus:", e)

    return render(request, "contactus.html")
# def login(request):
#     return render(request, 'login.html')
def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('home')
        else:
            return redirect('signup')
    return render(request, 'login.html')

# def signup(request):
#     return render(request, 'signup.html')
from django.contrib import messages
def signup(request):
    if request.method == "POST":
        username = request.POST.get('username')
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        email = request.POST.get('email')
        pass1 = request.POST.get('pass1')
        pass2 = request.POST.get('pass2')

        # 1. Check if passwords match
        if pass1 != pass2:
            alert = "Both Passwords should be same!"
            return render(request, 'signup.html', {'alert': alert})

        # 2. Check if username already exists
        if User.objects.filter(username=username).exists():
            alert = "Username already taken. Please choose another one."
            return render(request, 'signup.html', {'alert': alert})

        # 3. Check if email already exists
        if User.objects.filter(email=email).exists():
            alert = "Email already registered. Please use a different email."
            return render(request, 'signup.html', {'alert': alert})

        # 4. Create the user
        customer = User.objects.create_user(username=username, email=email, password=pass1)
        customer.username = username
        customer.save()
        messages.success(request, "Your account has been created successfully! Please log in.")
        return redirect('login')

    return render(request, 'signup.html')

def logout_view(request):
    logout(request)
    return redirect('home')

