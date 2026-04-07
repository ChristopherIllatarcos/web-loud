from django.db import models

# Create your models here.


class VersoLoud(models.Model):
    CATEGORIAS = [
        ('gira', 'Infierno de Gira'),
        ('equipo', 'Equipo de Poder'),
        ('arte', 'Arte y Caos'),
    ]

    titulo = models.CharField(max_length=150, verbose_name="Título del Archivo")
    subtitulo = models.CharField(max_length=200, blank=True, verbose_name="Subtítulo/Descripción corta")
    imagen = models.ImageField(upload_to='versos_loud/', verbose_name="Imagen de Archivo")
    categoria = models.CharField(max_length=20, choices=CATEGORIAS, default='gira')
    fecha_creacion = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Verso Loud"
        verbose_name_plural = "Versos Loud"
        ordering = ['-fecha_creacion']

    def __str__(self):
        return f"{self.titulo} - {self.get_categoria_display()}"

class Tiempo(models.Model):
    titulo_principal = models.CharField(max_length=100, default="¡PRÓXIMAMENTE!", verbose_name="Título Grande")
    subtitulo = models.CharField(max_length=100, default="LÍNEA DE TIEMPO", verbose_name="Etiqueta Superior")
    descripcion = models.TextField(verbose_name="Descripción de la Cronología")
    imagen_fondo = models.ImageField(upload_to='tiempo/', verbose_name="Imagen de Fondo")
    orden = models.PositiveIntegerField(default=0, verbose_name="Orden de aparición")
    activo = models.BooleanField(default=True, verbose_name="¿Mostrar en la web?")

    class Meta:
        verbose_name = "Hito de Tiempo"
        verbose_name_plural = "Línea de Tiempo"
        ordering = ['orden']

    def __str__(self):
        return f"{self.subtitulo} - {self.titulo_principal}"
    
class VideoPortada(models.Model):
    titulo = models.CharField(max_length=100, verbose_name="Nombre del Video")
    video_archivo = models.FileField(upload_to='videos_portada/', verbose_name="Archivo MP4")
    activo = models.BooleanField(default=False, verbose_name="¿Video Actual?")

    class Meta:
        verbose_name = "Video de Portada"
        verbose_name_plural = "Videos de Portada"

    def __str__(self):
        return self.titulo
    

class Disco(models.Model):
    titulo = models.CharField(max_length=200, verbose_name="Título del Álbum")
    portada = models.ImageField(upload_to='discografia/', verbose_name="Portada del Disco")
    # Cambiamos 'año' por 'fecha_lanzamiento' para tener el formato completo
    fecha_lanzamiento = models.DateField(verbose_name="Fecha de Lanzamiento") 
    link_spotify = models.URLField(max_length=500, blank=True, verbose_name="Link a Spotify")
    orden = models.IntegerField(default=0, verbose_name="Orden")

    class Meta:
        verbose_name = "Disco"
        verbose_name_plural = "Discografía"
        ordering = ['-fecha_lanzamiento'] # Los más nuevos arriba

    def __str__(self):
        return self.titulo
    
class TiendaSeccion(models.Model):
    titulo_izquierda = models.CharField(max_length=100, default="STORES")
    imagen_collage = models.ImageField(upload_to='tienda/', verbose_name="Imagen Collage")
    
    # Agregamos blank=True para que no sea obligatorio en el Admin
    link_collectibles = models.URLField(verbose_name="Link Collectibles", blank=True, null=True)
    link_merch = models.URLField(verbose_name="Link Merch", blank=True, null=True)
    
    activo = models.BooleanField(default=True)

    class Meta:
        verbose_name = "Sección Tienda"
        verbose_name_plural = "Sección Tienda"

    def __str__(self):
        return self.titulo_izquierda

class TourDate(models.Model):
    fecha = models.DateField(verbose_name="Fecha del Show")
    festival = models.CharField(max_length=200, verbose_name="Nombre del Evento/Festival")
    ciudad = models.CharField(max_length=200, verbose_name="Ciudad y País")
    link_tickets = models.URLField(max_length=500, blank=True, null=True, verbose_name="Link a Entradas")
    is_active = models.BooleanField(default=True, verbose_name="Mostrar en la web")

    class Meta:
        verbose_name = "Fecha de Gira"
        verbose_name_plural = "Próximas Giras"
        ordering = ['fecha']

    def __str__(self):
        return f"{self.fecha} - {self.festival}"