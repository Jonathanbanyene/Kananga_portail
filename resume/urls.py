from django.urls import path
from . import views

urlpatterns = [
    path("",views.home,name="home"),
    path("a-propos/", views.apropos,name="a-propos"),
    path("lieux/", views.lieux, name="lieux"),
    path("hebergement/", views.hebergement, name="hebergement"),
    path("culture/", views.culture, name="culture"),
    path("contact/", views.contact, name="contact"),
    path('galerie/', views.galerie, name='galerie'),
    path('galerie/', views.galerie, name='galerie'),
]
