import flet as ft
from src.model.usuario_model import Usuario
from src.model.album_model import Album
from src.view.tela_login_view import LoginView
from src.view.adicionar_album_view import Album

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

class CadastroUsuarioView(ft.View):
    def __init__(self, pagina: ft.Page):
        super().__init__()
        self.route = "/cadastro"
        self.bgcolor= ROXO_ESCURO

        self.pagina = pagina

        self.horizontal_alignment= ft.CrossAxisAlignment.CENTER
        self.vertical_alignment= ft.CrossAxisAlignment.CENTER

        logo= ft.Image("documents/img/Capturar.PNG" ,width=500, height=400)

        self.campo_usuario = ft.TextField(label= "Nome de usuário",
                                     border_color= BRANCO,
                                     border_radius=8,
                                     border_width=2, color='#ffffff')

        self.campo_senha = ft.TextField(label= "Senha",
                                     border_color= BRANCO,
                                     border_radius=8,
                                     border_width=2, password= True, can_reveal_password=True, color='#ffffff')
        
        subtitulo = ft.Text(value="CRIE UMA CONTA NO MUSIC LIBARY!", size=30, weight="bold",
                        font_family=FONTE_PRINCIPAL, color= LAVANDA)

        botao_cadastrar= ft.Button(content="CADASTRAR" , bgcolor=ROXO, color= BRANCO, width=200, on_click= self.cadastrar)

        botao_voltar= ft.TextButton(content=ft.Text(value="JÁ TEM UMA CONTA? CLIQUE AQUI", text_align="CENTER", color= BRANCO), width=200, on_click=self.ir_login)

        self.controls=[logo, subtitulo, self.campo_usuario, self.campo_senha, botao_cadastrar, botao_voltar]

    def cadastrar(self):
        usuario = self.campo_usuario.value
        senha = self.campo_senha.value

        if usuario == "" or senha == "":
            self.pagina.show_dialog(ft.SnackBar(ft.Text("Erro ao tentar cadastrar!"), bgcolor="#830000"))
            return

        resultado = Usuario().cadastrar(usuario,senha)

        if resultado == True:
            self.pagina.show_dialog(ft.SnackBar(ft.Text("Cadastro realizado!"), bgcolor="#414141"))
        else:
            self.pagina.show_dialog(ft.SnackBar(ft.Text("Erro ao tentar cadastrar!"), bgcolor="#830000"))

    async def ir_login(self):
        await self.pagina.push_route("/login")