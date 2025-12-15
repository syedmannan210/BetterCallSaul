from django.contrib import admin
from Service.models import Service
class ServiceAdmin(admin.ModelAdmin):
    list_display = ('service_title','service_icon','service_des')

admin.site.register(Service,ServiceAdmin)
# Register your models here.
