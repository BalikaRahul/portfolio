from django.shortcuts import render
from .models import Skills, Education, Longdesc, Shortdesc, Certifications, CoreValue, QuickHighlight


def aboutme(request):
    shortdesc = Shortdesc.objects.first()
    longdesc = Longdesc.objects.all()
    core_values = CoreValue.objects.all()
    education = Education.objects.all()
    quick_highlights = QuickHighlight.objects.all()
    certifications = Certifications.objects.all()
    skills = Skills.objects.all()
    return render(request, 'about.html', {
        'shortdesc': shortdesc,
        'longdesc': longdesc,
        'core_values': core_values,
        'education': education,
        'quick_highlights': quick_highlights,
        'certifications': certifications,
        'skills': skills,
    })
