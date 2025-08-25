from ..datasource.fenomeno_datasource import FenomenoDataSource

class FenomenoRepository:
    def __init__(self):
        self.datasource = FenomenoDataSource()

    def listar_fenomenos(self):
        return self.datasource.obtener_todos()

    def buscar_fenomeno(self, tipo):
        return self.datasource.obtener_por_tipo(tipo)