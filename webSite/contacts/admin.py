
from django.contrib import admin
from .models import ContactForm


@admin.register(ContactForm)
class ContactFormAdmin(admin.ModelAdmin):
    list_display = (
        'your_name',
        'email',
        'company',
        'date_of_message',
    )

    search_fields = ('your_name', 'email', 'company')
    list_filter = ('date_of_message',)
    ordering = ('-date_of_message',)
