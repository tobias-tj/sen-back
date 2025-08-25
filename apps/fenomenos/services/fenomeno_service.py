from ..repository.fenomeno_repository import FenomenoRepository

class FenomenoService:
    def __init__(self):
        self.repo = FenomenoRepository()

    def listar_fenomenos(self):
        return self.repo.listar_fenomenos(), None

    def buscar_por_tipo(self, tipo):
        fenomeno = self.repo.buscar_fenomeno(tipo)
        if not fenomeno:
            return None, "Fenómeno no encontrado"
        return fenomeno, None
