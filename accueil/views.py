from django.shortcuts import render
from .models import RestoDescription

# Create your views here.
def set_home_description(request):
    descriptions = RestoDescription.objects.all()
    return render(request, 'accueil/index.html', {'descriptions' : descriptions})
