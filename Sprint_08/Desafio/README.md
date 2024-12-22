## Passo 1 - Preparação
Para a preparação para o Desafio, assisti ao curso opcional de Tutoriais Técnicos da AWS para relembrar a usabilidade do AWS Glue e seus componentes.

## Passo 2 - Entrega 3
A terceira entrega do desafio final consistiu na criação e processamento da camada Trusted, que foi feita com dados vindos originalmente da camada RAW dos dados CSV e JSON, previamente obtidos nas entregas anteriores.
Para isso, foram criados 2 JOBS no AWS Glue, o [JOB-CSV](job-csv.py) para pegar os dados `.csv` da camada RAW, tratá-los, transformá-los em `parquet` e inserí-los na camada Trusted. O mesmo foi feito utilizando a [JOB-JSON](job-json.py) para tratar dos dados em `json` vindos da API TMDB.
![JOBS](../Evidências/jobs-desafio8.png)

A camada Trusted foi dividida entre dois diretórios, **Local** e **TMDB** .
![Trusted](../Evidências/Camada-trusted-desafio8.png)

No diretório **Local** da camada Trusted, estão os parquets vindo dos arquivos CSV, devidamente particionados de acordo com a data de execução da JOB.
![parquet-csv](../Evidências/arquivos-parquet-csv.png)

Já no diretório **TMDB** estão os parquets vindos do arquivo JSON com os dados da API TMDB.
![parquet-json](../Evidências/arquivos-parquet-json.png)

Com as JOBS funcionando e os parquets gerados, criei uma crawler para fazer a leitura desses arquivos.
![crawler](../Evidências/crawlermovies-series.png)

Foi criado também um Database para ser utilizado com a crawler.
![database](../Evidências/movies-db.png)

Executando a Crawler, é criado as tabelas **local** e **tmdb** dentro do database **movies-database**, onde é possível acessar com ajuda do Amazon Athena para verificar os dados.
Tabela **local**:
![athena-local](../Evidências/amazon-athena-local.png)
Tabela **tmdb**:
![athena-tmdb](../Evidências/amazon-athena-tmdb.png)

## Passo 3 - Conclusão
Com isso, considero a terceira entrega do desafio final concluída! 
Utilizando os dados do arquivo **movies.csv** e também os dados obtidos com o uso da **API TMDB** pretendo descobrir quais são os filmes com as piores notas contidos nesses dados. Acredito que com os dados obtidos até agora, é possível responder essa questão no final.
Essa Sprint apesar de ter pouco conteúdo, foi bastante desafiadora para mim, pois passei por problemas de saúde que me impediram de acompanhar a sprint por completo, mas mesmo com as dificuldades impostas, me sinto aliviado e ainda mais motivado por ter conseguido.


  
  
  
