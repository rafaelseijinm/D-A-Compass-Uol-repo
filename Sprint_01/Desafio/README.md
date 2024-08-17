
## Passo 1 - Preparação

Neste passo, entrei na máquina virtual Linux e fiz o download do arquivo `dados_de_vendas.csv`.

Em seguida, criei o diretório `ecommerce` utilizando o comando `mkdir ecommerce`.

![Diretório ecommerce criado](https://github.com/user-attachments/assets/4c60da20-3267-41b2-a0d2-7f38cfd33abc)

Com o diretório `ecommerce` criado, fui até a pasta `Downloads` e copiei o arquivo `dados_de_vendas.csv` para o diretório `ecommerce`.

![Arquivo copiado para ecommerce](https://github.com/user-attachments/assets/cf00c5b8-6c17-4736-ad67-5bcccabba877)

## Passo 2 - Desafio

Para começar o desafio, acessei a pasta `ecommerce` e criei o arquivo executável `processamento_de_vendas.sh` utilizando o comando `nano`. No editor, inseri os seguintes comandos para que todas as tarefas fossem realizadas no script:

![Comandos no script](https://github.com/user-attachments/assets/cf0b9ef4-8046-4ac0-b5d0-7c0845b3c10d)
![Exemplo de comando](https://github.com/user-attachments/assets/986ef32d-3e1d-4edc-8135-91e889b275c4)

Com o script criado, programei-o para ser executado todos os dias, de segunda a quinta-feira, às 15:37, utilizando o comando `crontab -e` da seguinte forma:

![Configuração do crontab](https://github.com/user-attachments/assets/4015e389-c315-4c71-b488-9c1a98cf2c25)

Com a ajuda do ChatGPT, gerei facilmente uma lista de vendas fictícia para ser editada manualmente no arquivo `dados_de_vendas.csv` todos os dias. Alterei o horário do sistema Linux para que o script fosse executado de segunda a quinta-feira, criando assim os seguintes relatórios e backups em `.zip`:

![Relatórios gerados](https://github.com/user-attachments/assets/bc5e3075-79fc-4063-bb8c-57b9049eb381)

Agora que os relatórios diários foram obtidos, criei um script chamado `consolidador_de_processamento_de_vendas.sh` para agrupar todo o conteúdo dos relatórios diários em um único arquivo chamado `relatório_final.txt`, utilizando o comando `cat`:

![Script de consolidação](https://github.com/user-attachments/assets/1ef041ab-7b08-422d-8403-e21ceaffe796)

Por fim, executei manualmente o script `consolidador_de_processos_de_vendas.sh` e verifiquei o conteúdo do `relatório_final.txt`:

![Verificação do relatório final](https://github.com/user-attachments/assets/73aa670a-e10d-4f12-b40e-306738696072)

Com isso, considero o Desafio da Sprint 01 concluído!

**Muito obrigado!**
