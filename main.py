import requests
import os
from datetime import datetime

API_URL = "https://zenquotes.io/api/random"

def limpar_terminal():
    os.system("cls" if os.name == "nt" else "clear")

def buscar_citacao():
    try:
        resposta = requests.get(API_URL)
        dados = resposta.json()

        frase = dados[0]["q"]
        autor = dados[0]["a"]

        return frase, autor

    except Exception as erro:
        return None, f"Erro: {erro}"

def exibir_citacao():
    limpar_terminal()

    agora = datetime.now().strftime("%d/%m/%Y %H:%M")

    print("=" * 50)
    print("✨ BOT DE CITAÇÕES MOTIVACIONAIS ✨")
    print("=" * 50)
    print(f"📅 {agora}\n")

    frase, autor = buscar_citacao()

    if frase:
        print(f'"{frase}"\n')
        print(f"— {autor}")
    else:
        print(autor)

    print("\n" + "=" * 50)

if __name__ == "__main__":
    exibir_citacao()