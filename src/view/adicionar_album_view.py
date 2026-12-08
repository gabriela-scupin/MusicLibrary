
import flet as ft
from src.model.album_model import Album

# PALETA DE CORES
ROXO_ESCURO = "#21152E"
ROXO = "#7046A3"
LILAS = "#B995D6"
LAVANDA = "#E9DDF2"
BRANCO = "#F8F5FA"
GRAFITE = "#29232F"
DOURADO = "#D6B56D"

# FONTES
FONTE_PRINCIPAL = "Poppins"
FONTE_SECUNDARIA = "Georgia"


class AdicionarAlbumView(ft.View):
    def __init__(self, pagina: ft.Page):
        super().__init__()

        self.pagina = pagina
        self.route = "/adicionar_album"
        self.vertical_alignment = ft.MainAxisAlignment.CENTER

        self.bgcolor = ROXO_ESCURO
        self.horizontal_alignment = ft.CrossAxisAlignment.CENTER

        titulo = ft.Text(
            value="CADASTRO DE ALBUM",
            weight="bold",
            font_family=FONTE_SECUNDARIA, width= 300, color=LILAS)

        self.id_usuario = pagina.session.store.get("usuario_logado")["id_usuario"]

        self.campo_titulo = ft.TextField(label="Título do Álbum", color='#ffffff')
        self.campo_ano = ft.TextField(label="Ano de lançamento", color='#ffffff')
        self.campo_formato = ft.TextField(label="Formato de reprodução", color='#ffffff')
        self.campo_nome_artista = ft.TextField(label="Nome do artista", color='#ffffff')
        self.campo_capa= ft.TextField(label="Cole o link url da capa do albúm", color='#ffffff')

        botao_cadastrar = ft.Button(
            content="Cadastrar",
            on_click=self.incluir,
            bgcolor=ROXO)

        self.controls = [
            titulo,
            self.campo_titulo,
            self.campo_ano,
            self.campo_formato,
            self.campo_nome_artista,
            self.campo_capa,
            botao_cadastrar]

    def incluir(self, e):
        titulo = self.campo_titulo.value
        ano = self.campo_ano.value
        formato = self.campo_formato.value
        nome_artista = self.campo_nome_artista.value
        capa = self.campo_capa.value

        resultado = Album().incluir(
            titulo,
            ano,
            formato,
            nome_artista,
            self.id_usuario,
            capa)

        if resultado:
            self.pagina.show_dialog(
                ft.SnackBar(
                    ft.Text("Cadastro do Álbum efetuado com sucesso!"),
                    bgcolor="#044e00"))
        else:
            self.pagina.show_dialog(
                ft.SnackBar(
                    ft.Text("Erro ao cadastrar. Entre em contato com o administrador"),
                    bgcolor="#ca000d"))
