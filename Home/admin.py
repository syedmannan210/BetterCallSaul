from django.contrib import admin
from Home.models import Home


class HomeAdmin(admin.ModelAdmin):
    list_display = ('home_title','home_des')

admin.site.register(Home,HomeAdmin)
# Register your models here.
