from django.db import models

class Persona(models.Model):
    nombre = models.CharField(max_length = 20,null=True)
    apellido = models.CharField(max_length= 30,null=True)
    edad = models.IntegerField()
