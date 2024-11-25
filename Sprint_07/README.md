# Passo 1 - Formação Spark com Pyspark : o Curso Completo
O Apache Spark é uma ferramenta de processamento de dados muito utilizada na análise de dados, e com o curso nós pudemos aprender como utilizar a ferramenta e a implementá-la na nossas tarefas de análise e temperamento de dados.
A manipulação de Dataframes e RDDs com a ferramenta é bem responsíva e ágil e também me interessei bastante na parte do Machine Learning com o Spark, será uma parte que eu pretendo me aprimorar depois do pb.
O Spark SQL também é uma nova forma de utilizarmos o SQL, que em conjunto com as outras possíbilidades da ferramenta, aumentam a fluidez do processo.

# Passo 2 - Exercícios
Nessa sprint tivemos dois exercícios disponíveis para possibilitar a prática das ferramentas apresentadas. O primeiro exercício foi para criarmos um contador de palavras com Apache Spark.
Para o primeiro exercício, preparei o docker com as ferramentas do spark ![docker-pull](/Exercícios/Apache%20Spark%20-%20Contator%20de%20Palavras/docker%20pull%20-ex1.png)
e executei a imagem ![run](/Exercícios/Apache%20Spark%20-%20Contator%20de%20Palavras/docker-run-it.png)
porém eu preferi continuar usando o terminal local para a execução do spark para fazer o tratamento dos dados do MD escolhido (meu README de apresentação)
![tratamento](/Exercícios/Apache%20Spark%20-%20Contator%20de%20Palavras/tratamento%20dos%20dados.png)

Com o tratamento do requisito pronto, foi só executar a consulta final que trouxe o resultado da contagem de palavras, e finalmente ajustando a ordem de exibição.

![resultado](/Exercícios/Apache%20Spark%20-%20Contator%20de%20Palavras/resultado%20word%20counter.png)

Para o **exercício 2** fiz o download do arquivo **nomes.csv** e o inseri no bucket s3 para que fosse possível utilizar a ferramenta AWS Glue para o temperamento de dados contidos no csv. 
Depois criei o job em python [AWSGLUE-job.py](/Exercícios/Lab%20AWS%20-%20AWS%20Glue/AWSGLUE-job.py) e realizei cada etapa do que foi pedido no pdf.
![job](/Exercícios/Lab%20AWS%20-%20AWS%20Glue/job-lab-glue.png)

Para a execução, é criado uma tabela no Database da AWS Glue

![tabela](/Exercícios/Lab%20AWS%20-%20AWS%20Glue/tabela.png)

Os resultados são salvos dentro do s3 também, no diretório especificado no script

![resultado](/Exercícios/Lab%20AWS%20-%20AWS%20Glue/resultado%20lab-glue.png)

# Passo 3 - Desafio
O desafio da sprint 7 foi a segunda entrega do desafio final, na qual consistiu na ingestão de APIs para acrescentar aos dados que serão analisádos posteriormente no desafio, para isso foi utilizado a ferramenta AWS Lambda para executar um código que faz esse uso da API do site TheMovieDataBase.

