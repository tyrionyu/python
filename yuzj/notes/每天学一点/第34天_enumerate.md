# 第 34 天：enumerate() —— 遍历时同时拿到「下标和值」

> 每天 30-45 分钟 · 一次只推 1 个新知识点 · 练习区不含答案

## 1. 昨日回顾
split() 和 join() 分别把什么变成什么？join 的写法是「谁点谁」？

## 2. 今日知识点
`for x in 列表:` 只拿到**元素**。有时还需要**下标**（如打印「第 1 名：小明」），用 `enumerate()`。

```python
names = ["小明", "小红", "小刚"]
for i, name in enumerate(names):
    print(i, name)
```

输出 `0 小明` / `1 小红` / `2 小刚`。

- `enumerate(names)` —— 把列表变成「带下标」的可遍历对象；
- `for i, name in ...` —— 一次拆出两个：i 是**下标**（从 0 开始），name 是**元素**；
- 想从 1 开始，加 `start=1`：`enumerate(names, start=1)`。

> 术语卡：**enumerate** —— 遍历时同时给出下标和元素；`start=` 指定下标从几开始。

## 3. 必做练习
**练习 1：带下标打印** — 设 `fruits=["苹果","香蕉","橙子"]`；输出 `0 苹果` 等三行；验收：用 enumerate 打印下标和元素。

**练习 2：从 1 开始的排名** — 设 `names=["张三","李四","王五"]`；输出 `第1名：张三` 等；验收：用 `enumerate(..., start=1)` + f-string。

## 4. 挑战练习（可选）
`scores=[90,85,78]`，用 `enumerate(..., start=1)` 打印 `第1名 90分` 等。再想：打印「一共 3 个人」可结合什么函数？（提示 len()）

## 5. 自查清单
- [ ] 我知道 enumerate 能同时拿到下标和值
- [ ] 我知道 `for i,name in enumerate(...)` 两变量含义
- [ ] 我知道下标默认从 0 开始
- [ ] 我知道 start=1 让下标从 1 开始
- [ ] 我能说清 enumerate 和普通 for 的区别

## 6. 三级提示
<details><summary>一级：方向</summary>练习 1、2 都是 `for i,x in enumerate(列表)` 结构，练习 2 加 start=1。</details>
<details><summary>二级：定位</summary>练习 2 用 f-string 拼 `f"第{i}名：{name}"`。</details>
<details><summary>三级：关键语法</summary>`for i,x in enumerate(列表, start=1):` 换行缩进写 `print(f"...{i}...{x}...")`。</details>

## 7. 一句话总结
enumerate 是干什么的？start=1 的作用是什么？
