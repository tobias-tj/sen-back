from django.db import models

class Fenomeno(models.Model):
    tipo = models.CharField(max_length=50)
    descripcion = models.TextField()

    class Meta:
        db_table= "fenomenos"