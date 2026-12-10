# File: views.py
# Author: Thomas Dion (tdion@bu.edu), 12/3/2026
# Description: Contains the views for the job_tracker app
from django.shortcuts import render
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from .models import Company, Application, Interview, Quote
from .forms import CreateApplicationForm, UpdateApplicationForm, CreateInterviewForm, UpdateInterviewForm, CreateCompanyForm, CreateQuoteForm
from django.urls import reverse
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import TemplateView
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
import random
import plotly
import plotly.graph_objs as go

# Create your views here.

#Create a LogIn MixIn with custom properties
class CustomLoginRequiredMixin(LoginRequiredMixin):
    def get_login_url(self):
        '''create the url for the page displayed when a user must log in'''
        return reverse('tracker_login')

#Define the logout confirmation view
class LogoutConfirmationView(TemplateView):
    template_name = 'job_tracker/logged_out.html'

#Define the view to register a new user
class UserRegistrationView(CreateView):
    '''A view to show/process the registration form to create a new User.'''
    template_name = 'job_tracker/register.html'
    form_class = UserCreationForm
    model = User

    def get_success_url(self):
        '''The URL to redirect to after creating a new User.'''
        return reverse('tracker_login')

#Create the List view to display all of the logged in user's applications
class ApplicationListView(CustomLoginRequiredMixin, ListView):
    model = Application
    template_name = "job_tracker/application_list.html"
    context_object_name = "applications"

    def get_queryset(self):
        '''Only return the applications that belong to the logged in user'''
        return Application.objects.filter(user=self.request.user)

#Create the Detail view to display a single application's details
class ApplicationDetailView(CustomLoginRequiredMixin, DetailView):
    model = Application
    template_name = "job_tracker/application_detail.html"
    context_object_name = "application"

    def get_queryset(self):
        '''Only allow the logged in user to view their own applications'''
        return Application.objects.filter(user=self.request.user)

#Create the Create view to create an application
class CreateApplicationView(CustomLoginRequiredMixin, CreateView):
    model = Application
    form_class = CreateApplicationForm
    template_name = "job_tracker/create_application_form.html"

    def form_valid(self, form):
        '''Overwrite form_valid method to attach the logged in user as a foreign key'''
        form.instance.user = self.request.user
        return super().form_valid(form)

    def get_success_url(self):
        '''Create the success url on successful submission of the form'''
        return reverse('application_detail', kwargs={'pk': self.object.pk})

#Create the Update view to update an application
class UpdateApplicationView(CustomLoginRequiredMixin, UpdateView):
    model = Application
    form_class = UpdateApplicationForm
    template_name = "job_tracker/update_application_form.html"

    def get_queryset(self):
        '''Only allow the logged in user to update their own applications'''
        return Application.objects.filter(user=self.request.user)

    def get_success_url(self):
        '''Create the success url on successful submission of the form'''
        return reverse('application_detail', kwargs={'pk': self.object.pk})

#Create the Delete view to delete an application
class DeleteApplicationView(CustomLoginRequiredMixin, DeleteView):
    model = Application
    template_name = "job_tracker/delete_application_form.html"
    context_object_name = "application"

    def get_queryset(self):
        '''Only allow the logged in user to delete their own applications'''
        return Application.objects.filter(user=self.request.user)

    def get_success_url(self):
        '''Create the URL for redirection upon submission of the form'''
        return reverse('application_list')

#Create the Create view to add an interview to an application
class CreateInterviewView(CustomLoginRequiredMixin, CreateView):
    model = Interview
    form_class = CreateInterviewForm
    template_name = "job_tracker/create_interview_form.html"

    def get_context_data(self, **kwargs):
        '''Attach the application to the context data'''
        context = super().get_context_data(**kwargs)
        context['application'] = Application.objects.get(pk=self.kwargs['pk'], user=self.request.user)
        return context

    def form_valid(self, form):
        '''Overwrite form_valid method to attach the application as a foreign key'''
        application = Application.objects.get(pk=self.kwargs['pk'], user=self.request.user)
        form.instance.application = application
        return super().form_valid(form)

    def get_success_url(self):
        '''Create the success url on successful submission of the form'''
        return reverse('application_detail', kwargs={'pk': self.kwargs['pk']})

#Create the Update view to update an interview
class UpdateInterviewView(CustomLoginRequiredMixin, UpdateView):
    model = Interview
    form_class = UpdateInterviewForm
    template_name = "job_tracker/update_interview_form.html"

    def get_queryset(self):
        '''Only allow the logged in user to update interviews for their own applications'''
        return Interview.objects.filter(application__user=self.request.user)

    def get_success_url(self):
        '''Create the success url on successful submission of the form'''
        return reverse('application_detail', kwargs={'pk': self.object.application.pk})

#Create the Delete view to delete an interview
class DeleteInterviewView(CustomLoginRequiredMixin, DeleteView):
    model = Interview
    template_name = "job_tracker/delete_interview_form.html"
    context_object_name = "interview"

    def get_queryset(self):
        '''Only allow the logged in user to delete interviews for their own applications'''
        return Interview.objects.filter(application__user=self.request.user)

    def get_success_url(self):
        '''Create the URL for redirection upon submission of the form'''
        return reverse('application_detail', kwargs={'pk': self.object.application.pk})

#Create the List view to display all companies
class CompanyListView(CustomLoginRequiredMixin, ListView):
    model = Company
    template_name = "job_tracker/company_list.html"
    context_object_name = "companies"

#Create the Detail view to display a single company and the logged in user's applications to it
class CompanyDetailView(CustomLoginRequiredMixin, DetailView):
    model = Company
    template_name = "job_tracker/company_detail.html"
    context_object_name = "company"

    def get_context_data(self, **kwargs):
        '''Attach only the logged in user's applications to this company'''
        context = super().get_context_data(**kwargs)
        context['applications'] = Application.objects.filter(company=self.object, user=self.request.user)
        return context

#Create the Create view to add a company
class CreateCompanyView(CustomLoginRequiredMixin, CreateView):
    model = Company
    form_class = CreateCompanyForm
    template_name = "job_tracker/create_company_form.html"

    def get_success_url(self):
        '''Create the success url on successful submission of the form'''
        return reverse('company_detail', kwargs={'pk': self.object.pk})

#Create the list view to allow searching the logged in user's applications
class SearchView(CustomLoginRequiredMixin, ListView):
    template_name = 'job_tracker/search_results.html'

    def dispatch(self, request, *args, **kwargs):
        '''Override the default dispatch method to check for the presence of a query'''
        query = self.request.GET.get('query')
        if not query: #Show the search form
            return render(request, 'job_tracker/search.html')
        return super().dispatch(request, *args, **kwargs)

    def get_queryset(self):
        '''Filter the logged in user's applications based on the search query'''
        query = self.request.GET.get('query')
        applications = Application.objects.filter(user=self.request.user)

        #Ensure that the application can be found based on title, company, status, or notes
        return (
            applications.filter(job_title__icontains=query) |
            applications.filter(company__name__icontains=query) |
            applications.filter(status__icontains=query) |
            applications.filter(notes__icontains=query)
        )

    def get_context_data(self, **kwargs):
        '''Create necessary context variables for the template'''
        context = super().get_context_data(**kwargs)
        context['query'] = self.request.GET.get('query')
        context['applications'] = self.get_queryset()
        return context

#Create the list view to display graphs of the logged in user's applications
class ApplicationGraphsView(CustomLoginRequiredMixin, ListView):
    model = Application
    template_name = 'job_tracker/graphs.html'
    context_object_name = 'applications'

    def get_queryset(self):
        '''Only graph the applications that belong to the logged in user'''
        return Application.objects.filter(user=self.request.user)

    def get_context_data(self, **kwargs):
        '''Create the context (in this case, graphs and charts) for the template'''
        context = super().get_context_data(**kwargs)
        applications = self.get_queryset()
        application_count = len(applications)

        #Count the applications per status
        status_counts = {}
        for a in applications:
            status_counts[a.status] = status_counts.get(a.status, 0) + 1
        x_status = list(status_counts.keys())
        y_status = list(status_counts.values())

        fig1 = go.Bar(x=x_status, y=y_status)
        title_text1 = f"Applications per Status (n={application_count})"
        graph_div_status_bar = plotly.offline.plot({"data": [fig1],
                                         "layout_title_text": title_text1,
                                         }, auto_open=False, output_type="div")
        context['graph_div_status_bar'] = graph_div_status_bar

        fig2 = go.Pie(labels=x_status, values=y_status)
        title_text2 = f"Application Status Breakdown (n={application_count})"
        graph_div_status_pie = plotly.offline.plot({"data": [fig2],
                                         "layout_title_text": title_text2,
                                         }, auto_open=False, output_type="div")
        context['graph_div_status_pie'] = graph_div_status_pie

        #Count the applications per month
        month_counts = {}
        for a in applications.order_by('date_applied'):
            month = a.date_applied.strftime('%Y-%m')
            month_counts[month] = month_counts.get(month, 0) + 1
        x_months = list(month_counts.keys())
        y_months = list(month_counts.values())

        fig3 = go.Bar(x=x_months, y=y_months)
        title_text3 = f"Applications per Month (n={application_count})"
        graph_div_month = plotly.offline.plot({"data": [fig3],
                                         "layout_title_text": title_text3,
                                         }, auto_open=False, output_type="div")
        context['graph_div_month'] = graph_div_month
        return context

#Create the List view to display all quotes
class QuoteListView(ListView):
    model = Quote
    template_name = "job_tracker/quote_list.html"
    context_object_name = "quotes"

#Create the Detail view to display a random quote
class RandomQuoteView(DetailView):
    model = Quote
    template_name = "job_tracker/random_quote.html"
    context_object_name = "quote"

    def get_object(self):
        '''Pick a random quote, or None if there are no quotes yet'''
        all_quotes = Quote.objects.all()
        if not all_quotes:
            return None
        return random.choice(all_quotes)

#Create the Create view to contribute a quote
class CreateQuoteView(CustomLoginRequiredMixin, CreateView):
    model = Quote
    form_class = CreateQuoteForm
    template_name = "job_tracker/create_quote_form.html"

    def form_valid(self, form):
        '''Overwrite form_valid method to attach the logged in user as the contributor'''
        form.instance.contributor = self.request.user
        return super().form_valid(form)

    def get_success_url(self):
        '''Create the success url on successful submission of the form'''
        return reverse('quote_list')
