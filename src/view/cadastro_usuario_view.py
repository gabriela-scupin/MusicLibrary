import flet as ft
from src.model.usuario_model import Usuario

class CadastroUsuarioView(ft.View):
    def __init__(self, pagina: ft.Page):
        super().__init__()
        self.route = "/cadastro"
        self.bgcolor= "#e4e0e3" 

        self.pagina = pagina

        self.horizontal_alignment= ft.CrossAxisAlignment.CENTER
        self.vertical_alignment= ft.CrossAxisAlignment.CENTER

        self.campo_usuario = ft.TextField(label= "Nome de usuário",
                                     border_color= "#000000",
                                     border_radius=8,
                                     border_width=1)

        self.campo_senha = ft.TextField(label= "Senha",
                                     border_color= "#000000",
                                     border_radius=8,
                                     border_width=1, password= True, can_reveal_password=True)
        

        botao_cadastrar= ft.Button(content="CADASTRAR" , width=200, on_click= self.cadastrar)

        self.controls=[self.campo_usuario, self.campo_senha, botao_cadastrar]

    def cadastrar(self):
        usuario = self.campo_usuario.value
        senha = self.campo_senha.value

        resultado = Usuario().cadastrar(usuario,senha)

        if resultado == True:
            self.pagina.show_dialog(ft.SnackBar(ft.Text("Cadastro realizado!"), bgcolor="#414141"))
        else:
            self.pagina.show_dialog(ft.SnackBar(ft.Text("Erro ao tentar cadastrar!"), bgcolor="#830000"))
