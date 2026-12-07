from django.shortcuts import render
from aboutme.models import Certifications, Education, Skills
from projects.models import Projects
from .models import HomeProfile, HomeStat, Specialty


def home_view(request):
    profile = HomeProfile.objects.first()
    tech_badges = Skills.objects.all()
    latest_education = Education.objects.order_by('-year_of_pass').first()
    stat_values = {
        'projects_count': Projects.objects.count(),
        'certifications_count': Certifications.objects.count(),
        'skills_count': tech_badges.count(),
        'education_cgpa': latest_education.cgpa if latest_education else '',
        'education_grad_year': latest_education.year_of_pass if latest_education else '',
    }
    stats = list(HomeStat.objects.all())
    for stat in stats:
        stat.display_value = stat_values.get(stat.source, stat.number)
    specialties = Specialty.objects.all()
    return render(request, 'home.html', {
        'profile': profile,
        'tech_badges': tech_badges,
        'stats': stats,
        'specialties': specialties,
    })
