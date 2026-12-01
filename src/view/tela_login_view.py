import flet as ft
from src.model.usuario_model import Usuario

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

class LoginView(ft.View):
    def __init__(self, page: ft.Page):
        super().__init__()
        
        self.route= "/login"
        self.bgcolor= ROXO 

        self.horizontal_alignment= ft.CrossAxisAlignment.CENTER
        self.vertical_alignment= ft.CrossAxisAlignment.CENTER

        self.campo_usuario = ft.TextField(label= "Faça login",
                                     border_color= GRAFITE,
                                     bgcolor= GRAFITE,
                                     border_radius=8,
                                     border_width=1)

        self.campo_senha = ft.TextField(label= "Senha",
                                     border_color= GRAFITE,
                                     bgcolor= GRAFITE,
                                     border_radius=8,
                                     border_width=1, password= True, can_reveal_password=True)
        
        subtitulo = ft.Text(value="ENTRE NA CONTA JA EXISTENTE", size=30, weight="bold",
                          font_family= FONTE_PRINCIPAL, color= ROXO_ESCURO)

        botao_cadastrar= ft.Button(content="ENTRAR" , width=200, bgcolor=LILAS, on_click= self.logar)

        botao_voltar= ft.TextButton(content=ft.Text(value="VOLTE PARA O INICIO", text_align="CENTER", color= GRAFITE), width=200, on_click=self.ir_cadastro)


        self.controls=[subtitulo, self.campo_usuario, self.campo_senha, botao_cadastrar, botao_voltar]

    async def ir_principal(self):
        await self.page.push_route("/adicionar_album")
    async def ir_cadastro(self):
        await self.page.push_route("/cadastro")

    async def logar(self):
        usuario = self.campo_usuario.value
        senha= self.campo_senha.value

        resultado = Usuario().verificar(usuario,senha)

        if resultado is not None:
            self.page.show_dialog(ft.SnackBar(ft.Text("Login realizado com sucesso!"),
                                                bgcolor="#1f992a"))
            self.page.session.store.set("usuario_logado", resultado)
            await self.ir_principal()
                                                
        else:
            
            self.page.show_dialog(ft.SnackBar(ft.Text("Insira as credencias para realiar o login!"),
                                                bgcolor="#b91414"))