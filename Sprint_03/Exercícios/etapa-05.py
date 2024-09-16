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

def listar_atores(file_path):
    dados = ler_csv(file_path)
    indice_ator = 0
    indice_gross = 1
    
    receita_atores = {}
    
    for linha in dados:
        if len(linha) <= indice_gross:
            print(f"Linha incompleta ignorada: {linha}")
            continue
        
        ator = linha[indice_ator]
        
        try:
            total_gross = float(linha[indice_gross].replace(',', '').strip())
            
            if ator in receita_atores:
                receita_atores[ator] += total_gross
            else:
                receita_atores[ator] = total_gross
                
        except ValueError:
            print(f"Erro ao converter receita para o ator {ator}: {linha[indice_gross]}")
            continue

    atores_ordenados = sorted(receita_atores.items(), key=lambda x: -x[1])

    with open(r'C:\Users\ksraf\OneDrive\Área de Trabalho\D&A - CompassUol\Sprint_03\Exercícios\etapa-05.txt', 'a', encoding='utf-8') as file:
        for ator, total_gross in atores_ordenados:
            file.write(f"{ator} - ${total_gross:,.2f}\n")
            print(f"{ator} - ${total_gross:,.2f}")
file_path = r'C:\Users\ksraf\OneDrive\Área de Trabalho\D&A - CompassUol\Sprint_03\Exercícios\actors.csv'
listar_atores(file_path)

