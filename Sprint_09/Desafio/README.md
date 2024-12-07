## Passo 1 - Preparação
Para me preparar para o desafio, revisitei o conteúdo da entrega anterior, para relembrar o que seria feito e usado, no fim, acabei refazendo os passos das entregas passadas para apanhar mais dados para serem usados na sprint final.

## Passo 2 - Entrega 4
A quarta entrega do desafio final consistiu na criação e processamento da camada **Refined**, onde foi feito um refinamento dos dados contidos na camada **Trusted**.
Para a criação da camada refined, foi criado e executado uma JOB no AWS Glue que eu chamei de **Refined JOB**, o [Refined JOB](job-refined.py) foi utilizado para tratar e transferir os dados a serem utilizados da camada **Trusted** para a camada **Refined**.
![refined-job](../Evidências/refined-job.png)

Com a job criada, chegou a hora de desenhar a modelagem das tabelas **dim_movies** e **fact_movie_metrics** com a ferramenta db.diagram
![modelagem](../Evidências/modelagem.png)

A camada **Refined** foi dividida entre duas partições, representadas pelas tabelas **dim_movies** e **fact_movie_metrics**
![Refined](../Evidências/camada-refined.png)

Após a execução da JOB e criação da camada **Refined**, foi criado um crawler para fazer a captura desses arquivos que foram gerados, e separá-los em tabelas, assim como nas partições e modelagem.
![crawler](../Evidências/crawler-refined.png)

Foi criado também um novo database para hospedar as novas tabelas recém criadas, e assim, podendo executar as queries via Amazon Athena para consultar os dados das tabelas.
![database](../Evidências/database-refined-query.png)


## Passo 3 - Conclusão
A entrega 4 utilizou as mesmas ferramentas utilizadas no passo anterior, o que possibilitou um exercício maior de cada uma das funções das ferramentas da AWS que foram utilizadas, fazendo com que a nossa experiência com a plataforma seja melhor aproveitada, firmando nosso conhecimento.
Com os dados adquiridos e tratados até agora, será possível responder a questão que foi escolhida para a sprint final, espero que o desafio seja concluído com sucesso.


  
  
  
