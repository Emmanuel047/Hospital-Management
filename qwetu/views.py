from django.contrib.auth import logout
from django.contrib.auth import login, authenticate
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from .models import Patient
from django.db.models import Q, query
from django.core.paginator import Paginator
from django.contrib import messages

def user_login(request):
    if request.method == 'POST':
        username = request.POST(['username'])
        password = request.POST(['password'])
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            if hasattr(user, 'doctor_profile'):
                return redirect('doctor_dashboard')
            elif hasattr(user, 'patient_profile'):
                return redirect('patient_dashboard')
            return redirect('home')
        messages.error("Invalid Credentials")
    return render(request, 'qwetu/login.html')

def user_logout(request):
    logout(request)
    return redirect('home')


# Create your views here.
def home(request):
    return render(request, 'qwetu/home.html')

#Patients Logic
@login_required
def patients_list(request):
    patients = Patient.objects.all().order_by('-Date_created')


    query = request.GET.get('q', '')
    if query:
        patients = patients.filter(
            Q(full_name__icontains = query) |
            Q(phone__icontains = query)
        )


    #pagination
    paginator = Paginator(patients, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        'patients': page_obj,
        'query': query,
    }

    return render(request, 'qwetu/patients.html', context)

#Doctor Logic
