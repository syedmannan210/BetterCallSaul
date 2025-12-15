from django.contrib import admin
from Contact.models import Contact


class ContactAdmin(admin.ModelAdmin):
    list_display = ('contact_name','contact_email','contact_subject','contact_message','date_submitted')
    ordering = ('-date_submitted',)
admin.site.register(Contact,ContactAdmin)
# Register your models here.
