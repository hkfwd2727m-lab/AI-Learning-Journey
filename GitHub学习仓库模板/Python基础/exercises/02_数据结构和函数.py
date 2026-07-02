"""
Python基础练习 - Day 2
列表、字典、函数
"""

# 1. 列表操作
scores = [85, 92, 78, 90, 88]
print(f"成绩列表：{scores}")
print(f"最高分：{max(scores)}")
print(f"最低分：{min(scores)}")
print(f"平均分：{sum(scores)/len(scores)}")

# 2. 字典操作
student = {
    "name": "诗琪",
    "score": 92,
    "subject": "机器学习"
}
print(f"\n学生信息：")
for key, value in student.items():
    print(f"  {key}: {value}")

# 3. 函数练习
def calculate_bmi(weight, height):
    """计算BMI指数"""
    bmi = weight / (height ** 2)
    return bmi

my_bmi = calculate_bmi(55, 1.65)
print(f"\n我的BMI：{my_bmi:.1f}")
if my_bmi < 18.5:
    print("偏瘦")
elif my_bmi < 24:
    print("正常")
else:
    print("偏重")

# 4. 列表推导式
numbers = [1, 2, 3, 4, 5]
squares = [n**2 for n in numbers]
print(f"\n数字的平方：{squares}")

print("\n✅ 数据结构练习完成！")
