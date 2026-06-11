import json 

with open("registros.json","r") as file:
    config = json.load(file)
    print(config)

user = input('User? ')
password = input('Password?')



for i in config:
    if(user == i['user']):
        if(password == i['password']):
            print("Accedio")
        else:
            print("Contrasena incorrectao")
    else:   
        print("usuario incorrectao")
