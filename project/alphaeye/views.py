from pyexpat import model
from django.shortcuts import render
from django.http import HttpResponse,HttpRequest
from . import models
from django.shortcuts import redirect
from django.contrib.auth.hashers import make_password, check_password

from utils.validators import email_validator, password_validator


def home(request):
    return render(request,"home.html")


    
def adminnav(request):
    return render(request,"adminnav.html")

def address(request):
    return render(request,"address.html")

def addcategory(request):
    return render(request,"addcategory.html")

def show_login_page(request: HttpRequest):
    if request.method == "GET":
        if request.session.get('email') is not None:
            return redirect('/')
        
        return render(request, 'login.html')
        
    return login(request)

def login(request: HttpRequest):
    email = request.POST.get('email')
    password = request.POST.get('password')
   
    
    if email is None or password is None:
       return render(request, 'login.html', {
           "error": "Email and password are compulsory"
       })
   
    UserData = models.UserData.objects.filter(useremail=email).first()
    if UserData is None:
        return render(request, 'login.html', {
           "error": "Wrong email or password"
       })
   
    is_password_valid = check_password(password, UserData.password)
    if not is_password_valid:
        return render(request, 'login.html', {
           "error": "Wrong email or password"
       })
 
    request.session['email'] = email
    
    response = redirect("/")
    return response



def nav(request):
    email = request.session.get('email')

    user = None
    if email:
        user = models.UserData.objects.filter(useremail=email).first()
    
    return render(request, "nav.html", {"user": user})


    
def footer(request):
    return render(request,"footer.html")

def aboutus(request):
    return render(request,"aboutus.html")

def product(request):
    return render(request,"product.html")

def viewproduct(request):
    return render(request,"viewproduct.html")
    return render(request,"product.html")

def remixicone(request):
    return render(request,"remixicone.html")

def cart(request):
    return render(request,"cart.html")


def show_signup_page(request: HttpRequest):
    if request.method == "GET":
        if request.session.get('email') is not None:
            return redirect('home')
        
        return render(request, 'signup.html')
    return signup(request)

def signup(request: HttpRequest):
    username=request.POST.get('username')
    email = request.POST.get('email')
    password = request.POST.get('password')

    if email is None or password is None:
        return render(request, 'signup.html', {
            "error": "Email and password are compulsory"
        })

    is_email_valid = email_validator.validate(email)
    if not is_email_valid:
        return render(request, 'signup.html', {
            "error": "Invalid email"
        })

    is_password_valid = password_validator.validate(password)
    if not is_password_valid:
        return render(request, 'signup.html', {
            "error": "Password must contain at least 8 characters, 1 capital, 1 small, 1 number, and 1 special char"
        })

    existing_user = models.UserData.objects.filter(useremail=email)
    if existing_user.count() > 0:
        return render(request, 'signup.html', {
            "error": "Sorry, this email is not available"
        })

    
   
    userdata = models.UserData()
    userdata.username=username
    userdata.useremail = email
    # userdata.password = password
    userdata.password = make_password(password)
    userdata.save()

    return render(request, 'signup.html', {
        "success": "Signed up successfully"
    })

def logout(request: HttpRequest):
    request.session.clear()
    return redirect('login')

