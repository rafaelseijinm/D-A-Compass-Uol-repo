import boto3
import os
from datetime import datetime

# Credenciais da AWS
aws_access_key = os.getenv('AWS_ACCESS_KEY_ID')
aws_secret_key = os.getenv('AWS_SECRET_ACCESS_KEY')

# Função de upload
def upload_to_s3(file_path, bucket_name, data_type):
    current_date = datetime.now().strftime("%d/%m/%Y")
    file_name = file_path.split('/')[-1]
    s3_key = f"{bucket_name}/Raw/Local/CSV/{data_type}/{current_date}/{file_name}"

    # Conexão com S3
    s3_client = boto3.client(
        's3',
        aws_access_key_id=aws_access_key,
        aws_secret_access_key=aws_secret_key
    )

    try:
        s3_client.upload_file(file_path, bucket_name, s3_key)
        print(f"Upload do arquivo {file_name} concluído com sucesso!")
    except Exception as e:
        print(f"Erro ao fazer upload do arquivo: {e}")
