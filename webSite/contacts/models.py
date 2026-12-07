
from django.db import models


class ContactForm(models.Model):
    your_name = models.CharField(max_length=250)
    email = models.EmailField(max_length=250)
    company = models.CharField(max_length=500, blank=True)
    offer = models.TextField()
    date_of_message = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.your_name
