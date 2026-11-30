from src.database.conexao import Conexao


class Album:
    def __init__(self):
        pass

    @staticmethod
    def cadastrar (titulo_album: str, ano: str, formato: str, nome_artista:str, caminho_capa: str=None)-> int:
        conexao, cursor = Conexao().conectar()

        if not conexao:
            print("ERRO AO CONECTAR")
            return None

        try:
            cursor.execute("INSERT INTO tb_album ( titulo_album, ano, formato, nome_artista) VALUES ( %s, %s, %s, %s)", [ titulo_album, ano, formato, nome_artista])


            id_album = cursor.lastrowid

            conexao.commit()
            conexao.close()

            return id_album
        
        except Exception as e:
            print (f"ERRO AO INSERIR: {e}")
            return None

    @staticmethod
    def excluir(id_album: int) -> bool:
        conexao, cursor = Conexao().conectar()

        if not conexao:
            print("Erro em conexão!")
            return None
        
        try:
            cursor.execute("SELECT id_album FROM tb_despesas WHERE id_despesa= %s;", [id_album])

            conexao.commit()
            conexao.close()

            return True
        
        except Exception as e:
            print(f"ERRO AO EXCLUIR: {e}")
            return False