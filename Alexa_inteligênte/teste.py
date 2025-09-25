from http.client import responses
from time import time

import requests

def chamar_ollama(prompt_usuario):
    url = "http://localhost:11434/api/generate"
    prompt_formatado = f"Escreva em até 10 palavras a resposta para isso: {prompt_usuario}"
    payload = {
        "model": "llama3.2",
        "prompt": prompt_formatado,
        "stream": False
    }
    try:
        response = requests.post(url, json=payload)
        response.raise_for_status()#caso der um erro de requisição
        resposta_modelo = response.json().get("response", "").strip()
        return resposta_modelo
    except requests.exceptions.RequestException as e:
        return f"Erro ao acessar o Ollama: {e}"

msg = input("Digite o qeu deseja saber da IA: ")
tempo_inicial = time()
resposta = chamar_ollama(msg)
print(f"Tempo de execução: {time() - tempo_inicial}s")
print(resposta)