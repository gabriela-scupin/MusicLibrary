from src.database.conexao import Conexao

class Usuario:
    def __init__(self):
        pass

    @staticmethod
    def cadastrar(nome: str, senha:str) -> bool:
        conexao, cursor = Conexao().conectar()

        try:

            if not conexao:
                print ("Erro ao tentar conectar!")
                return False

            cursor.execute("INSERT INTO tb_usuarios (nome, senha) VALUES (%s, %s)", [nome, senha])
            
            conexao.commit()
            conexao.close()

            return True

        except Exception as e:
            print(f"ERRO AO INSERIR {e}")
            return False


    @staticmethod
    def verificar(nome:str, senha: str) -> dict:
        conexao, cursor = Conexao().conectar()

        if not conexao:
            print ("Erro ao tentar verificar!")
            return None

        cursor.execute("SELECT * FROM tb_usuarios where login = %s and senha = %s;", [nome, senha])

        resultado = cursor.fetchone()

        conexao.close()
        return resultado
    
    def __init__(self):
        pass