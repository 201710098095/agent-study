"""
Day 2 练习：命令行 BMI 计算器（需要你补全 TODO）

运行方式（在 python-basics 目录下）：
    uv run day02/bmi.py

公式：BMI = 体重(kg) / 身高(m) ** 2

判断标准（中国成人）：
    BMI < 18.5          偏瘦
    18.5 <= BMI < 24    正常
    24 <= BMI < 28      超重
    BMI >= 28           肥胖

要求：
    1. 用 input() 读取体重和身高 —— 注意：input() 返回的永远是 str，要用 float() 转换
    2. 计算 BMI，并判断体型（if / elif / else）
    3. 输出结果，BMI 保留 2 位小数（f-string 用 :.2f）

提示：
    - input("提示文字") 会等待你在终端输入并回车，返回一个字符串
    - Python 的 elif 就是 JS 的 else if
"""

# 1：读取体重，并转换为 float
weight = float(input("请输入体重(kg)："))

# 2：读取身高（单位：米），并转换为 float
height = float(input("请输入身高(m)："))

# 3：计算 BMI
bmi = weight / (height ** 2)

# 4：判断体型（< 18.5 偏瘦；< 24 正常；< 28 超重；否则肥胖）
if bmi < 18.5:
    category = "偏瘦"
elif bmi < 24:
    category = "正常"
elif bmi < 28:
    category = "超重"
else:
    category = "肥胖"
# 5：输出结果（保留 2 位小数）
print(f"你的 BMI 是 {bmi:.2f}，体型：{category}")
