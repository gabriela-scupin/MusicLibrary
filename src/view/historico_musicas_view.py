import flet as ft
from src.model.album_model import Album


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
            controls=[], height= 800, scroll= ft.ScrollMode.ALWAYS)

        self.id_usuario = pagina.session.store.get("usuario_logado")["id_usuario"]

        self.controls =[
            titulo,
            self.lista_albuns]


        self.buscar_albuns()



    def buscar_albuns(self):
        albuns = Album.listar(self.id_usuario)

        if albuns:
            for album in albuns:
                card = ft.Container(
                    bgcolor="#E9DDF2",
                    border_radius=15,
                    padding=20,
                    content=ft.Column(
                        controls=[
                            ft.Image(
                                src=album['caminho_capa'],
                                width=150,
                                height=150,
                                fit=ft.BoxFit.CONTAIN
                            ),
                            ft.Text(album['titulo_album'], size=20, weight="bold"),
                            ft.Text(f"Artista: {album['nome_artista']}"),
                            ft.Text(f"Ano: {album['ano']}"),
                            ft.Text(f"Formato: {album['formato']}")
                        ]
                    )
                )

                self.lista_albuns.controls.append(card)

        else:
            self.lista_albuns.controls.append(
                ft.Text("Nenhum álbum cadastrado ainda.")
            )

    def excluir(self):
        