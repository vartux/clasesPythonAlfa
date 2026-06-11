import json 

def hola():
    print("Haceer una funcionalidad")

def adios():
    print("adios funciona")

def bienvenida(nombre):
    print(f"BIenvenido {nombre}")


def gastos():
    cantidad = input("Cuantos gastos quieres ingrewsar?")
    for i in range(int(cantidad)):
        input(f"Ingrese cantidad {i}:")

def read_data():
    with open("data.json","r") as file:
        config = json.load(file)
        return config
    
def save_data(data):
    with open("data.json","w") as file:
        json.dump(data,file)
        
def sumar_saldo(valor):
    config = read_data()
    config["saldo"] += valor
    save_data(config)
    
sumar_saldo(250)
