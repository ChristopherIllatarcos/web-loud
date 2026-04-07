from django.shortcuts import render
from .models import VersoLoud, Tiempo, VideoPortada, Disco, TiendaSeccion, TourDate

# Create your views here.

def home(request):
    # Traemos todos los versos subidos, ordenados por fecha
    versos = VersoLoud.objects.all()
    tiempos = Tiempo.objects.all() 
    video_home = VideoPortada.objects.filter(activo=True).first()
    discos = Disco.objects.all().order_by('-fecha_lanzamiento')
    tienda_seccion = TiendaSeccion.objects.filter(activo=True).first()
    proximos_eventos = TourDate.objects.all().order_by('fecha')[:3]

    # Esto DEBE aparecer en tu terminal cuando refresques la web
    print(f"\n>>> DEBUG: Registros en Tiempo: {tiempos.count()}")
    print(f"\n>>> DEBUG: Video de portada activo: {video_home}")
    print(f"\n>>> DEBUG: Discos en discografía: {discos.count()}")

    return render(request, 'banda/index.html', {
        'versos': versos,
        'tiempos': tiempos,
        'video_home': video_home,
        'discos': discos,
        'tienda': tienda_seccion,
        'tours': proximos_eventos
    })

def tour_view(request):
    # Esto le dice a Django: "Ve a la base de datos y dame todos los shows activos"
    proximas_giras = TourDate.objects.filter(is_active=True).order_by('fecha')
    
    context = {
        'tours': proximas_giras 
    }
    
    return render(request, 'banda/sub_menu/tour.html', context)