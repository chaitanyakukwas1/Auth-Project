from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.contrib.auth import logout
from testapp.forms import signupform
from django.http import HttpResponseRedirect

# Create your views here.
def home_view(request):
    return render(request,'testapp/base.html')

@login_required
def java_view(request):
    return render(request,'testapp/java.html')

@login_required
def python_view(request):
    return render(request,'testapp/python.html')

@login_required
def aptitude_view(request):
    return render(request,'testapp/aptitude.html')

def signup_view(request):
    form = signupform()
    if request.method == 'POST':
        form = signupform(request.POST)
        user = form.save()
        user.set_password(user.password)
        user.save()
        return HttpResponseRedirect('/accounts/login')
    return render(request,'testapp/signup.html',{'form':form})
