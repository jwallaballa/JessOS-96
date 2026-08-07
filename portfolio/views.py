from django.shortcuts import render
from .models import Project, ActiveThought


def index(request):
    context = {
        'projects': Project.objects.all(),
        'latest_thought': ActiveThought.objects.first(),
    }
    return render(request, 'portfolio/landing.html', context)
