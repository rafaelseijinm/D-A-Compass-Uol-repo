
## Passo 1 - Preparação

Neste passo, baixei o arquivo `concessionaria.zip` enquanto assistia ao vídeo explicativo do Desafio. O vídeo foi muito bem explicativo e me ajudou bastante a completar as tarefas propostas. Tive um pouco de dificuldade em encontrar um SGBD que funcionasse para mim, mas acabei ficando com o SQLiteStudio.

Abri o arquivo no SGBD e temos a tabela `tb_locacao`:

![Tabela Locação](C:\Users\ksraf\OneDrive\Área de Trabalho\D&A - CompassUol\Sprint_02\Evidências\tb_locacao.png)

## Passo 2 - Normalização

Para o processo de normalização, deve-se seguir as 3 formas normais para alcançar o objetivo de organizar o banco de dados, minimizando a redundância e melhorando a integridade dos dados.

- **1NF**: Exige que cada coluna tenha valores atômicos, ou seja, únicos. A utilização de chaves primárias aborda essa restrição. Na criação das demais tabelas, utilizei chaves primárias para todos os 'ID's, possibilitando assim uma conexão entre elas.

- **2NF**: Todos os atributos que não são chave devem depender de uma chave inteira, portanto, é necessário eliminar dependências parciais. Para consertar isso, criei mais tabelas, como por exemplo a tabela `Carros`, `Clientes`, `Vendedores`, etc.

- **3NF**: É necessário eliminar as dependências transitivas, ou seja, um atributo não-chave só pode depender de um atributo chave. Por exemplo, na `tb_locacao`, o atributo `estadoVendedor` depende de `nomeVendedor` por não existir um `idVendedor`. Pensando nisso, eliminei quaisquer ocorrências de dependências transitivas com a criação de várias tabelas, todas contendo um ID.

Abaixo segue em anexo uma imagem de como ficou o layout das tabelas, o código que foi usado para criá-las, e o desenho no formato relacional do banco de dados Concessionária normalizado:

![Tabelas Normalizadas](C:\Users\ksraf\OneDrive\Área de Trabalho\D&A - CompassUol\Sprint_02\Evidências\tabelas normalizadas.png)

![Relacional Normalizado](C:\Users\ksraf\OneDrive\Área de Trabalho\D&A - CompassUol\Sprint_02\Evidências\Relacional-normalizado.png)

## Passo 3 - Modelo Dimensional baseado no Modelo Relacional

Na modelagem dimensional, criei a `fato_locacoes`, que é ligada a todas as outras tabelas dimensionadas através de chaves estrangeiras, e também possui os fatos numéricos de quantidade (`qtdDiaria`) e valor (`vlrDiaria`) da diária da locação.

![Fato Locacoes](C:\Users\ksraf\OneDrive\Área de Trabalho\D&A - CompassUol\Sprint_02\Evidências\fatos_locacoes.png)

Para as tabelas dimensionais, foram criadas quatro views: `dim_clientes`, `dim_carros`, `dim_vendedores`, e `dim_calendario`. As dimensões servem para mostrar todos os detalhes de cada uma das tabelas abordadas.

![Modelo Dimensional](C:\Users\ksraf\OneDrive\Área de Trabalho\D&A - CompassUol\Sprint_02\Evidências\Modelo-dimensional.png)

Como é possível observar no diagrama, foi utilizado o modelo Star Schema para ilustrar as dimensões das tabelas.

Concluindo assim, o Desafio da Sprint 02!

Muito obrigado!




