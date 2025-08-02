from django.shortcuts import render
from django.http import HttpResponse
from .models import MessageContact
from django.shortcuts import render, redirect
from django.contrib import messages
from .models import ImageGalerie


def home(request):
    return render (request, "home.html")

def apropos(request):
        return render(request, "apropos.html")
def a_propos(request):
        return render(request, "a_propos.html") 
def lieux(request):
        return render(request, "lieux.html") 
def hebergement(request):
    return render(request, "hebergement.html")
def culture(request):
        return render(request, "culture.html")  
def success(request):
        return HttpResponse("Votre message à été envoyé avec succès")
def galerie(request):
        return render(request, 'galerie.html')                 
def contact(request):
    if request.method == 'POST':
        nom = request.POST.get('nom')
        email = request.POST.get('email')
        sujet = request.POST.get('sujet')
        message_text = request.POST.get('message')

        # Enregistrer dans la base de données
        MessageContact.objects.create(
            nom=nom,
            email=email,
            sujet=sujet,
            message=message_text
        )
        messages.success(request, "Votre message a été enregistré avec succès.")
        return redirect('contact')  # Remplace par le nom de ton URL

    return render(request, 'contact.html')

def galerie(request):
    images = ImageGalerie.objects.all()
    return render(request, 'galerie.html', {'images': images})