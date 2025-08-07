from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import SignUpForm, LoginForm
from .models import University, Scholarship
from django.core.paginator import Paginator

def index(request):
    return render(request, 'index.html')

def blueprint_view(request):
    return render(request, 'blueprint.html')

def country_info(request, code):
    country_map = {
        'IT': 'Italy',
        'US': 'United States',
        'IR': 'Iran',
        'CA': 'Canada',
        'DE': 'Germany',
        'SE': 'Sweden',
        'FI': 'Finland',
        'FR': 'France',
        'ES': 'Spain',
        'PT': 'Portugal',
        'TR': 'Turkey',
        'AE': 'United Arab Emirates',
    }
    name = country_map.get(code.upper(), 'Country')
    return render(request, 'country.html', {'country_code': code.upper(), 'country_name': name})


def custom_404(request, exception):
    """Custom 404 error handler."""
    return render(request, '404.html', status=404)

def signup_view(request):
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('dashboard')
    else:
        form = SignUpForm()
    return render(request, 'signup.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        form = LoginForm(request=request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                return redirect('dashboard')
            else:
                messages.error(request, 'Invalid username or password.')
        else:
            messages.error(request, 'Invalid username or password.')
    else:
        form = LoginForm()
    return render(request, 'login.html', {'form': form})

@login_required
def dashboard(request):
    return render(request, 'dashboard.html')

def services(request):
    return render(request, 'services.html')

def visa_info(request):
    return render(request, 'visa.html')

def scholarships_list(request):
    """Display a list of available scholarships."""
    scholarship_list = Scholarship.objects.filter(is_active=True).order_by('name')
    paginator = Paginator(scholarship_list, 10)  # Show 10 scholarships per page.
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    return render(request, 'scholarships.html', {'page_obj': page_obj})

def universities_list(request):
    university_list = University.objects.all()
    paginator = Paginator(university_list, 10)  # Show 10 universities per page.
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    return render(request, 'universities.html', {'page_obj': page_obj})

def university_detail(request, slug):
    university = get_object_or_404(University, slug=slug)
    return render(request, 'university_detail.html', {'university': university})
