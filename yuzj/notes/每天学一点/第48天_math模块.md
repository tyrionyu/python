# 第 48 天：math 模块 —— 数学计算的「工具箱」

> 每天 30-45 分钟 · 一次只推 1 个新知识点 · 练习区不含答案

## 1. 昨日回顾
__str__ 是干什么的？它为什么必须用 return 而不是 print？

## 2. 今日知识点
Python 自带 math 模块装了很多数学函数：开平方、圆周率、取整等。用 `import math` 借进来。

```python
import math

print(math.sqrt(16))
print(math.pi)
print(math.floor(3.7))
print(math.ceil(3.2))
```

输出：`4.0` / `3.141592653589793` / `3` / `4`。

| 写法 | 作用 |
|---|---|
| `math.sqrt(x)` | 求 x 的平方根 |
| `math.pi` | 圆周率 π（**没有括号**，是值不是函数） |
| `math.floor(x)` | 向下取整（3.7→3） |
| `math.ceil(x)` | 向上取整（3.2→4） |

⚠️ math.pi 后面**没有括号**（它是数值）；sqrt、floor 后面**有括号**（是函数）。

> 术语卡：**取整** = 把小数变整数；floor 向下（往小取），ceil 向上（往大取）。

## 3. 必做练习
**练习 1：开平方和圆周率** — 打印 `math.sqrt(25)` 得 `5.0`，再打印 `math.pi`。验收：import math。

**练习 2：两种取整** — 设 `x=4.3`；分别用 `math.floor(x)`、`math.ceil(x)` 打印，输出 `4`、`5`。

## 4. 挑战练习（可选）
计算半径 3 的圆面积（π×r²），输出约 `28.27`。提示：`math.pi * 3 ** 2`，`**` 是乘方。

## 5. 自查清单
- [ ] 我知道 import math 导入数学模块
- [ ] 我知道 math.sqrt 是开平方
- [ ] 我知道 math.pi 没有括号（是值不是函数）
- [ ] 我知道 floor 向下取整、ceil 向上取整
- [ ] 挑战题我能用 `**` 算乘方

## 6. 三级提示
<details><summary>一级：方向</summary>练习 1、2 都是「import + 调用模块函数」。挑战题用 pi 和乘方。</details>
<details><summary>二级：定位</summary>练习 2 注意 floor 和 ceil 的方向。挑战题 `math.pi * r ** 2`。</details>
<details><summary>三级：关键语法</summary>`import math`；`math.sqrt(x)`、`math.pi`、`math.floor(x)`、`math.ceil(x)`；乘方 `r**2`。</details>

## 7. 一句话总结
math 模块是干什么的？math.pi 为什么没有括号？
