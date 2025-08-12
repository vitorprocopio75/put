import requests

# URL do recurso que queremos atualizar
url = "http://172.25.253.124:5000/put_alunos"


dados = {
    "nome": "Vitor Procopio ",
    "email": "vitor@example.com"
}

id = 3 
response = requests.put(f"{url}/{id}",json=dados)
print(response.status_code)