from django.db import models

class Destino(models.Model):
    nombre_ciudad = models.CharField(max_length=100, help_text="Nombre de la ciudad de destino") # Corregido help_text
    pais = models.CharField(max_length=100)
    continente = models.CharField(max_length=100)
    descripcion_corta = models.TextField(max_length=100)
    moneda_local = models.CharField(max_length=100)
    foto_destino = models.ImageField(upload_to='img_destinos/', blank=True, null=True)

    def __str__(self):
        return self.nombre_ciudad # Corregido a self.nombre_ciudad

    class Meta:
        verbose_name = "Destino"
        verbose_name_plural = "Destinos"

class PaquetesTurismo(models.Model):
    nombre_paquete = models.CharField(max_length=100)
    duracion_dias = models.IntegerField()
    # Corregido el tipo de campo a models.DecimalField y añadidas precisiones
    precio_base = models.DecimalField(max_digits=10, decimal_places=2) 
    # Corregido el related_name
    id_destino = models.ForeignKey(Destino, on_delete=models.CASCADE, related_name='paquetes') 
    # Eliminado el max_length incorrecto
    incluye_vuelo = models.BooleanField() 

    def __str__(self):
        # Corregido para usar campos existentes
        return f"{self.nombre_paquete} - {self.id_destino.nombre_ciudad}"

    class Meta:
        verbose_name = "PaqueteTurismo"
        verbose_name_plural = "PaquetesTurismo"