from django.shortcuts import render
from .forms import HealthRegistrationForm

def home(request):
    return render(request, 'sdg3app/home.html')

def about(request):
    return render(request, 'sdg3app/about.html')

def register(request):
    success = False

    if request.method == 'POST':
        form = HealthRegistrationForm(request.POST)
        if form.is_valid():
            form.save()
            success = True
            form = HealthRegistrationForm()
    else:
        form = HealthRegistrationForm()

    return render(request, 'sdg3app/register.html', {
        'form': form,
        'success': success,
    })