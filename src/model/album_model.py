from src.database.conexao import Conexao


class Album:
    def __init__(self):
        pass

  
    @staticmethod
    def incluir(titulo_album: float, ano: str, formato: str, nome_artista: str, id_usuario: str, capa: str) -> int:
        conexao, cursor = Conexao().conectar()

        if not conexao:
            print("ERRO AO CONECTAR")
            return None

        try:
            cursor.execute(
                """INSERT INTO tb_album
                (titulo_album, ano, formato, nome_artista, id_usuario, caminho_capa)
                VALUES (%s, %s, %s, %s, %s, %s)""",
                [titulo_album, ano, formato, nome_artista, id_usuario, capa]
            )

            id_album = cursor.lastrowid

            conexao.commit()
            conexao.close()

            return id_album

        except Exception as e:
            print(f"ERRO AO INSERIR: {e}")
            conexao.close()
            return None


    
    @staticmethod
    def listar(id_usuario):
        conexao, cursor = Conexao().conectar()

        if not conexao:
            print("ERRO AO CONECTAR")
            return None

        try:
            cursor.execute(
                """SELECT id_album, titulo_album, ano, formato, nome_artista, caminho_capa
                FROM tb_album
                WHERE id_usuario = %s""",
                [id_usuario]
            )

            resultado = cursor.fetchall()

            conexao.close()

            return resultado

        except Exception as e:
            print(f"ERRO AO LISTAR: {e}")
            conexao.close()
            return None


    @staticmethod
    def excluir(id_album, id_usuario):
        conexao, cursor = Conexao().conectar()

        if not conexao:
            print("ERRO AO CONECTAR")
            return None

        try:
            cursor.execute(
                """DELETE FROM tb_album
                WHERE id_album = %s AND id_usuario = %s""",
                [id_album, id_usuario]
            )

            conexao.commit()
            conexao.close()

            return True

        except Exception as e:
            print(f"ERRO AO EXCLUIR: {e}")
            conexao.close()
            return None
