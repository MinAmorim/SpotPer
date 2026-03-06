

CREATE TABLE periodo_musical (
   id_periodo SMALLINT IDENTITY(1,1) PRIMARY KEY,
   descricao VARCHAR(50) NOT NULL,
   inicio_periodo DATE NOT NULL,
   fim_periodo DATE NULL
) ON spot_fg01;


CREATE TABLE tipo_composicao (
   id_tipo_composicao SMALLINT IDENTITY(1,1) PRIMARY KEY,
   descricao VARCHAR(50) NOT NULL
) ON spot_fg01;


CREATE TABLE gravadora (
   cod_gravadora INT IDENTITY(1,1) PRIMARY KEY,
   nome VARCHAR(50) NOT NULL,
   home_page VARCHAR(100) NULL,
   rua VARCHAR(100) NOT NULL,
   cidade VARCHAR(50) NOT NULL,
   pais VARCHAR(50) NOT NULL
) ON spot_fg01;


CREATE TABLE compositor (
   id_compositor INT IDENTITY(1,1) PRIMARY KEY,
   nome VARCHAR(100) NOT NULL,
   cidade_nasc VARCHAR(50) NOT NULL,
   pais_nasc VARCHAR(50) NOT NULL,
   data_nascimento DATE NOT NULL,
   data_morte DATE NULL,
   id_periodo SMALLINT NOT NULL REFERENCES periodo_musical(id_periodo)
) ON spot_fg01;


CREATE TABLE interprete (
   id_interprete INT IDENTITY(1,1) PRIMARY KEY,
   nome VARCHAR(100) NOT NULL,
   tipo VARCHAR(50) NOT NULL
) ON spot_fg01;


CREATE TABLE album (
   id_album INT IDENTITY(1,1) PRIMARY KEY,
   descricao VARCHAR(100) NOT NULL,
   cod_gravadora INT NOT NULL REFERENCES gravadora(cod_gravadora),
   preco_compra DECIMAL(10,2) NOT NULL,
   data_compra DATE NULL,
   data_gravacao DATE NOT NULL,
   tipo_compra VARCHAR(20) NOT NULL,
   meio_fisico VARCHAR(20) NOT NULL CHECK (meio_fisico IN ('CD', 'Vinil', 'Download')),
  CONSTRAINT CK_DataGravacao CHECK (data_gravacao > '2000-01-01')
) ON spot_fg01;
 


CREATE TABLE playlist (
   id_playlist INT IDENTITY(1,1) PRIMARY KEY,
   nome VARCHAR(50) NOT NULL,
   data_criacao DATE DEFAULT GETDATE(),
   tempo_total_execucao DECIMAL(10,2) DEFAULT 0
) ON spot_fg02;


CREATE TABLE faixa (
   id_album INT NOT NULL,
   num_faixa SMALLINT NOT NULL,
   descricao VARCHAR(100) NOT NULL,
   tempo_duracao DECIMAL(10,2) NOT NULL,
   tipo_gravacao CHAR(3) NULL CHECK (tipo_gravacao IN ('ADD', 'DDD')),
   id_tipo_composicao SMALLINT NOT NULL,
   CONSTRAINT PK_faixa PRIMARY KEY (id_album, num_faixa),
   CONSTRAINT FK_faixa_album FOREIGN KEY (id_album) REFERENCES album(id_album) ON DELETE CASCADE,
   CONSTRAINT FK_faixa_tipo FOREIGN KEY (id_tipo_composicao) REFERENCES tipo_composicao(id_tipo_composicao)
) ON spot_fg02;


CREATE TABLE faixa_playlist (
  id_playlist INT NOT NULL,
  id_album INT NOT NULL,
  num_faixa SMALLINT NOT NULL,
  quantidade_tocada INT DEFAULT 0 NOT NULL,     
  data_ultima_vez_tocada DATE NULL,             
  CONSTRAINT PK_faixa_playlist PRIMARY KEY (id_playlist, id_album, num_faixa),
  CONSTRAINT FK_fp_playlist FOREIGN KEY (id_playlist) REFERENCES playlist(id_playlist) ON DELETE CASCADE,
  CONSTRAINT FK_fp_faixa FOREIGN KEY (id_album, num_faixa) REFERENCES faixa(id_album, num_faixa) ON DELETE CASCADE
) ON spot_fg02;




CREATE TABLE faixa_compositor (
   id_album INT NOT NULL,
   num_faixa SMALLINT NOT NULL,
   id_compositor INT NOT NULL,
   CONSTRAINT PK_faixa_compositor PRIMARY KEY (id_album, num_faixa, id_compositor),
   CONSTRAINT FK_fc_faixa FOREIGN KEY (id_album, num_faixa) REFERENCES faixa(id_album, num_faixa) ON DELETE CASCADE,
   CONSTRAINT FK_fc_compositor FOREIGN KEY (id_compositor) REFERENCES compositor(id_compositor)
) ON spot_fg01;


CREATE TABLE faixa_interprete (
   id_album INT NOT NULL,
   num_faixa SMALLINT NOT NULL,
   id_interprete INT NOT NULL,
   CONSTRAINT PK_faixa_interprete PRIMARY KEY (id_album, num_faixa, id_interprete),
   CONSTRAINT FK_fi_faixa FOREIGN KEY (id_album, num_faixa) REFERENCES faixa(id_album, num_faixa) ON DELETE CASCADE,
   CONSTRAINT FK_fi_interprete FOREIGN KEY (id_interprete) REFERENCES interprete(id_interprete)
) ON spot_fg01;




CREATE TABLE telefone_gravadora (
   cod_gravadora INT NOT NULL,
   telefone VARCHAR(15) NOT NULL,
   CONSTRAINT PK_tel_gravadora PRIMARY KEY (cod_gravadora, telefone),
   CONSTRAINT FK_tel_gravadora FOREIGN KEY (cod_gravadora) REFERENCES gravadora(cod_gravadora)
) ON spot_fg01;
GO
