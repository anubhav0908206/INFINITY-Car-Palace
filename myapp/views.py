from django.shortcuts import render,redirect
from django.http import HttpResponse
from django.contrib.auth.models import User,auth
from django.contrib import messages
from .models import details
from .models import Insurance


# Create your views here.
def index(request):
    return render(request,"index.html")
def trail(request):
    return render(request,"fff.html")
def servey(request):
    return render(request,"servey.html")
def key(request):
    return render(request,"key.html")
def footer(request):
    return render(request,"footer.html")
def home(request):
    return render(request,"nav.html")
def black(request):
    return render(request,"black.html")
def engine(request):
    return render(request,"form.html")
def damage(request):
    return render(request,"damage.html")
def nav(request):
    return render(request,"nav.html")
def care(request):
    return render(request,"care.html")
def order(request):
    return render(request,"order.html")
def company(request):
    return render(request,"company.html")
def metal(request):
    return render(request,"metal.html")
def brake(request):
    return render(request,"brake.html")
def AC(request):
    return render(request,"AC.html")
def full(request):
    return render(request,"full.html")
def plastic(request):
    return render(request,"plastic.html")
def dent(request):
    return render(request,"dent.html")
def alloys(request):
    return render(request,"alloys.html")
def repair(request):
    return render(request,"repair.html")
def success(request):
    return render(request,"success.html")
def insurance(request):
    return render(request,"insurance.html")
def paint(request):
    return render(request,"paint.html")
def dignosis(request):
    return render(request,"dignosis.html")
def form(request):
    if request.method == "POST":
        name = request.POST['name']
        contact = request.POST['contact']
        age = request.POST['age']
        if age and name and contact:
            newdetail = details.objects.create(name = name, contact = contact,age = age)
            newdetail.save()
            return redirect('form')    
    else:
        return render(request,"form.html")
def data(request):
    a = details.objects.all()
    return render(request,"data.html",{'b':a})
def wait(request):
    return render(request,"wait.html")
def helpdesk(request):
    return render(request,"helpdesk.html")
def profile(request):
    return render(request,"profile.html")
def about(request):
    return render(request,"about.html")
def contact(request):
    return render(request,"contact.html")
def category(request):
    return render(request,"category.html")
def register(request):
    return render(request,"register.html")
def forget(request):
    if request.method == "POST":
        usern = request.POST['username']
        mail = request.POST['email']
        passn = request.POST['password']
        cpassn = request.POST['cpassword']

        if passn == cpassn:
            if User.objects.filter(email = mail).exists():
                messages.info(request,"email already exists")
                return redirect("forget")
            elif User.objects.filter(username = usern).exists():
                messages.info(request,"username already exists")
                return redirect("forget")
            elif User.objects.filter(password = passn).exists():
                messages.info(request,"old password=new password")
                return redirect("forget")
            else:
                userapp = User.objects.create_user(username = usern, email = mail, password = passn)
                userapp.save()
                return redirect("login")
        else:
            messages.info(request,"password doesn't match")
            return redirect("forget")
    else:
        return render(request,"forget_password.html")
    
def interior(request):
    return render(request,"interior.html")
def exterior(request):
    return render(request,"exterior.html")
def wash(request):
    return render(request,"wash.html")
def service(request):
    return render(request,"service.html")
def login(request):
    if request.method == "POST":
        usern = request.POST['username']
        passn = request.POST['password']
        userm = auth.authenticate(username=usern,password=passn)

        if userm is not None:
            auth.login(request,userm)
            return redirect("home")
        else:
            messages.info(request,"CREDENTIAL INVALID!")
            return redirect("login")

    else: 
        return render(request,"login-dark.html")
    
def logout(request):
    auth.logout(request)
    return redirect("home")

def register(request):
    if request.method == "POST":
        usern = request.POST['username']
        mail = request.POST['email']
        passn = request.POST['password']
        cpassn = request.POST['cpassword']

        if passn == cpassn:
            if User.objects.filter(email = mail).exists():
                messages.info(request,"email already exists")
                return redirect("register")
            elif User.objects.filter(username = usern).exists():
                messages.info(request,"username already exists")
                return redirect("register")
            else:
                userapp = User.objects.create_user(username = usern, email = mail, password = passn)
                userapp.save()
                return redirect("login")
        else:
            messages.info(request,"password doesn't match")
            return redirect("register")
    else:
        return render(request,"register.html")

def insurance(request):
    if request.method == "POST":
        name = request.POST.get("name")
        contact = request.POST.get("contact")
        email = request.POST.get("email")
        reg_no = request.POST.get("reg_no")
        vehicle_type = request.POST.get("vehicle_type")
        policy_type = request.POST.get("policy_type")

        Insurance.objects.create(
            name=name,
            contact=contact,
            email=email,
            reg_no=reg_no,
            vehicle_type=vehicle_type,
            policy_type=policy_type
        )

        return render(request, "success.html")  # redirect to success page

    return render(request, "insurance.html")
   
