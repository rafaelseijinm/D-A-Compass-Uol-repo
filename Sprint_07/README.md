## Passo 1 - Preparação
Como preparação para o desafio, fui estudar primeiramente sobre o que é uma API, pois nunca tinha tido contato com APIs antes.
Depois de assistir algumas video aulas e entender o funcionamento de APIs, fui até o site do TMDB criar minha conta e pedir a chave de acesso para a API deles.

## Passo 2 - Entrega 2
A segunda entrega do desafio final consistiu na ingestão de API, no caso utilizei a api da TheMovieDataBase que se chama `tmdbv3api` para conseguir mais dados para a análise que será feita no final. No caso, separei os 100 filmes com as piores médias de votação do gênero Drama.
Para isso, primeiramente fiz em python o [código](consumo-api.py) para ir construindo a estrutura do requisito para o consumo da API, em seguida criei a função na AWS Lambda para executar o código, depois instalei devidamente as bibliotecas que seriam utilizadas em uma pasta chamada python e a compactei para criar a layer e implementá-la na função.

![Função-Lambda](../Evidências/funcao-tmdb-api.png)

Além da layer criada por mim, resolvi utilizar também algumas layers originais da AWS como por exemplo a Pandas.
![Layers](../Evidências/layers-desafio.png)

O código que agora foi inserido na função da lambda, além de pegar os resultados da consulta, também cria um arquivo JSON e o armazena no meu bucket s3 chamado **data-lake-do-rafael** nas camadas de diretórios da forma em que foi requisitado na entrega.

![resultado](../Evidências/resultado-desafio.png)

O arquivo JSON com o resultado da ingestão da API está disponível em [piores_filmes.json](/Desafio/piores_filmes.json)

## Passo 3 - Conclusão
A segunda entrega do desafio final me deu um pouco mais de trabalho devido a minha falta de conhecimento sobre APIs, demorei um pouco pra assimilar seu funcionamento, tive até a oportunidade de participar de um mini-curso presencial sobre a criação de APIs cedido por um evento em uma faculdade aqui da minha cidade, o que me ajudou a assimilar mais sobre o que é uma API. Agora vejo que APIs são essenciais para a captação de dados para análise no nosso dia-a-dia de trabalho na área de dados, com certeza irei me aprofundar mais no uso de APIs daqui pra frente.

  
  
  
