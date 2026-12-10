# File: urls.py
# Author: Thomas Dion (tdion@bu.edu), 12/3/2026
# Description: Contains the url paths for the job_tracker app

from django.urls import path
from .views import *
from django.contrib.auth import views as auth_views

# define the url patterns for the application
urlpatterns = [
    path('', ApplicationListView.as_view(), name='application_list'),
    path('application/<int:pk>', ApplicationDetailView.as_view(), name='application_detail'),
    path('application/create', CreateApplicationView.as_view(), name='create_application'),
    path('application/<int:pk>/update', UpdateApplicationView.as_view(), name='update_application'),
    path('application/<int:pk>/delete', DeleteApplicationView.as_view(), name='delete_application'),
    path('application/<int:pk>/interview/create', CreateInterviewView.as_view(), name='create_interview'),
    path('interview/<int:pk>/update', UpdateInterviewView.as_view(), name='update_interview'),
    path('interview/<int:pk>/delete', DeleteInterviewView.as_view(), name='delete_interview'),
    path('companies/', CompanyListView.as_view(), name='company_list'),
    path('company/<int:pk>', CompanyDetailView.as_view(), name='company_detail'),
    path('company/create', CreateCompanyView.as_view(), name='create_company'),
    path('search/', SearchView.as_view(), name='search_applications'),
    path('graphs/', ApplicationGraphsView.as_view(), name='graphs'),
    path('quotes/', QuoteListView.as_view(), name='quote_list'),
    path('quote/random', RandomQuoteView.as_view(), name='random_quote'),
    path('quote/create', CreateQuoteView.as_view(), name='create_quote'),
    path('login/', auth_views.LoginView.as_view(template_name='job_tracker/login.html'), name='tracker_login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='tracker_logged_out'), name='tracker_logout'),
    path('register/', UserRegistrationView.as_view(), name='tracker_register'),
    path('logged_out/', LogoutConfirmationView.as_view(), name='tracker_logged_out'),
]
