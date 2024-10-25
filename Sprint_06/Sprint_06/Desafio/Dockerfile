# Imagem base do Python
FROM python

# Diretório de trabalho dentro do container
WORKDIR /app

# Copia o arquivo requirements.txt (com as dependências) para o container
COPY requirements.txt .

# Instala as dependências do projeto
RUN pip install --no-cache-dir -r requirements.txt

# Copia todos os arquivos da aplicação para o diretório de trabalho do container
COPY . .

# Comando para executar o script Python
CMD ["python", "upload.py"]
