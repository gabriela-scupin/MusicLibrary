import flet as ft
from src.model.album_model import Album
from datetime import datetime

class AdicionarAlbumView(ft.View):
    def __init__(self,pagina:ft.Page):
        super().__init__()


        self.pagina= pagina
        self.route = "/adicionaralbum"
        self.vertical_alignment="CENTER"   
        titulo= ft.Text(value="TELA DE CADASTRO DE ALBUM",weight="bold",font_family="arial")

        # Define a cor de fundo da página
        self.bgcolor = "#d3a4fa"
        # Centraliza os componentes horizontalmente
        self.horizontal_alignment = ft.CrossAxisAlignment.CENTER

        botao_cadastrar= ft.Button(content="Cadastrar", on_click=self.incluir)

        self.controls = [titulo, botao_cadastrar]

    def incluir(self):
        titulo= self.campo_titulo.value
        ano= self.campo_ano.value
        formato= self.campo_formato.value
        nome_artista= self.campo_nome_artista.value

        self.campo_titulo = ft.TextField(label="Título do Albúm")
        self.campo_ano= ft.TextField(label="Ano de lançamento")
        self.campo_formato= ft.TextField(label="Formato de reprodução")
        self.campo_nome_artista= ft.TextField(label="Nome do artista")


        
        resultado = Album().incluir(self.campo_titulo, self.campo_ano, self.campo_formato, self.campo_nome_artista)


        if resultado == True:
            self.pagina.show_dialog(ft.SnackBar(ft.Text("Cadastro do Albúm efeituado com sucesso!"), bgcolor="#044e00"))
        else:
            self.pagina.show_dialog(ft.SnackBar(ft.Text("Erro ao cadastrar. Entre em contato com o adiministrador"), bgcolor="#ca000d"))