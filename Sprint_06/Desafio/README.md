## Passo 1 - Preparação
Para começar o desafio 06, li todo o escopo da explicação de como serão feitas as entregas daqui pra frente, e, depois de entender o novo formato, fiz o download dos documentos **Filmes e Series.zip**, depois disso, extrai os arquivos para a pasta que iria utilizar para a construção da primeira entrega do desafio.

## Passo 2 - Definição de questões para o desafio final
Depois de analisar o conteúdo dos arquivos **movies.csv** e **series.csv**, pensei em algumas possibilidades de usabilidade para a confecção do desafio final, acredito que com a introdução da API a ser usada, algumas das idéias possam ser alteradas, mas de início eu pensei no seguinte:
- Análise dos filmes do gênero Drama com as piores notas do IMDB.
- Análise das séries do gênero Drama ou Romance que ficaram por mais de 10 anos no ar.
Novamente, é possível que haja mudanças nas questões, conforme as entregas avancem, mas acredito que não irá fugir muito da proposta inicial.

## Passo 3 - Entrega 1
Para realizar a ingestão batch foi utilizado um container Docker para o upload dos dados dos arquivos **movies.csv** e **series.csv** para o bucket S3 com o uso da lib boto 3 de Python. 
O arquivo **Dockerfile** e o código Python que foi utilizado para a tarefa estão disponíveis aqui no diretório **Desafio**.
Abaixo uma evidência da criação e execução da imagem, e logo depois a execução do Python para o upload dos dados na nuvem:
![evidencia-desafio-06](https://github.com/user-attachments/assets/03062afa-e7c4-489b-8b38-c43f86c4acb2)

A seguir, podemos ver os arquivos sendo disponibilizados no bucket do Amazon S3:
![evidencia-bucket-desafio](https://github.com/user-attachments/assets/584747b9-6f4e-415f-8333-e899e9ebc087)

Aqui, temos ambos os arquivos em seus diretórios personalizados de acordo com a data de processamento:
![evidencia-upload-diretorios-bucket-movies](https://github.com/user-attachments/assets/6e38b3c2-b114-486d-8ce7-6578c244e533)
![evidencia-upload-diretorios-bucket-series](https://github.com/user-attachments/assets/9b5fcef8-581b-48b1-9690-12cf16fb75e2)

## Passo 4 - Conclusão
A primeira parte do desafio apesar de simples, me deu um pouco de trabalho na hora de passar as credenciais da AWS para que fosse possível eu fazer o upload dos arquivos na nuvem, mas com ajuda do monitor Gilson eu consegui solucionar o problema. 
É importante lembrar que eu estou ciente de outras maneiras mais seguras de passar as credenciais na hora da aplicação da tarefa, mas pra evitar mais complicações na execução da entrega eu resolvi deixar dessa forma mesmo.

  
  
  
