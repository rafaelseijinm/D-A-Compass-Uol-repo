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

def ator_com_maior_media_receita(file_path):
    dados = ler_csv(file_path)
    
    indice_ator = 0
    indice_media = 3

    maior_media = 0
    ator_com_maior_media = ""

    for linha in dados:
        if len(linha) <= indice_media:
            print(f"Linha incompleta ignorada: {linha}")
            continue
        
        ator = linha[indice_ator]
        
        try:
            media = float(linha[indice_media].replace(',', '').strip())
        except ValueError:
            print(f"Erro ao converter média para o ator {ator}: {linha[indice_media]}")
            continue
        
        if media > maior_media:
            maior_media = media
            ator_com_maior_media = ator
    
    return ator_com_maior_media, maior_media

def escrever_resultado(arquivo, ator, media_receita):
    with open(arquivo, 'a', encoding='utf-8') as file:
        file.write(f"O ator com a maior média de receita de bilheteira bruta por filme é {ator} com uma média de ${media_receita:,.2f}.\n")

file_path = r'C:\Users\ksraf\OneDrive\Área de Trabalho\D&A - CompassUol\Sprint_03\Exercícios\actors.csv'
ator, media_receita = ator_com_maior_media_receita(file_path)
arquivo_saida = r'C:\Users\ksraf\OneDrive\Área de Trabalho\D&A - CompassUol\Sprint_03\Exercícios\etapa-03.txt'
escrever_resultado(arquivo_saida, ator, media_receita)
print(f"O ator com a maior média de receita de bilheteira bruta por filme é {ator} com uma média de ${media_receita:,.2f}.")

