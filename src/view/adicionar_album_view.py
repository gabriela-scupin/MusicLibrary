
import flet as ft
from src.model.album_model import Album

class AdicionarAlbumView(ft.View):
    def __init__(self, pagina: ft.Page):
        super().__init__()

        self.pagina = pagina
        self.route = "/adicionar_album"
        self.vertical_alignment = ft.MainAxisAlignment.CENTER

        self.bgcolor = "#d3a4fa"
        self.horizontal_alignment = ft.CrossAxisAlignment.CENTER

        titulo = ft.Text(
            value="TELA DE CADASTRO DE ALBUM",
            weight="bold",
            font_family="arial")

        self.id_usuario = pagina.session.store.get("usuario_logado")["id_usuario"]

        self.campo_titulo = ft.TextField(label="Título do Álbum")
        self.campo_ano = ft.TextField(label="Ano de lançamento")
        self.campo_formato = ft.TextField(label="Formato de reprodução")
        self.campo_nome_artista = ft.TextField(label="Nome do artista")

        botao_cadastrar = ft.Button(
            content="Cadastrar",
            on_click=self.incluir)

        self.controls = [
            titulo,
            self.campo_titulo,
            self.campo_ano,
            self.campo_formato,
            self.campo_nome_artista,
            botao_cadastrar]

    def incluir(self, e):
        titulo = self.campo_titulo.value
        ano = self.campo_ano.value
        formato = self.campo_formato.value
        nome_artista = self.campo_nome_artista.value

        resultado = Album().incluir(
            titulo,
            ano,
            formato,
            nome_artista,
            self.id_usuario)

        if resultado ==True:
            self.pagina.show_dialog(
                ft.SnackBar(
                    ft.Text("Cadastro do Álbum efetuado com sucesso!"),
                    bgcolor="#044e00"))
        else:
            self.pagina.show_dialog(
                ft.SnackBar(
                    ft.Text("Erro ao cadastrar. Entre em contato com o administrador"),
                    bgcolor="#ca000d"))
