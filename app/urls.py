from django.urls import path
from . import views
from django.contrib.auth.views import LogoutView

urlpatterns = [
    path('', views.index, name='index'),
    path('blueprint/', views.blueprint_view, name='blueprint'),
    path('signup/', views.signup_view, name='signup'),
    path('login/', views.login_view, name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('services/', views.services, name='services'),
    path('visa-information/', views.visa_info, name='visa_info'),
    path('scholarships/', views.scholarships_list, name='scholarships_list'),
    path('universities/', views.universities_list, name='universities_list'),
    path('universities/<slug:slug>/', views.university_detail, name='university_detail'),
    path('country/<str:code>/', views.country_info, name='country_info'),
]
