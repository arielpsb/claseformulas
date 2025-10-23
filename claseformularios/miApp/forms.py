from django import forms
from .models import Persona

class PersonaForm(forms.ModelForm):
   class Meta:
      model = Persona
      fields = '__all__'

def clean_nombre(self):
      nombre = self.cleaned_data['nombre']
      if nombre.length >= 50:
         raise forms.ValidationError("EL nombre no puede ser mas largo que 50")
      return nombre