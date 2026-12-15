# 第 57 天：raise —— 主动「抛出」异常

> 每天 30-45 分钟 · 一次只推 1 个新知识点 · 练习区不含答案

## 1. 昨日回顾
else 和 finally 分别什么时候执行？它们有什么区别？

## 2. 今日知识点
之前是「被动接住」程序自己报的错。有时想**主动报错**——如用户输入不合理的值，用 `raise` 主动抛异常。

```python
age = -5
if age < 0:
    raise ValueError("年龄不能为负数")
print("你的年龄是", age)
```

age 是负数时抛错、程序停：`ValueError: 年龄不能为负数`。改成 20 则正常打印。

- `raise ValueError("提示信息")` —— 主动抛异常，括号里是错误说明；
- 一旦执行 raise，程序**立即停止**（除非被 try/except 接住）；
- 让不合理输入「尽早暴露」，别带着错误数据继续算。

> 术语卡：**raise** = 主动抛出异常，用于「数据不合法时主动报错」。

## 3. 必做练习
**练习 1：检查负数** — 设 `score=-10`；输出抛错 `ValueError: 分数不能为负`；验收：`if score<0: raise ValueError(...)`；改成 80 不抛错。

**练习 2：用函数封装检查** — 定义 `def set_age(age):`，age<0 时 raise ValueError，否则 return age；分别用合法和非法值测试。

## 4. 挑战练习（可选）
把 raise 和 try/except 结合：调用 `set_age(-5)`，用 try/except 接住异常，打印友好提示 `年龄有误` 而不是让程序崩溃。

## 5. 自查清单
- [ ] 我知道 raise 是主动抛出异常
- [ ] 我知道 raise 后程序会停止（除非被接住）
- [ ] 我知道 raise 常用于「数据不合法」
- [ ] 练习 2 我能在函数里 raise
- [ ] 挑战题我能用 try/except 接住 raise 的错

## 6. 三级提示
<details><summary>一级：方向</summary>练习 1、2 都是「条件判断 + raise」。挑战题在外面包 try/except。</details>
<details><summary>二级：定位</summary>练习 2 函数里 `if age<0: raise ValueError("...")`，否则 return。</details>
<details><summary>三级：关键语法</summary>`raise 异常类型("提示")`。接住 `try: ... except ValueError: print("...")`。</details>

## 7. 一句话总结
raise 是干什么的？为什么要「主动」报错而不是让程序自己出错？
