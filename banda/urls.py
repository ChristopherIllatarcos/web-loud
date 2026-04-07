# banda/urls.py
from django.urls import path
from . import views

# El app_name es para que Django sepa que estas rutas pertenecen a 'banda'
app_name = 'banda'

urlpatterns = [
    path('', views.home, name='home'),
    path('tour/proximas-giras/', views.tour_view, name='proximas_giras'),
]