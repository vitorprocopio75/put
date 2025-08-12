import requests

# URL base do servidor
url = "http://172.25.253.124:5000"

# 1️⃣ Exibir o código de status de uma requisição GET
res_get = requests.get(url)
print(f"Código de status do GET inicial: {res_get.status_code}")

# 2️⃣ Adicionar seus dados via POST
dados = {
    "nome": "Vitor Procopio ",
    "email": "vitor@example.com"
}
res_post = requests.post(url, json=dados)  # pode usar data=dados se o servidor não aceitar JSON
print(f"Código de status do POST: {res_post.status_code}")
print(f"Resposta do POST: {res_post.json}")

# 3️⃣ Visualizar os dados submetidos via GET
res_get_final = requests.get(url)
print("Dados após POST:")
print(res_get_final.json)
