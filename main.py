import flet as ft
from src.view.adicionar_album_view import AdicionarAlbumView
from src.view.cadastro_usuario_view import CadastroUsuarioView


def main(page: ft.Page):
    page.window.width= 900
    page.window.height= 800
    page.title= "Cadastro de Usuário"


    def navegacao(componente):
        item_clicado = componente.control.selected_index
        if item_clicado == 0:
            page.navigate("/cadastro")
        elif item_clicado == 1:
            page.navigate("/adicionaralbum")

    barra_navegacao = ft.NavigationBar(destinations=[ft.NavigationBarDestination(icon=ft.Icons.CIRCLE, label="Login"),
            ft.NavigationBarDestination(icon=ft.Icons.ADD, label="Adicionar albúm")])
        

    def roteamento(e=None):
        page.views.clear()

        if page.route == "/cadastro":
            tela_cadastro_usuario = CadastroUsuarioView(page)
            page.views.append(tela_cadastro_usuario)

        elif page.route == "/login":
            tela_login = LoginView(page)
            page.views.append(tela_login)

        elif page.route == "/adicionar_album":
            tela_adicionar_album = AdicionarAlbumView(page)
            page.views.append(tela_adicionar_album)
        

    page.on_route_change = roteamento
    roteamento()

    page.navigate("/cadastro")
    

ft.run(main)