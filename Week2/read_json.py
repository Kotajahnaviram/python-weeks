# import json
# with open('data.json', 'r') as file:
#     data = json.load(file)
#     print(data)


import json

data = {
    "name": "janu",
    "age": 20,
    "city": "guntur"
}

with open("data.json", "w") as file:
    json.dump(data, file)


import json
with open("data.json", "r") as file:
    content = json.load(file)
    print(content)


