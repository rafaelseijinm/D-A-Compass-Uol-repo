## Passo 1 - Preparação
Iniciei a preparação fazendo o download do arquivo `carguru.py` e também checando o funcionamento de 
todos os componentes necessários para o desafio *(Docker e extensões para o VS CODE)*

## Passo 2 - Praticando Python em Docker
O desafio consistiu em 3 etapas, nas quais pudemos praticar os nossos conhecimentos em python e docker adquiridos no pb até agora.
  ### Etapa 01
  Para a primeira etapa, eu criei um documento Dockerfile para a construção de uma imagem para a execução do arquivo `carguru.py`, depois utilizei o 
  comando `docker build .` para construir a imagem.
  
  Para verificar se a imagem foi criada utilizei o comando `docker images`, assim pude confirmar a criação da imagem e pegar o id referente.
  
  Depois executei o container a partir da imagem criada com o comando `docker run <id>`
  ![Evidência-01](https://github.com/user-attachments/assets/acadf274-92ae-4e78-9ce0-43de09c0041e)
  Os arquivos **Dockerfile** e **carguru.py** estão anexados à pasta [Etapa-01](Etapa%2001).

  ### Etapa 02
  A segunda etapa consistia em uma pergunta: É possível reutilizar containers?
  E a resposta é **SIM**, a justificativa e uma pequena prova pode ser encontrada na pasta [Etapa-02](Etapa%2002).

  ### Etapa 03
  A terceira e última etapa consistia em criar um container que pudesse receber inputs de um usuário, receber esse input em formato de string
  gerar um hash e exibir na tela o hash que foi gerado a partir da string recebida.
  Então primeiramente eu criei o arquivo python **gerador-hash.py**, nele eu importei a biblioteca hashlib com `import hashlib`, crio uma repetição `while True` para repetir até que
  a condição `if` seja atendida, que no caso configurei para o usuário digitar a palavra *"sair"* no input. Solicito o input de usuário, 
  transformo o dado recebido em hash SHA-1, e exibo o resultado utilizando o método `hexdigest()`.
  Depois criei uma imagem chamada **mascarar-dados** para executar o arquivo **gerador-hash.py**.
  Executei a imagem em modo interativo com o comando `docker run -it mascarar-dados` e forneci alguns inputs para teste.
  ![Evidência-03](https://github.com/user-attachments/assets/4afffac3-a480-4d7f-9228-8f66f37ba20e)
  Os arquivos **Dockerfile** e **gerador-hash.py** estão anexados à pasta [Etapa-03](Etapa%2003).

## Passo 3 - Conclusão
O desafio nos permitiu praticar a recém introduzida a nós tecnologia de containers Docker, juntamente com os conceitos de python que foram vistos na Sprint anterior.
A utilização de containers nos permite uma agilidade no uso de diversas ferramentes diferentes, sem a necessidade de instalação de cada um, e acredito que será uma
ferramente muito útil daqui pra frente.

  
  
  
