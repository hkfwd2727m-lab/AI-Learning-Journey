# Python基础笔记

> 📅 学习时间：
> 📺 课程：小甲鱼《零基础入门学习Python》

## 第1天：基本语法
### 变量与数据类型
```
整数 int       → 1, 100, -5
浮点数 float   → 3.14, 0.5
字符串 str     → "hello", 'AI'
布尔值 bool    → True, False
列表 list      → [1, 2, 3]
字典 dict      → {"name": "诗琪", "age": 25}
```

### 练习代码
见 `exercises/01_basics.py`

### 关键概念
- 变量不需要声明类型
- 缩进很重要（Python用缩进表示代码块）
- 注释用 `#`

---

## 第2天：控制流与函数
### if条件判断
```python
if score >= 60:
    print("及格")
else:
    print("不及格")
```

### for循环
```python
for i in range(5):
    print(i)
```

### 函数
```python
def greet(name):
    return f"你好，{name}！"
```

---

## 第3天：数据结构
### 列表操作
```
append()  → 添加元素
remove()  → 删除元素
len()     → 获取长度
索引访问  → list[0]
切片      → list[1:3]
```

### 字典操作
```
dict["key"]    → 取值
dict.keys()    → 所有键
dict.values()  → 所有值
```

---

## 遇到问题

### Q: 为什么我的代码报错"IndentationError"？
A: Python对缩进很敏感，同一代码块必须对齐。

### Q: 列表和字典什么区别？
A: 列表像有序的抽屉柜（编号0,1,2...），字典像带标签的储物盒。
