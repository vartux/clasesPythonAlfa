import json

with open("config.json","w") as file:
    config = json.load(file)

print(config["usuario"])