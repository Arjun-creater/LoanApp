from django.contrib import admin
from .models import LoanApplication,EMISchedule

admin.site.register(LoanApplication)
admin.site.register(EMISchedule)