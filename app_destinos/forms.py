from django import forms
from .models import Destino

class DestinoForm(forms.ModelForm):
    class Meta:
        model = Destino
        fields = ['nombre_ciudad', 'pais', 'continente', 'descripcion_corta', 'moneda_local', 'foto_destino']