from django.shortcuts import render
from .models import Projects, Category


def projects_list(request):
    projects = Projects.objects.select_related('category_name').all()
    category = Category.objects.all()
    for project in projects:
        project.tech_list = [tech.strip() for tech in project.Tech_stack.split(',') if tech.strip()]
    return render(request, 'projects.html', {
        'category': category,
        'projects': projects,
    })
