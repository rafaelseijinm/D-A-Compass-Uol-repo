## Passo 1 - Preparação
Para o inicio do desafio, me certifiquei que estava tudo certo com a minha conta do Compass AWS, subindo uma instância de EC2 grátis como teste. Também fui até o site dados.gov.br para fazer o download de um arquivo csv que seria utilizado para as consultas do desafio.

## Passo 2 - Desafio AWS S3
Com o documento devidamente baixado, eu abri ele no Excel e dei um leve tratamento nos dados, para que ficassem mais legíveis.
Depois de dar uma lida na documentação de referência, criei um bucket s3 chamado `desafio-bucket-s3` e fiz upload do arquivo `convenios-itr.csv`. Com o upload feito, selecionei o arquivo, fui na aba **Ações** e cliquei em query select s3. Configurei a entrada e saída, utilizando `;` como delimitador e desconsiderando a primeira linha do CSV na consulta.
Depois de algumas tentativas, percebi que seria necessário tratar os dados novamente, dessa vez alterando o tipo de dados de cada coluna, com isso criei o arquivo **tratamento.py** e executei o código necessário.
Para satisfazer todos os requisitos propostos no desafio, consegui fazer utilizando três consultas, sendo a principal:
`SELECT s."Regiao Politica", s."Cidade e UF", s."Data Convenio", s."Data Denuncia", s."Numero de Processos", CASE WHEN s."Regiao Politica" = 'Nordeste' THEN 'Alta Prioridade' ELSE 'Normal' END AS Prioridade, UPPER(SUBSTRING(s."Cidade e UF", 1, 3)) AS Sigla FROM s3object s WHERE (s."Regiao Politica" = 'Nordeste' AND SUBSTRING(s."Data Convenio", 7, 4) >= '2020') OR (s."Regiao Politica" = 'Norte' AND s."Data Denuncia" IS NOT NULL)`
A consulta principal retorna os dados de todas as colunas, utiliza o `CASE WHEN` para criar uma nova coluna chamada Prioridade que atribui o valor **Alta Prioridade** para todas as cidades da região **Nordeste**. E também cria a coluna Sigla que contém os três primeiros caracteres da coluna Cidade e UF em caixa alta, atendendo assim três dos requisitos propostos:
- Dois operadores lógicos (AND, OR)
- Uma função condicional (CASE WHEN)
- Duas funções de string (UPPER, SUBSTRING)

Na segunda consulta, de agregação, foram atendidos dois requisitos:
- Duas funções de agregação (COUNT, SUM)
- Uma função de conversão (CAST)

`SELECT COUNT(*) AS TotalConvenios, SUM(CAST(s."Numero de Processos" AS INTEGER)) AS TotalProcessos FROM s3object s WHERE (s."Regiao Politica" = 'Sul' AND SUBSTRING(s."Data Convenio", 7, 4) >= '2015') OR (s."Regiao Politica" = 'Sudeste' AND s."Data Denuncia" IS NOT NULL)`
A consulta retorna a quantidade total de convenios e a soma do número de processos das regiões **Sul** que ocorreram depois de **2015** e da região **Sudeste** onde houve alguma denuncia registrada.
A terceira consulta seria para o requisito de *função de data*, mas eu não consegui utilizar nenhuma função de data devido as limitações do s3 Select, então consegui manipular um dado do tipo **DATE** utilizando apenas `SUBSTRING`.
`SELECT SUBSTRING(s."Data Convenio", 4, 2) AS MesConvenio, SUBSTRING(s."Data Convenio", 7, 4) AS AnoConvenio FROM s3object s WHERE s."Regiao Politica" = 'Centro-Oeste'`
Essa query retorna o mês e o ano de todos os convênios feitos na região **Centro-Oeste**.

As imagens da execução dos códigos podem ser encontradas na pasta [Evidências](Sprint_05/Evidências)

## Passo 3 - Conclusão
Durante o desafio com o AWS S3 Select, pude aplicar conhecimentos adquiridos em cursos da AWS e no jogo AWS Cloud Quest. Essa experiência me ensinou a realizar consultas SQL diretamente em arquivos no Amazon S3, economizando tempo e recursos.
No entanto, enfrentei dificuldades devido às limitações do S3 Select, como restrições em operações GROUP BY, HAVING e funções de data, o que exigiu soluções alternativas. Apesar disso, o aprendizado foi valioso e fortaleceu minha base para futuras implementações na nuvem. Estou animado para continuar explorando o ecossistema da AWS e aplicar esses conhecimentos em projetos futuros.

  
  
  
