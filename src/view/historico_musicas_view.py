import flet as ft
from src.model. album_model import Album


class HistoricoMusicasView(ft.View):
    def __init__(self, pagina: ft.Page):
        super().__init__()

        self.pagina = pagina
        self.route = "/historico_musicas"

        self.bgcolor = "#F8F5FA"
        self.padding = 30
        self.horizontal_alignment = ft.CrossAxisAlignment.CENTER

        titulo = ft.Text(
            value="MINHA BIBLIOTECA",
            size=30,
            weight="bold",
            color="#21152E")

        self.lista_albuns = ft.Column(
            controls=[])

        self.id_usuario = pagina.session.store.get("usuario_logado")[0]

        self.controls = [
            titulo,
            self.lista_albuns]


