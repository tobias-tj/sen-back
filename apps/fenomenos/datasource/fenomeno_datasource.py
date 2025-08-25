from apps.fenomenos.models import Fenomeno

class FenomenoDataSource:
    def obtener_todos(self):
        return Fenomeno.objects.all()

    def obtener_por_tipo(self, tipo):
        try:
            return Fenomeno.objects.get(tipo=tipo)
        except Fenomeno.DoesNotExist:
            return None
