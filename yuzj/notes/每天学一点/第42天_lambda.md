# 第 42 天：lambda —— 一行的「迷你函数」

> 每天 30-45 分钟 · 一次只推 1 个新知识点 · 练习区不含答案

## 1. 昨日回顾
items() 和 `for k in d` 遍历有什么区别？哪个能同时拿到键和值？

## 2. 今日知识点
有些函数特别简单（就一行），用 def 有点啰嗦。用 **lambda**（匿名函数）一行写迷你函数。

```python
add = lambda a, b: a + b
print(add(3, 5))
```

输出 `8`。

- `lambda a, b: a + b` —— 冒号前是参数，冒号后是「返回的表达式」；
- 相当于 `def add(a,b): return a+b`，但更简短。

**最实用场景**：配合 sorted 的 `key` 参数按长度排：

```python
words = ["banana", "apple", "cherry"]
print(sorted(words, key=len))
```

输出 `['apple','banana','cherry']`，`key=len` 表示「按长度排」。

> 术语卡：**lambda** = 匿名函数，一行定义简单函数；**key 参数** = 告诉 sorted「按什么规则排」。

## 3. 必做练习
**练习 1：写一个 lambda** — 写 lambda 求平方 `lambda x: x*x`，赋给变量后调用打印 `square(5)` 得 `25`。

**练习 2：sorted 按长度排** — 设 `words=["hi","hello","hey"]`；输出 `['hi','hey','hello']`；验收：用 `sorted(words, key=len)`。

## 4. 挑战练习（可选）
`people=[{"name":"小明","age":20},{"name":"小红","age":18}]`，按年龄排序。提示：`key=lambda p: p["age"]`。

## 5. 自查清单
- [ ] 我知道 lambda 是匿名函数
- [ ] 我知道冒号前是参数，冒号后是返回表达式
- [ ] 我知道 `sorted(..., key=len)` 是按长度排序
- [ ] 我能说出 lambda 和 def 的等价关系
- [ ] 挑战题我理解 key=lambda 的用法

## 6. 三级提示
<details><summary>一级：方向</summary>练习 1 写 `square=lambda x: x*x`。练习 2 用 `key=len`。</details>
<details><summary>二级：定位</summary>练习 1 调用 `square(5)`。挑战题 lambda 参数是每个字典，返回 `p["age"]`。</details>
<details><summary>三级：关键语法</summary>`变量=lambda 参数: 表达式`。排序 `sorted(列表,key=len)` 或 `key=lambda x: ...`。</details>

## 7. 一句话总结
lambda 是什么？`sorted(words, key=len)` 里的 key 起什么作用？
