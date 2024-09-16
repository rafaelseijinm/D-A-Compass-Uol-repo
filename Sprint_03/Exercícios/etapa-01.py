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

def mais_filmes(file_path):
    dados = ler_csv(file_path)
    
    indice_ator = 0
    indice_numero_filmes = 2
    
    maior_numero_filmes = 0
    ator_mais_filmes = ""
    
    for linha in dados:
        if len(linha) <= indice_numero_filmes:
            print(f"Linha incompleta ignorada: {linha}")
            continue
        
        ator = linha[indice_ator]
        
        try:
            numero_filmes = int(float(linha[indice_numero_filmes].strip()))
        except ValueError:
            print(f"Erro ao converter número de filmes para o ator {ator}: {linha[indice_numero_filmes]}")
            continue
        
        if numero_filmes > maior_numero_filmes:
            maior_numero_filmes = numero_filmes
            ator_mais_filmes = ator
    
    return ator_mais_filmes, maior_numero_filmes

def escrever_resultado(arquivo, ator, filmes):
    with open(arquivo, 'a', encoding='utf-8') as file:
        file.write(f"O ator com mais filmes é {ator} com {filmes} filmes.\n")

file_path = r'C:\Users\ksraf\OneDrive\Área de Trabalho\D&A - CompassUol\Sprint_03\Exercícios\actors.csv'
ator, filmes = mais_filmes(file_path)

arquivo_saida = r'C:\Users\ksraf\OneDrive\Área de Trabalho\D&A - CompassUol\Sprint_03\Exercícios\etapa-01.txt'
escrever_resultado(arquivo_saida, ator, filmes)

print(f"O ator com mais filmes é {ator} com {filmes} filmes.")
