print("666")
name = "李天锷"
print(name)

for i in range(5):
    print("*" * (i + 1))

s = 65
if s >= 90:
    print("优秀")
elif s >= 60:
    print("及格啦")
else:
    print("不及格")

for i, v in enumerate([1, 2, 3]):
    print(i, v)

for v in [1, 2, 3]:
    print(v)

for name, age in [("张三", 18), ("李四", 20)]:
    print(name, age)