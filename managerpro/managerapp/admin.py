from django.contrib import admin
from .models import *

# Register your models here.
class AdminEmp(admin.ModelAdmin):
    list_display=['id','name','age','sal','desig']
admin.site.register(Emp,AdminEmp)