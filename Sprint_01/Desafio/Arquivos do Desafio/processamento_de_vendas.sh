#!/bin/bash
#1. Ir para o diretorio ecommerce e criar diretorio vendas
cd ~/ecommerce
mkdir -p vendas

#2. Copiar arquivo dados_de_vendas
cp dados_de_vendas.csv vendas/

#3. Criar o subdiretorio backup
mkdir -p vendas/backup

#4. Pegar data atual
DATA_ATUAL=$(date +"%Y%m%d")

#5. Fazer uma copia do arquivo incluindo a data atual
cp vendas/dados_de_vendas.csv vendas/backup/dados-${DATA_ATUAL}.csv

#6. Renomear o arquivo para backup-dados-YYYYMMDD
mv vendas/backup/dados-${DATA_ATUAL}.csv vendas/backup/backup-dados-${DATA_ATUAL}.csv

#7. Pegar a data e hora do sistema
DATA_SISTEMA=$(date +"%Y/%m/%d %H:%M")

#8. Pegar a data do primeiro e ultimo registro de venda
DATA_INICIO=$(head -n 2 vendas/dados_de_vendas.csv | awk -F ',' '{print $5}')

DATA_FIM=$(tail -n 1 vendas/dados_de_vendas.csv | awk -F ',' '{print $5}')

#9. Pegar a quantidade de vendas
QTD_ITENS=$(cut -d ',' -f 1 vendas/dados_de_vendas.csv | tail -n +2 | sort | uniq | wc -l)

#10. Criando o relatorio e adicionanando as informacoes
echo Data do Sistema: $DATA_SISTEMA > vendas/backup/relatorio-${DATA_ATUAL}.txt
echo Data do Primeiro Registro de Venda: $DATA_INICIO >> vendas/backup/relatorio-${DATA_ATUAL}.txt
echo Data do Ultimo Registro de Venda: $DATA_FIM >> vendas/backup/relatorio-${DATA_ATUAL}.txt
echo Quantidade Total de Itens Diferentes Vendidos: $QTD_ITENS >> vendas/backup/relatorio-${DATA_ATUAL}.txt

#11. Exibindo as primeiras 10 linhas do arquivo backup-dados
echo -e Primeiras 10 linhas do arquivo backup-dados-${DATA_ATUAL}.csv >> vendas/backup/relatorio-${DATA_ATUAL}.txt
head -n 10 vendas/backup/backup-dados-${DATA_ATUAL}.csv >> vendas/backup/relatorio-${DATA_ATUAL}.txt

#12. Comprimir o arquivo backup-dados
zip vendas/backup/backup-dados-${DATA_ATUAL}.zip vendas/backup/backup-dados-${DATA_ATUAL}.csv

#13. Apagar o arquivo backup-dados
rm vendas/backup/backup-dados-${DATA_ATUAL}.csv
rm vendas/dados_de_vendas.csv
