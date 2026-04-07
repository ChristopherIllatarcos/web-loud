from django.contrib import admin
from .models import VersoLoud, Tiempo, VideoPortada, Disco, TiendaSeccion, TourDate
from django.utils.html import format_html

@admin.register(VersoLoud)
class VersoLoudAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'categoria', 'mostrar_miniatura', 'fecha_creacion')
    list_filter = ('categoria',)
    search_fields = ('titulo', 'subtitulo')

    def mostrar_miniatura(self, obj):
        if obj.imagen:
            return format_html('<img src="{}" style="width: 50px; height: auto; border-radius: 5px;" />', obj.imagen.url)
        return "Sin imagen"
    
    mostrar_miniatura.short_description = "Vista Previa"

@admin.register(Tiempo)
class TiempoAdmin(admin.ModelAdmin):
    # 1. Definimos qué columnas ver
    list_display = ('orden', 'mostrar_miniatura', 'subtitulo', 'titulo_principal', 'activo')
    
    # 2. Hacemos que el campo 'subtitulo' sea el link para entrar a editar
    # Esto soluciona el Error E124
    list_display_links = ('subtitulo',)
    
    # 3. Permitimos editar el orden y el estado activo directamente desde la lista
    list_editable = ('orden', 'activo')
    
    list_filter = ('activo',)
    search_fields = ('titulo_principal', 'subtitulo')

    # Función para ver la miniatura en el panel
    def mostrar_miniatura(self, obj):
        if obj.imagen_fondo:
            return format_html('<img src="{}" style="width: 50px; height: 30px; object-fit: cover; border-radius: 3px; border: 1px solid #444;" />', obj.imagen_fondo.url)
        return "Sin imagen"
    
    mostrar_miniatura.short_description = "Vista Previa"

@admin.register(VideoPortada)
class VideoPortadaAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'activo')
    list_editable = ('activo',)

    def save_model(self, request, obj, form, change):
        if obj.activo:
            # Desactivar todos los demás videos
            VideoPortada.objects.exclude(pk=obj.pk).update(activo=False)
        super().save_model(request, obj, form, change)

@admin.register(Disco)
class DiscoAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'fecha_lanzamiento', 'orden') 
    list_editable = ('orden',)
    search_fields = ('titulo', 'fecha_lanzamiento')

@admin.register(TiendaSeccion)
class TiendaSeccionAdmin(admin.ModelAdmin):
    # 1. 'activo' DEBE estar aquí para que funcione list_editable
    list_display = ('titulo_izquierda', 'activo')
    
    # 2. Ahora sí coinciden
    list_editable = ('activo',) 
    
    fieldsets = (
        ('Configuración Principal', {
            'fields': ('titulo_izquierda', 'activo')
        }),
        ('Imagen del Collage', {
            'fields': ('imagen_collage',),
        }),
        ('Enlaces (Opcionales)', {
            'fields': ('link_collectibles', 'link_merch'),
        }),
    )


@admin.register(TourDate)
class TourDateAdmin(admin.ModelAdmin):
    # Columnas que se verán en la lista del admin
    list_display = ('fecha', 'festival', 'ciudad', 'is_active')
    
    # Filtros laterales para encontrar fechas rápido
    list_filter = ('is_active', 'fecha')
    
    # Buscador por nombre de festival o ciudad
    search_fields = ('festival', 'ciudad')
    
    # Ordenar por fecha (la más cercana primero)
    ordering = ('fecha',)

    # Esto hace que el admin se vea más limpio
    fieldsets = (
        ('Información del Show', {
            'fields': ('fecha', 'festival', 'ciudad')
        }),
        ('Opciones de Venta', {
            'fields': ('link_tickets', 'is_active')
        }),
    )