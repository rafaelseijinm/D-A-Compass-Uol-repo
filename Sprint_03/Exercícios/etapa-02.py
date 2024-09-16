def ler_csv(file_path):
    dados = []
    with open(file_path, 'r', encoding='utf-8') as file:
        linhas = file.readlines()
        for linha in linhas[1:]:
            linha = linha.strip()
            if linha.startswith('"') and linha.endswith('"'):
                linha = linha[1:-1]
            partes = []
            atual = ''
            dentro_aspas = False
            
            for char in linha:
                if char == '"':
                    dentro_aspas = not dentro_aspas
                elif char == ',' and not dentro_aspas:
                    partes.append(atual.strip())
                    atual = ''
                else:
                    atual += char
            
            partes.append(atual.strip())
            dados.append(partes)
    return dados

def media_bilheteria(file_path):
    dados = ler_csv(file_path)
    indice_gross = 5
    total_receita = 0
    contador_filmes = 0
    
    for linha in dados:
        if len(linha) <= indice_gross:
            print(f"Linha incompleta ignorada: {linha}")
            continue
        
        try:
            receita = float(linha[indice_gross].replace(',', '').strip())
            total_receita += receita
            contador_filmes += 1
        except ValueError:
            print(f"Erro ao converter receita: {linha[indice_gross]}")
            continue
            
    if contador_filmes > 0:
        media = total_receita / contador_filmes
    else:
        media = 0
    
    return media
def escrever_resultado(arquivo, media_gross):
    with open(arquivo, 'a', encoding='utf-8') as file:
        file.write(f"A média da receita de bilheteira bruta dos principais filmes é: ${media_gross:,.2f}\n")
file_path = r'C:\Users\ksraf\OneDrive\Área de Trabalho\D&A - CompassUol\Sprint_03\Exercícios\actors.csv'
media_gross = media_bilheteria(file_path)
arquivo_saida = r'C:\Users\ksraf\OneDrive\Área de Trabalho\D&A - CompassUol\Sprint_03\Exercícios\etapa-02.txt'
escrever_resultado(arquivo_saida, media_gross)
print(f"A média da receita de bilheteira bruta dos principais filmes é: ${media_gross:,.2f}")
