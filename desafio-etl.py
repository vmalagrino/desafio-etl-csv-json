import csv
import json

# Extract

# cria uma lista vazia para armazenar meus usuários
usuarios = []

# with open () = indica o caminho de meu arquivo, modo leitura (read), e o suporte a ascentos
with open("data/usuarios.csv", mode="r", encoding="utf-8") as arquivo_csv:
    # Cada linha do CSV se torna um dicionário
    leitor = csv.DictReader(arquivo_csv)
    # Cada dicionário (linha) será iterada na lista de usuários
    for linha in leitor:
        usuarios.append(linha)

#Transform

# Para cada usuário da lista usuários
for usuario in usuarios:
    # Uma nova chave é criada no dicionário ("mensagem": "mensagem ao usuário")
    usuario["mensagem"] = (
        f"Olá {usuario["nome"]}, sua conta {usuario["conta"]} foi aberta."
        f"Seu cartão {usuario["cartao"]} está disponível para compras"
    )

#Load

# Indica o caminho do arquivo para receber os dados transformados em modo escrita
with open("data/usuarios-processados.json", mode="w", encoding="utf-8") as arquivo_json:
    # usuários = dados em memória
    # arquivo_json = destino
    # ensure = mantém ascentos
    # indent = formatação
    json.dump(usuarios, arquivo_json, ensure_ascii=False, indent=4)

print("Pipeline ETL executado com sucesso")