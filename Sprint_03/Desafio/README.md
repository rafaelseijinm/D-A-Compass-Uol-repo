## Passo 1 - Preparação

Comecei o desafio baixando o arquivo googleplaystore.csv e instalando as bibliotecas Pandas e Matplotlib utilizando o comando: `pip install pandas matplotlib`
Utilizei a ferramenta Colab do Google para fazer o código, então fiz o Upload do arquivo googleplaystore.csv na plataforma e dei inicio ao desafio.
## Passo 2 - Desenvolvimento de gráficos e análise de dados.
 Chamei o caminho do arquivo e atribui à variável *´df´* (dataframe), logo depois já executei uma função para eliminar as possíveis duplicatas.

 ### Gráfico de barras (Top 5 Apps mais instalados)
 Primeiro eu retirei os caracteres não numéricos e transformei os dados de **['Installs']** em Inteiros, para facilitar a manipulação dos mesmos.
 Elimino os apps com valores nulos, e também os emojis e caracteres especiais dos nomes dos Apps.
 agrego o top 5 em uma variável e em seguida crio o gráfico de barra exibindo os dados. 
 ![top5-install](https://github.com/user-attachments/assets/183d9dd0-8aa3-41d9-8270-1d3236170851)
 
 Como é possível ver no resultado, o top 5 é composto por apps que possuem mais de 1.000.000.000 de instalações, sendo assim um número impreciso para o top 5.
 

 ### Gráfico de pizza (Distribuição por Categoria)
 Comecei juntando a quantidade por categoria em uma variável chamada *'pizza_cat'* e depois montei o gráfico. 
 Por utilizar apenas as categorias, não foi necessário nenhum tratamento nos dados para exibição.
 ![pizza-categoria](https://github.com/user-attachments/assets/ef0da840-8376-4c8b-913f-09d6c6207c97)
 
 Como é possível observar na imagem, o número de entrada é muito alto e é dificil de enxergar os dados no gráfico de pizza, pensando nisso, fiz também um gráfico de barras com os dados das categorias, onde é possível fazer uma análise mais detalhada dos resultados.
 
 ![barra-categoria](https://github.com/user-attachments/assets/8e0f5525-52bc-4b8b-adb3-6188298e6e04)
 
 Isso nos mostra a importância de se escolher o tipo certo de gráfico para exibir os seus dados, para ter uma análise mais facilitada.

 ### Cálculo em formato de valor (App mais caro) + Cálculo de quantidade (Total de Apps +17)
 Para descobrir o App mais caro, comecei por retirar os carácteres não numéricos dos dados contidos em **['Price']** e depois convertendo-o para float.
 Depois de tratados, peguei o valor mais alto com a função `.max()` e o agreguei à variável, juntamente com o nome do respectivo App.
 Para finalizar foi feita a exibição do nome e valor do App mais caro.

 Para o calculo de quantidade foi utilizado a função `.shape[0]` para contar o número de Apps no qual o **['Content Rating']** constava *'Mature 17+'* e agreguei essa contagem à variável *'mais_17'*, depois foi só exibir o calculo total.
 ![mais-caro_mais-17](https://github.com/user-attachments/assets/769fbb83-76b8-42c1-828a-20172e1f27b8)

 ### Cálculo em formato de lista (Top 10 Apps com mais Reviews)
 Comecei por transformar os dados de **['Reviews']** em numéricos e depois transformei-os em inteiros. Nessa parte confesso que não entendi muito bem se é mesmo necessário usar a função `drop_duplicates()` mais uma vez para remover as duplicatas dos Apps, mas o fiz, e depois agreguei os 10 Apps com mais números de reviews na variável *'review10'*, e ai foi só exibir a coluna **['App']** e a coluna **['Reviews']**.
![top10-reviews](https://github.com/user-attachments/assets/2b7293cc-635d-4c01-9cd3-7b60d9dd2d41)

 ### Cálculo em fomarto de lista (Top 10 GAMES mais instalados)
 Muito similar ao anterior, primeiramente eu separei apenas os Apps nas quais a sua Categoria fosse *'GAME'*, fiz a remoção de duplicatas e agreguei o top 10 com base no número de instalações à variável *'games10'* e exibi as colunas **['App']** e **['Installs']**.
![listaTop10gamesInstalados](https://github.com/user-attachments/assets/6ee3715e-ccef-44bd-bf75-2afdd44d479f)

 ### Cálculo em formato de valor (App da categoria Shopping com mais Reviews)
 Assim como o anterior, eu só queria trabalhar com os dados dos Apps da categoria Shopping, então eu primeiramente manipulei os dados para que fossem todos numéricos, e depois separei os Apps da categoria *'Shopping'* em uma variável chamada *'shopping_apps'*, depois para descobrir qual tem mais reviews, usei a função `idxmax()` que retorna o índice do maior valor apresentado em **['Reviews']**, agreguei o resultado à variável *'app_mais_reviews'* e exibi o resultado apontando o Nome do App e a quantidade de Reviews recebidas.
![categoriaShopping](https://github.com/user-attachments/assets/b00a410b-cebc-4ba5-b083-0382dc217540)

 ### Gráficos em linha e em barra horizontal(Top 10 Games mais instalados)
 Utilizando o cálculo dos top 10 Apps da categoria *'GAME'* mais instalados, resolvi plotar os resultados em um gráfico de linha e um gráfico em barra horizontal, para uma melhor análise dos dados.
 Utilizando a biblioteca `Matplotlib` é possível utilizar de vários tipos de gráficos e diagramas para uma análise mais assertiva dos seus dados.
 Para a sintaxe dos códigos da biblioteca `Matplotlib` eu utilizei a documentação do site https://matplotlib.org/.
 Gráfico em linha
 ![top10games_graficoLinha](https://github.com/user-attachments/assets/cd77710c-32b6-436b-a669-6f7e80e54e32)
 
 Gráfico em barra horizontal
 ![barra-horizontal-top10games](https://github.com/user-attachments/assets/8e04788e-adeb-4b9c-b671-56a0de5c2682)


 ### Diagrama de Hastes (Jogos da franquia Angry Birds) - Extra
 Depois de testar vários modelos de gráficos, achei esse bonito e simples, então resolvi implementá-lo como um extra.
 Também, vi que existiam vários jogos da franquia Angry Birds na lista, e por gostar bastante de games, resolvi basear meu trabalho neles, dessa vez trazendo um calculo um pouco diferente, onde ordena todos os jogos da franquia Angry Birds por sua avaliação **('Rating')**.
 Comecei separando pelos que contenham 'Angry Birds' no nome, depois removi as duplicatas, ordenei pelo valor de **('Rating')**, exibi os resultados em lista e montei o diagrama.
 O diagrama de Hastes utiliza a biblioteca numpy em conjunto da Matplotlib para a exibição dos resultados.

 ![AngryBirds-diagrama_hastes](https://github.com/user-attachments/assets/b481e8df-13da-4253-a696-6333e434725d)
 
 ## Passo 3 - Conclusão
 O uso de gráficos em Python é uma prática essencial para a análise de dados, pois permite a visualização clara e intuitiva de padrões, tendências e relações nos dados. Bibliotecas como Matplotlib oferecem ferramentas poderosas para a criação de uma ampla variedade de gráficos, desde os mais simples, como gráficos de linha e barras, até visualizações mais complexas, como heatmaps e gráficos interativos. No geral, gráficos em Python são essenciais para qualquer profissional que trabalhe com dados, pois agregam valor à análise, trazendo clareza e profundidade às informações analisadas.



