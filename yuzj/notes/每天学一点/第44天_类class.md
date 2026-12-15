# 第 44 天：类 class —— 面向对象入门

> 每天 30-45 分钟 · 一次只推 1 个新知识点 · 练习区不含答案

## 1. 昨日回顾
递归是什么？为什么递归必须有「停止条件」？

## 2. 今日知识点
之前变量和函数是「分开」的。**类**能把「数据」和「操作数据的函数」打包在一起，叫**面向对象**。

```python
class Student:
    def __init__(self, name, score):
        self.name = name
        self.score = score

    def show(self):
        print(f"{self.name}的成绩是{self.score}")

s = Student("小明", 90)
s.show()
```

输出 `小明的成绩是90`。

- `class Student:` —— 定义一个类（「学生」模板）；
- `__init__` —— **初始化方法**，创建对象时自动执行，存数据；
- `self` —— 指「这个对象自己」，类里方法第一个参数都写它；
- `s = Student("小明",90)` —— 用类**创建对象**；
- `s.show()` —— 调用对象的方法。

> 术语卡：**类** = 模板；**对象** = 用模板造出的具体实例；**self** = 对象自己。

## 3. 必做练习
**练习 1：创建一个类** — 定义 `class Dog:`，`__init__` 存 name，`bark` 方法打印 `self.name + "在叫"`；创建 `Dog("旺财")` 并调用 bark，输出 `旺财在叫`。

**练习 2：两个对象互不影响** — 用同一个 Dog 类创建两个不同名字的对象，分别调用 bark，输出 `阿黄在叫`、`小黑在叫`。

## 4. 挑战练习（可选）
定义 `Calculator` 类，方法 `add(self,a,b)` 返回两数之和。创建对象调用 `add(3,5)` 打印 `8`。

## 5. 自查清单
- [ ] 我知道 class 是定义类（模板）
- [ ] 我知道 __init__ 是创建对象时自动执行
- [ ] 我知道 self 指对象自己
- [ ] 我知道「创建对象」和「调用方法」的写法
- [ ] 我知道不同对象的数据互不影响

## 6. 三级提示
<details><summary>一级：方向</summary>练习 1、2 都是「定义类 + __init__ 存数据 + 方法用 self 取数据 + 创建对象调用」。</details>
<details><summary>二级：定位</summary>`__init__(self,name)` 里写 `self.name=name`。方法里用 self.name 取。创建 `Dog("名字")`。</details>
<details><summary>三级：关键语法</summary>`class 类名:` → `def __init__(self,参数): self.x=参数` → `def 方法(self): ...`。创建 `对象=类名(参数)`。</details>

## 7. 一句话总结
类和对象是什么关系？self 是干什么的？
