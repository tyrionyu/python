# 第 49 天：datetime 模块 —— 处理日期和时间

> 每天 30-45 分钟 · 一次只推 1 个新知识点 · 练习区不含答案

## 1. 昨日回顾
math 模块是干什么的？math.pi 为什么没有括号？

## 2. 今日知识点
想获取「现在几点」「今天几号」，用 datetime 模块。

```python
from datetime import datetime

now = datetime.now()
print(now)
print(now.year, now.month, now.day)
```

输出当前时间，如 `2026-12-14 12:41:30.123456` 和 `2026 12 14`。

- `from datetime import datetime` —— 从 datetime 模块导入 datetime 类（同名，照抄即可）；
- `datetime.now()` —— 获取**当前时间**，存进 now；
- `now.year`、`now.month`、`now.day` —— 取年、月、日（属性，没括号）；
- 还能取 now.hour（时）、now.minute（分）、now.second（秒）。

> 术语卡：**属性** = 对象身上的数据（如 now.year），点访问、**没括号**；**方法** = 对象能做的事，**有括号**（如 datetime.now()）。

## 3. 必做练习
**练习 1：打印当前时间** — 用 `from datetime import datetime` + `datetime.now()` 打印当前完整日期时间。

**练习 2：取出年月日** — 用 now.year、now.month、now.day 分别打印年、月、日三行。

## 4. 挑战练习（可选）
用 f-string 把当前时间格式化成 `2026年12月14日`。提示：`f"{now.year}年{now.month}月{now.day}日"`。

## 5. 自查清单
- [ ] 我知道 datetime.now() 获取当前时间
- [ ] 我知道 now.year 等是属性（没括号）
- [ ] 我能区分「属性」和「方法」
- [ ] 我知道 `from datetime import datetime` 的写法
- [ ] 挑战题我能用 f-string 格式化日期

## 6. 三级提示
<details><summary>一级：方向</summary>练习 1、2 都是「导入 + now() + 取属性」。挑战题用 f-string 拼。</details>
<details><summary>二级：定位</summary>属性 now.year 没括号。挑战题 `f"{now.year}年{now.month}月{now.day}日"`。</details>
<details><summary>三级：关键语法</summary>`from datetime import datetime`；`now=datetime.now()`；取 now.year、now.month、now.day。</details>

## 7. 一句话总结
datetime.now() 是干什么的？「属性」和「方法」在写法上怎么区分？
