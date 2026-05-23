


from .models import UserDataHandler
from django.http import HttpResponse
from django.shortcuts import redirect, render
def home(request):
    return render(request, 'home.html')

def colleges(request):
    colleges = ['SVEW', 'VIT', 'BVRIT',]
    return render(request, 'colleges.html', {'colleges': colleges})

def students(request):
    students = [
        {'sno': 1, 'name': 'meena', 'branch': 'IT', 'age': 20},
        {'sno': 2, 'name': 'neha', 'branch': 'ECE', 'age': 17},
        {'sno': 3, 'name': 'Ram', 'branch': 'AIDS', 'age': 90},
        {
            'sno':4,'name': 'sai','branch':'MECH','age':18
            
        },
    ]
    return render(request, 'students.html', {'students': students})
def loginverification(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        if not username or not password:
            return HttpResponse("username or password missing")

        user = UserDataHandler.objects.filter(
            username=username,
            password=password
        ).first()

        if user:
            request.session['user_id'] = user.id
            request.session['username'] = user.username
            request.session.set_expiry(30)

            return redirect('welcome')  # ✅ correct
        else:
            return render(request, "invalid.html")

    return render(request, 'login.html')
def welcome(request):
    # Get username from session
    username = request.session.get('username')

    # If not logged in, redirect to login page
    if not username:
        return redirect('login')

    # If logged in, open navbar page
    return render(request, "welcome.html", {"username": username})

