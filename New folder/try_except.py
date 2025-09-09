# ===============================================================
            # JSON IN Python 
# ==============================================================


# import json

# # some JSON:
# x =  '{ "name":"John", "age":30, "city":"New York"}'

# # parse x:
# y = json.loads(x)

# # the result is a Python dictionary:
# print(y["age"])

# import json

# # a Python object (dict):
# x = {
#   "name": "John",
#   "age": 30,
#   "city": "New York"
# }

# # convert into JSON:
# y = json.dumps(x)

# # the result is a JSON string:
# print(y)

# import json

# print(json.dumps({"name": "John", "age": 30}))
# print(json.dumps(["apple", "bananas"]))
# print(json.dumps(("apple", "bananas")))
# print(json.dumps("hello"))
# print(json.dumps(42))
# print(json.dumps(31.76))
# print(json.dumps(True))
# print(json.dumps(False))
# print(json.dumps(None))

# import requests
# print(requests.__version__)

import requests

# Dummy API endpoint ka URL
url = "https://jsonplaceholder.typicode.com/posts"

# API se GET request bhejna
response = requests.get(url)

# Status code check karna
if response.status_code == 200:
    # Agar response successful hai, toh JSON data ko print karte hain
    data = response.json()  # JSON data ko Python dictionary me convert karna
    print("Data fetched successfully:")
    print(data)             # Data ko print karna
else:
    print("Failed to fetch data. Status code:", response.status_code)

