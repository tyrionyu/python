# 第 55 天：zip —— 把多个列表「配对」

> 每天 30-45 分钟 · 一次只推 1 个新知识点 · 练习区不含答案

## 1. 昨日回顾
sum、max、min、len 分别干什么？怎么用它们求平均分？

## 2. 今日知识点
有名字列表和成绩列表，想**一一对应**遍历，用 `zip`。

```python
names = ["小明", "小红", "小刚"]
scores = [90, 85, 78]

for name, score in zip(names, scores):
    print(name, score)
```

输出：`小明 90` / `小红 85` / `小刚 78`。

- `zip(names, scores)` —— 把两列表**按位置配对**；
- `for name, score in zip(...)` —— 一次拆出配对的两个值；
- 像「拉链」把两列数据扣起来。

⚠️ 两列表**长度不同**时，zip 在**最短的**用完时停止（多余忽略）。

> 术语卡：**zip** = 把多个列表按位置一一配对，常用于同时遍历多个列表。

## 3. 必做练习
**练习 1：配对打印** — 设 `names=["语文","数学"]`，`scores=[88,92]`；输出 `语文 88`、`数学 92`；验收：用 zip 配对遍历打印。

**练习 2：配成字典** — 输出 `{'语文':88,'数学':92}`；验收：用 `dict(zip(names, scores))` 打印。

## 4. 挑战练习（可选）
用 zip 同时遍历三个列表 names、scores、ages，每行打印三个值。提示：`for n,s,a in zip(names,scores,ages):`，zip 支持任意多个列表。

## 5. 自查清单
- [ ] 我知道 zip 是把列表按位置配对
- [ ] 我知道 `for a,b in zip(列表1,列表2)` 的写法
- [ ] 我知道长度不同时以最短的为准
- [ ] 我知道 `dict(zip(...))` 能直接转字典
- [ ] 挑战题我知道 zip 支持多个列表

## 6. 三级提示
<details><summary>一级：方向</summary>练习 1 用 zip 遍历。练习 2 用 dict(zip())。挑战题 zip 三个列表。</details>
<details><summary>二级：定位</summary>练习 2 是 `dict(zip(names,scores))`。挑战题 `zip(names,scores,ages)`。</details>
<details><summary>三级：关键语法</summary>`for a,b in zip(列表1,列表2):`。转字典 `dict(zip(键列表,值列表))`。</details>

## 7. 一句话总结
zip 是干什么的？两个列表长度不同时会怎样？
