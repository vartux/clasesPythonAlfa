import json

#para leer
with open("data.json","r") as file:
    config = json.load(file)
    print(config)

config['saldo'] = float(input("Ingrese un monto: "))

#para escribir
with open("data.json","w") as file:
    json.dump(config,file)
    print("Se escribio en el archivo")
