from django.contrib import admin
from .models import Company, Application, Interview, Quote

admin.site.register(Company)
admin.site.register(Application)
admin.site.register(Interview)
admin.site.register(Quote)
