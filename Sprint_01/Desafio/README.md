## Passo 1 - Preparação
Aqui neste passo, entrei na máquina virtual Linux e fiz o download do arquivo dados_de_vendas.csv

Depois, criei o diretório ecommerce utilizando o comando 'mkdir ecommerce'

![ev-01](https://github.com/user-attachments/assets/4c60da20-3267-41b2-a0d2-7f38cfd33abc)


Com o diretorio ecommerce criado, fui até a pasta Downloads e copiei o arquivo dados_de_vendas.csv para o diretorio ecommerce.

![ev-02](https://github.com/user-attachments/assets/cf00c5b8-6c17-4736-ad67-5bcccabba877)

## Passo 2 - Desafio
Para começar o desafio, fui até a pasta ecommerce e criei o arquivo executável processamento_de_vendas.sh utilizando o comando nano, no editor, executei os seguintes comandos para que fossem realizadas todas as tarefas no script:

![ev-03](https://github.com/user-attachments/assets/cf0b9ef4-8046-4ac0-b5d0-7c0845b3c10d)
![ev-04](https://github.com/user-attachments/assets/986ef32d-3e1d-4edc-8135-91e889b275c4)

Com o script criado, chegou a hora de programá-lo para ser executado todos os dias de Segunda a Quinta as 15:37, que o fiz utilizando o comando 'crontab -e' da seguinte forma:

![ev-crontab](https://github.com/user-attachments/assets/4015e389-c315-4c71-b488-9c1a98cf2c25)

Em seguida, com ajuda do ChatGPT para gerar facilmente uma lista de vendas fictícia para ser editada manualmente no arquivo dados_de_vendas.csv todos os dias, alterei o horário do sistema Linux para que o script fosse executado de Segunda a Quinta. criando assim os seguintes relatorios e backups em .zip:

![ev-relatorios](https://github.com/user-attachments/assets/bc5e3075-79fc-4063-bb8c-57b9049eb381)

Agora que foram obtidos os relatórios diários, criei um script chamado consolidador_de_processamento_de_vendas.sh para agrupar todo o conteúdo dos relatórios diários e colocar em um só arquivo chamado de relatório_final.txt utilizando o comando 'cat':

![ev-05](https://github.com/user-attachments/assets/1ef041ab-7b08-422d-8403-e21ceaffe796)

Hora de executar manualmente o script consolidador_de_processos_de_vendas.sh e verificar o conteúdo do relatorio_final.txt:

![ev-06](https://github.com/user-attachments/assets/73aa670a-e10d-4f12-b40e-306738696072)

Com isso, considero o Desafio da Sprint 01 concluido! 

Muito Obrigado!
