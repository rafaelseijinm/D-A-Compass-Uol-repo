-- Tabela Locacoes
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

CREATE TABLE Clientes (
idCliente INTEGER PRIMARY KEY AUTOINCREMENT,
idEndereco INTEGER,
nomeCliente VARCHAR(20),
FOREIGN KEY (idEndereco) REFERENCES Enderecos(idEndereco)
);

CREATE TABLE Marcas (
idMarca INTEGER PRIMARY KEY AUTOINCREMENT,
nomeMarca VARCHAR(50)
);

CREATE TABLE Calendario (
idCalendario INTEGER PRIMARY KEY AUTOINCREMENT,
dataLocacao DATE,
horaLocacao TIME,
dataEntrega DATE,
horaEntrega TIME
);

CREATE TABLE Vendedores (
idVendedor INTEGER PRIMARY KEY AUTOINCREMENT,
idEndereco INTEGER,
nomeVendedor VARCHAR(50),
sexoVendedor VARCHAR(50),
FOREIGN KEY (idEndereco) REFERENCES Enderecos(idEndereco)
);

CREATE TABLE Enderecos (
idEndereco INTEGER PRIMARY KEY AUTOINCREMENT,
cidade VARCHAR(50),
estado VARCHAR(50),
pais VARCHAR(50)
);

CREATE TABLE Combustiveis (
idCombustivel INTEGER PRIMARY KEY AUTOINCREMENT,
tipoCombustivel VARCHAR(50)
);





