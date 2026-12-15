# 第 53 天：map 和 filter —— 列表的「批量处理」

> 每天 30-45 分钟 · 一次只推 1 个新知识点 · 练习区不含答案

## 1. 昨日回顾
os 模块是干什么的？os.getcwd() 和 os.listdir(".") 分别返回什么？

## 2. 今日知识点
除了列表推导式，还有 `map`（每个元素做变换）和 `filter`（筛选）做批量处理。

```python
nums = [1, 2, 3, 4]

doubled = list(map(lambda x: x * 2, nums))
print(doubled)

evens = list(filter(lambda x: x % 2 == 0, nums))
print(evens)
```

输出 `[2,4,6,8]` / `[2,4]`。

- `map(函数, 列表)` —— 对**每个元素**执行函数，返回所有结果；
- `filter(函数, 列表)` —— 只**留下**让函数返回 True 的元素；
- 外面套 `list(...)` 转成列表。

和列表推导式**等价**：`map(...)` ≈ `[x*2 for x in nums]`，filter ≈ `[x for x in nums if ...]`。

> 术语卡：**map** = 映射（逐个变换）；**filter** = 过滤（按条件筛选）。日常更常用列表推导式，看懂这两个也有用。

## 3. 必做练习
**练习 1：map 求平方** — 设 `nums=[1,2,3]`；输出 `[1,4,9]`；验收：用 map + lambda 求平方，套 list() 打印。

**练习 2：filter 筛选偶数** — 设 `nums=[1,2,3,4,5,6]`；输出 `[2,4,6]`；验收：用 filter + lambda 筛偶数，套 list() 打印。

## 4. 挑战练习（可选）
分别用「列表推导式」和「map/filter」实现：把 `[1,2,3,4]` 中 >2 的数翻倍，输出都是 `[6,8]`。体会两种写法差别。

## 5. 自查清单
- [ ] 我知道 map 是逐个变换
- [ ] 我知道 filter 是按条件筛选
- [ ] 我知道结果要套 list() 才是列表
- [ ] 我知道它们和列表推导式的对应关系
- [ ] 我能说出日常更推荐哪种写法

## 6. 三级提示
<details><summary>一级：方向</summary>练习 1 用 map，练习 2 用 filter，都要套 list()。</details>
<details><summary>二级：定位</summary>练习 1 `list(map(lambda x:x*x, nums))`。练习 2 `list(filter(lambda x:x%2==0, nums))`。</details>
<details><summary>三级：关键语法</summary>`list(map(函数,列表))`、`list(filter(函数,列表))`。函数可用 lambda。</details>

## 7. 一句话总结
map 和 filter 分别干什么？它们和列表推导式是什么关系？
