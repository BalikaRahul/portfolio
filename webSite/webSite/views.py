from django.shortcuts import render, redirect
from django.contrib import messages
from contacts.forms import ContactFormForm


def home(request):
    return render(request, 'home.html')


def about(request):
    return render(request, 'about.html')


def index(request):
    return render(request, 'index.html')


def contacts(request):
    if request.method == 'POST':
        form = ContactFormForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, f"Thank you, {form.cleaned_data['your_name']}! Your message has been sent successfully.")
            return redirect('contacts')
        else:
            messages.error(request, "Please correct the errors below.")
    else:
        form = ContactFormForm()
    return render(request, 'contacts.html', {'form': form})


def projects(request):
    return render(request, 'projects.html')


def skills(request):
    return render(request, 'skills.html')
