from django.contrib import admin
from .models import Employee, Testimonial
# Register your models here.
class Empadmin(admin.ModelAdmin):
     ist_display = ('name','address','phone')
     ist_edit=('working', 'emp_id')
     search_fields=('name', 'phone')

admin.site.register(Employee,Empadmin)
admin.site.register(Testimonial)