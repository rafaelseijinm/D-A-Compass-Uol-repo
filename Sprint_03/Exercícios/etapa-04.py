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

def contar_aparicoes_filmes(file_path):
    dados = ler_csv(file_path)
    
    indice_filme = 4

    contagem_filmes = {}
    
    for linha in dados:
        if len(linha) <= indice_filme:
            print(f"Linha incompleta ignorada: {linha}")
            continue
        
        filme = linha[indice_filme]
        
        if filme in contagem_filmes:
            contagem_filmes[filme] += 1
        else:
            contagem_filmes[filme] = 1
    
    return contagem_filmes

def escrever_resultado(arquivo, contagem_filmes):
    filmes_ordenados = sorted(contagem_filmes.items(), key=lambda x: (-x[1], x[0]))
    with open(arquivo, 'a', encoding='utf-8') as file:
        for filme, contagem in filmes_ordenados:
            file.write(f"O filme '{filme}' aparece {contagem} vez(es) no dataset.\n")
            
file_path = r'C:\Users\ksraf\OneDrive\Área de Trabalho\D&A - CompassUol\Sprint_03\Exercícios\actors.csv'
contagem_filmes = contar_aparicoes_filmes(file_path)
arquivo_saida = r'C:\Users\ksraf\OneDrive\Área de Trabalho\D&A - CompassUol\Sprint_03\Exercícios\etapa-04.txt'
escrever_resultado(arquivo_saida, contagem_filmes)
for filme, contagem in sorted(contagem_filmes.items(), key=lambda x: (-x[1], x[0])):
    print(f"O filme '{filme}' aparece {contagem} vez(es) no dataset.")
