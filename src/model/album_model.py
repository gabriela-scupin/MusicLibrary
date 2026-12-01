from src.database.conexao import Conexao


class Album:
    def __init__(self):
        pass

    @staticmethod
    def incluir( titulo_album: float, ano: str, formato: str, nome_artista:str, id_usuario: str)-> int:
        conexao, cursor = Conexao().conectar()

        if not conexao:
            print("ERRO AO CONECTAR")
            return None

        try:
            cursor.execute("INSERT INTO tb_album (titulo_album, ano, formato, nome_artista, id_usuario) VALUES (%s, %s, %s, %s, %s)", [ titulo_album, ano, formato, nome_artista, id_usuario])


            id_album = cursor.lastrowid

            conexao.commit()
            conexao.close()

            return id_album
        
        except Exception as e:
            print (f"ERRO AO INSERIR: {e}")
            return None
        