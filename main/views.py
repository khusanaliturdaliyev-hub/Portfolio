from django.shortcuts import render
from .models import Profile, Service, Stat, Project


def home(request):
    profile = Profile.objects.first()
    services = Service.objects.all()
    stats = Stat.objects.all()
    projects = Project.objects.all()

    return render(request, "home.html", {
        "profile": profile,
        "services": services,
        "stats": stats,
        "projects": projects,
    })
