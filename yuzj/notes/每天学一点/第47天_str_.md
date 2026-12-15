# 第 47 天：__str__ —— 让对象「打印出来好看」

> 每天 30-45 分钟 · 一次只推 1 个新知识点 · 练习区不含答案

## 1. 昨日回顾
什么是自定义模块？`import mytool` 和 `from mytool import add` 有什么区别？

## 2. 今日知识点
直接 `print(对象)` 默认打印一串看不懂的地址。定义 `__str__` 方法可**自定义对象被打印时显示什么**。

```python
class Student:
    def __init__(self, name, score):
        self.name = name
        self.score = score

    def __str__(self):
        return f"学生{self.name}，成绩{self.score}"

s = Student("小明", 90)
print(s)
```

输出 `学生小明，成绩90`。

- `__str__(self)` 是**特殊方法**，`print(对象)` 时自动被调用；
- 必须 `return` 一个**字符串**；
- 没有它，print(s) 会显示 `<__main__.Student object at 0x...>`。

> 术语卡：**特殊方法（魔法方法）** = 名字前后有双下划线 `__`，由 Python 在特定时机自动调用，如 __init__、__str__。

## 3. 必做练习
**练习 1：自定义打印** — 定义 Book 类，__init__ 存 title 和 author，定义 __str__ 返回格式化字符串；创建对象 print 输出 `《Python入门》 作者：某人`。

**练习 2：对比有无 __str__** — 注释掉 __str__ 打印一次（带地址），再加上打印一次自定义的，观察两种输出差别。

## 4. 挑战练习（可选）
给 Dog 类加 __str__，让 print(dog) 显示 `一只叫旺财的狗`。提示：`return f"一只叫{self.name}的狗"`。

## 5. 自查清单
- [ ] 我知道 __str__ 控制对象被 print 时的显示
- [ ] 我知道 __str__ 必须 return 一个字符串
- [ ] 我知道特殊方法名字前后有双下划线
- [ ] 我知道没有 __str__ 时会打印地址
- [ ] 挑战题我能给已有类加 __str__

## 6. 三级提示
<details><summary>一级：方向</summary>练习 1 是「__init__ 存数据 + __str__ 返回字符串 + print 对象」。</details>
<details><summary>二级：定位</summary>`__str__(self)` 里 `return f"...{self.title}...{self.author}..."`。</details>
<details><summary>三级：关键语法</summary>`def __str__(self): return "字符串"`。注意是 return 不是 print。</details>

## 7. 一句话总结
__str__ 是干什么的？它为什么必须用 return 而不是 print？
