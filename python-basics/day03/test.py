name_len = {name: len(name) for name in ["Tom", "Jerry"]} 
print(name_len)
# {'Tom': 3, 'Jerry': 5}

for name in ["Tom", "Jerry"]:
    print(name, len(name))
# Tom 3
# Jerry 5


name_len = [name for name in ["Tom", "Jerry"] if len(name) > 3]
print(name_len)
# ['Jerry']