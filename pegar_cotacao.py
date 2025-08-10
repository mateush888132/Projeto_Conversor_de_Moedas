import requests

def pegar_cotacao_moeda(moeda_origem, moeda_destino):
    moeda_origem = moeda_origem.upper().strip()
    moeda_destino = moeda_destino.upper().strip()
    link = f"https://economia.awesomeapi.com.br/last/{moeda_origem}-{moeda_destino}"

    resposta = requests.get(link)
    dados = resposta.json()
    print("Resposta da API:", dados)  # Print pra ver exatamente o que chega
    chave = f"{moeda_origem}{moeda_destino}"
    if chave in dados:
        return dados[chave]["bid"]
    else:
        print(f"Chave {chave} não encontrada na resposta.")
        return None

