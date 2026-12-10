# File: forms.py
# Author: Thomas Dion (tdion@bu.edu), 12/1/2026
# Description: Contains the forms for the job_tracker app
from django.db import models
from django.contrib.auth.models import User


class Company(models.Model):
    '''A model for a company with jobs'''

    name = models.TextField(blank=False)
    website = models.URLField(blank=True)
    location = models.TextField(blank=True)

    def __str__(self):
        return self.name


class Application(models.Model):
    '''A model representing a job application submitted by a user'''

    STATUS_CHOICES = [
        ('Applied', 'Applied'),
        ('Got an Interview', 'Got an Interview'),
        ('Offer', 'Offer'),
        ('Rejected', 'Rejected'),
    ]

    company = models.ForeignKey(Company, on_delete=models.CASCADE, related_name='applications')
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='applications')
    job_title = models.TextField(blank=False)
    status = models.TextField(choices=STATUS_CHOICES, default='Applied')
    date_applied = models.DateField(blank=False)
    salary = models.IntegerField(blank=True, null=True)
    job_posting = models.URLField(blank=True)
    notes = models.TextField(blank=True)

    def __str__(self):
        return f'{self.job_title} at {self.company.name} ({self.status})'


class Interview(models.Model):
    '''A model representing an interview for a specific application.'''

    application = models.ForeignKey(Application, on_delete=models.CASCADE, related_name='interviews')
    interview_type = models.TextField(blank=False)
    interview_date = models.DateField(blank=False)
    interviewer_name = models.TextField(blank=True)
    notes = models.TextField(blank=True)

    def __str__(self):
        return f'{self.interview_type} for {self.application.job_title} on {self.interview_date}'


class Quote(models.Model):
    '''A model representing a motivational quote'''

    contributor = models.ForeignKey(User, on_delete=models.CASCADE, related_name='quotes')
    quote_text = models.TextField(blank=False)
    author = models.TextField(blank=False)

    def __str__(self):
        return f'"{self.quote_text}" - {self.author}'
