# File: forms.py
# Author: Thomas Dion (tdion@bu.edu), 12/3/2026
# Description: Contains the forms for the job_tracker app
from django import forms
from .models import *

#Define the form and fields to create an application
class CreateApplicationForm(forms.ModelForm):
    class Meta:
        model = Application
        fields = ['company', 'job_title', 'status', 'date_applied', 'salary', 'job_posting', 'notes']

#Define the form and fields to update an application
class UpdateApplicationForm(forms.ModelForm):
    class Meta:
        model = Application
        fields = ['company', 'job_title', 'status', 'date_applied', 'salary', 'job_posting', 'notes']

#Define the form and fields to create an interview
class CreateInterviewForm(forms.ModelForm):
    class Meta:
        model = Interview
        fields = ['interview_type', 'interview_date', 'interviewer_name', 'notes']

#Define the form and fields to update an interview
class UpdateInterviewForm(forms.ModelForm):
    class Meta:
        model = Interview
        fields = ['interview_type', 'interview_date', 'interviewer_name', 'notes']

#Define the form and fields to create a company
class CreateCompanyForm(forms.ModelForm):
    class Meta:
        model = Company
        fields = ['name', 'website', 'location']

#Define the form and fields to create a quote
class CreateQuoteForm(forms.ModelForm):
    class Meta:
        model = Quote
        fields = ['quote_text', 'author']
