import flet as ft
from src.view.adicionar_album_view import AdicionarAlbumView
from src.view.cadastro_usuario_view import CadastroUsuarioView
from src.view.tela_login_view import LoginView
from src.view.historico_musicas_view import HistoricoMusicasView

def main(page: ft.Page):
    page.window.width= 900
    page.window.height= 1000
    page.title= "Cadastro de Usuário"


    def navegacao(componente):
        item_clicado = componente.control.selected_index
        if item_clicado == 0:
            page.navigate("/adicionar_album")

        elif item_clicado == 1:
            page.navigate("/historico_musicas")

        elif item_clicado == 2:
            page.navigate("/login")


    barra_navegacao = ft.NavigationBar(destinations=[ft.NavigationBarDestination(icon=ft.Icons.ADD, label="Adicionar albúm"),
                                                     ft.NavigationBarDestination(icon=ft.Icons.ACCOUNT_BOX_OUTLINED, label="Histórico de albuns"),
                                ft.NavigationBarDestination(icon=ft.Icons.EXIT_TO_APP, label="Sair")], on_change=navegacao)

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
            tela_adicionar_album.navigation_bar= barra_navegacao
            tela_adicionar_album.navigation_bar= barra_navegacao
            page.views.append(tela_adicionar_album)

        elif page.route == "/historico_musicas":
            tela_historico = HistoricoMusicasView(page)
            tela_historico.navigation_bar= barra_navegacao
            page.views.append(tela_historico)

    page.on_route_change = roteamento
    roteamento()

    page.navigate("/cadastro")

    page.update()    

ft.run(main)