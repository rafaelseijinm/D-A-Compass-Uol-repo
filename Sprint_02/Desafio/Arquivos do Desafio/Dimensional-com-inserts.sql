--
-- Arquivo gerado com SQLiteStudio v3.4.4 em sáb ago 31 13:07:17 2024
--
-- Codificação de texto usada: System
--
PRAGMA foreign_keys = off;
BEGIN TRANSACTION;

-- Tabela: Calendario
CREATE TABLE Calendario (
idCalendario INTEGER PRIMARY KEY AUTOINCREMENT,
dataLocacao DATE,
horaLocacao TIME,
dataEntrega DATE,
horaEntrega TIME
);

-- Tabela: Carros
CREATE TABLE Carros (
idCarro INTEGER PRIMARY KEY AUTOINCREMENT,
idMarca INTEGER,
idCombustivel INTEGER,
modeloCarro VARCHAR(50),
kmCarro INTEGER,
classiCarro VARCHAR(20),
anoCarro INTEGER,
FOREIGN KEY (idMarca) REFERENCES Marcas(idMarca),
FOREIGN KEY (idCombustivel) REFERENCES Combustiveis(idCombustivel)
);

-- Tabela: Clientes
CREATE TABLE Clientes (
idCliente INTEGER PRIMARY KEY AUTOINCREMENT,
idEndereco INTEGER,
nomeCliente VARCHAR(20),
FOREIGN KEY (idEndereco) REFERENCES Enderecos(idEndereco)
);

-- Tabela: Combustiveis
CREATE TABLE Combustiveis (
idCombustivel INTEGER PRIMARY KEY AUTOINCREMENT,
tipoCombustivel VARCHAR(50)
);

-- Tabela: Enderecos
CREATE TABLE Enderecos (
idEndereco INTEGER PRIMARY KEY AUTOINCREMENT,
cidade VARCHAR(50),
estado VARCHAR(50),
pais VARCHAR(50)
);

-- Tabela: Locacoes
CREATE TABLE Locacoes (
 idLocacao INTEGER PRIMARY KEY AUTOINCREMENT,
 idCliente INTEGER,
 idCarro INTEREGER,
 idCalendario INTEGER,
 idVendedor INTEGER,
 qtdDiaria INTEGER,
 vlrDiaria FLOAT,
 FOREIGN KEY (idCliente) REFERENCES Clientes(idCliente),
 FOREIGN KEY (idCarro) REFERENCES Carros(idCarro),
 FOREIGN KEY (idCalendario) REFERENCES Calendario(idCalendario),
 FOREIGN KEY (idVendedor) REFERENCES Vendedores(idVendedor)
);

-- Tabela: Marcas
CREATE TABLE Marcas (
idMarca INTEGER PRIMARY KEY AUTOINCREMENT,
nomeMarca VARCHAR(50)
);

-- Tabela: Vendedores
CREATE TABLE Vendedores (
idVendedor INTEGER PRIMARY KEY AUTOINCREMENT,
idEndereco INTEGER,
nomeVendedor VARCHAR(50),
sexoVendedor VARCHAR(50),
FOREIGN KEY (idEndereco) REFERENCES Enderecos(idEndereco)
);

-- Visualizar: dim_calendario
CREATE VIEW dim_calendario AS
SELECT idCalendario,
        dataLocacao,
        horaLocacao,
        dataEntrega,
        horaEntrega
FROM Calendario;

-- Visualizar: dim_carros
CREATE VIEW dim_carros AS SELECT idCarro,
        idMarca,
        mar.nomeMarca as marcaCarro,
        idCombustivel,
        com.tipoCombustivel,
        modeloCarro,
        kmCarro,
        classiCarro,
        anoCarro
FROM Carros car
JOIN Combustiveis com on com.idCombustivel = car.idCombustivel
JOIN Marcas mar on mar.idMarca = car.idMarca;

-- Visualizar: dim_cliente
CREATE VIEW dim_cliente AS SELECT idCliente,
        nomeCliente,
        idEndereco
FROM Clientes cli
JOIN Enderecos end on end.idEndereco = cli.idEndereco;

-- Visualizar: dim_vendedores
CREATE VIEW dim_vendedores AS
SELECT idVendedor,
        nomeVendedor,
        sexoVendedor,
        idEndereco,
        end.estado as estadoVendedor
FROM Vendedores ven
JOIN Enderecos end on end.idEndereco = ven.idEndereco;

-- Visualizar: fato_locacoes
CREATE VIEW fato_locacoes AS
SELECT idLocacao as id_locacao,
     idCliente as id_cliente,
     idCarro as id_carro,
     idCalendario as id_calendario,
     idVendedor id_vendedor,
     qtdDiaria quantidade_diaria,
     vlrDiaria valor_diaria
 FROM Locacoes;

COMMIT TRANSACTION;
PRAGMA foreign_keys = on;
