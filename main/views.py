from django.shortcuts import render, get_object_or_404
from .models import Project


def home(request):
    return render(request, 'main/home.html')


def projects(request):
    projects = Project.objects.all()

    return render(
        request,
        'main/projects.html',
        {'projects': projects}
    )


def project_detail(request, id):
    project = get_object_or_404(Project, id=id)

    return render(
        request,
        'main/project_detail.html',
        {'project': project}
    )