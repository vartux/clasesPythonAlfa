import json

with open("config.json","r") as file:
    config = json.load(file)

print(config["usuario"])

intentos = 0
while(intentos < config["intentos"]):
    user = input("cual es tu usuario?")
    if(user == config["usuario"]):
        print("Usuario valido")
        break
    else:
        print("Usuario invalido")
        intentos = intentos + 1
