
from django.shortcuts import render, redirect
from .forms import ContactFormForm


def contacts(request):

    if request.method == 'POST':
        form = ContactFormForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('contacts')

    else:
        form = ContactFormForm()

    return render(request, 'contacts.html', {'form': form})
