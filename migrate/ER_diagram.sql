CREATE DATABASE IF NOT EXISTS musiclibary;
USE musiclibary;

CREATE TABLE tb_artista (
    id_artista INT PRIMARY KEY AUTO_INCREMENT,
    nome_artista VARCHAR(100) NOT NULL
);

CREATE TABLE tb_usuario (
    id_usuario INT PRIMARY KEY AUTO_INCREMENT,
    nome VARCHAR(100) NOT NULL,
    senha VARCHAR(255) NOT NULL
);

CREATE TABLE tb_album (
    id_album INT PRIMARY KEY AUTO_INCREMENT,
    titulo_album VARCHAR(150) NOT NULL,
    ano INT,
    formato VARCHAR(50),
    caminho_capa VARCHAR(255),
    id_artista INT NOT NULL,
    id_usuario INT NOT NULL,
    FOREIGN KEY (id_artista) REFERENCES tb_artista(id_artista),
    FOREIGN KEY (id_usuario) REFERENCES tb_usuario(id_usuario)
);


