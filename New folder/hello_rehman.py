import json
abdul='{"name":"ali","age":20,"city":"fsd}'
rehman=json.loads(abdul)
print(rehman["age"])