import requests,json

response = requests.get("https://ve.dolarapi.com/v1/dolares/oficial")
datos = response.json()
#print(datos)
print(datos['promedio'])


with open("data.json","r") as file:
    config = json.load(file)
    print(config)

print(f"Hola, {config['usuario']} Tienes un saldo de {config['saldo']}$ ({config['saldo']*datos['promedio']} Bs)")