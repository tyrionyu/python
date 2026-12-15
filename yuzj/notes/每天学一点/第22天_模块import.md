# 第 22 天：模块 import —— 借用 Python 的「工具箱」

> 每天 30-45 分钟 · 一次只推 1 个新知识点 · 练习区不含答案

## 1. 昨日回顾
return 和 print 的区别是什么？函数没有 return 时，返回的是什么？

## 2. 今日知识点
Python 自带很多「现成工具箱」，叫**模块**。用 `import` 把它「借」进来。

```python
import random

n = random.randint(1, 10)
print(n)
```

运行显示 1–10 的随机整数。

- `import random` —— 把 random 模块借进来（写文件最顶部）；
- `random.randint(1,10)` —— 调用模块里的 randint 函数，生成 1 到 10 的**随机整数**（**含 1 和 10**，和 range 不同）；
- 模块里的函数用「点」访问：`模块名.函数名`。

> 术语卡：**模块 / import** —— 模块是现成函数的集合；import 是导入模块的命令。

## 3. 必做练习
**练习 1：随机骰子** — 输出 1–6 随机整数；验收：`import random` 写顶部，用 `random.randint(1,6)`。多跑几次观察变化。

**练习 2：随机数三连** — 输出三行，每行 1–100 随机整数；验收：用 for 循环 3 次，每次生成打印。

## 4. 挑战练习（可选）
升级猜数字：把 `secret=42` 改成 `secret=random.randint(1,100)`，让目标随机。提示：换掉写死的那行，其余逻辑不变。

## 5. 自查清单
- [ ] 我知道 import 是导入模块
- [ ] 我知道模块里的函数用「点」访问
- [ ] 我知道 randint(a,b) 两端都包含
- [ ] 我知道 import 通常写在文件最顶部
- [ ] 我能说清 randint 和 range 的包含/不包含区别

## 6. 三级提示
<details><summary>一级：方向</summary>练习 1 是导入+生成+打印。练习 2 在 for 循环里生成打印。</details>
<details><summary>二级：定位</summary>import random 放最前面。练习 2 的 randint 写在循环体里。</details>
<details><summary>三级：关键语法</summary>`import random`；`random.randint(1,6)`；循环 `for i in range(3): print(random.randint(1,100))`。</details>

## 7. 一句话总结
import 是干什么的？random.randint(a,b) 生成什么范围的数？
