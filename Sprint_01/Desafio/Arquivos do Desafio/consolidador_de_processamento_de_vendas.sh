#!/bin/bash
#1. Ir para o diretorio backup, onde esta localizado os relatorios
cd ~/ecommerce/vendas/backup/

#2. Combinar o conteudo de todos os relatorios e coloca-los em um novo arquivo chamado relatorio_final.txt
cat relatorio-20240812.txt relatorio-20240813.txt relatorio-20240814.txt relatorio-20240815.txt > relatorio_final.txt
 
