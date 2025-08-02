from django.shortcuts import render
from .models import Actualite

def index(request):
    actualites = Actualite.objects.all().order_by('-date_pub')  # Pour avoir les plus récentes d'abord
    return render(request, 'actualites/index.html', {'actualites': actualites})