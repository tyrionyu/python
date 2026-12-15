# 第 18 天：break 和 continue —— 控制循环的「刹车」和「跳板」

> 每天 30-45 分钟 · 一次只推 1 个新知识点 · 练习区不含答案

## 1. 昨日回顾
`text.upper()` 单独写一行为什么是「白写」？要让它生效该怎么做？

## 2. 今日知识点
循环有时想**中途退出**，或**跳过某一次**，靠 `break` 和 `continue`。

```python
for i in range(1, 6):
    if i == 3:
        continue   # 跳过 i=3 这一次
    if i == 5:
        break      # 到 5 整个退出
    print(i)
```

输出 `1`、`2`、`4`。

- `continue`：**跳过本轮**，直接进入下一轮（3 没打印）；
- `break`：**立即结束整个循环**，后面轮次都不跑（5 及以后没打印）。

一句话记住：`continue` = 这次不算，继续下一轮；`break` = 不干了，整个结束。

> ⚠️ 它们只影响**离它最近的那一层循环**。循环套循环时，break 只跳出内层。

> 术语卡：**break / continue** —— 循环控制语句，一个终止循环，一个跳过本轮。

## 3. 必做练习
**练习 1：跳过偶数** — 设 `nums=[1,2,3,4,5,6]`；输出 1、3、5；验收：for+if+continue，遇到偶数跳过。

**练习 2：找到就停** — 设 `nums=[3,7,2,9,5]`；只打印 3、7，遇到 2 停止；验收：for+if+break。

## 4. 挑战练习（可选）
猜数字升级：猜对就 `break` 退出并打印 `猜对了`。预习概念：`while True:` 是永远为真的循环，必须靠 break 停。

## 5. 自查清单
- [ ] 我知道 break 是结束整个循环
- [ ] 我知道 continue 是跳过本轮
- [ ] 我能说清两者区别
- [ ] 我知道它们只影响最近一层循环
- [ ] 挑战题我理解 while True 为什么必须配 break

## 6. 三级提示
<details><summary>一级：方向</summary>练习 1 在判断偶数后 continue；练习 2 在判断等于 2 后 break。</details>
<details><summary>二级：定位</summary>continue/break 写在 if 里面、print 之前。练习 2 的 print 放 if 之后。</details>
<details><summary>三级：关键语法</summary>`if 条件: continue` 或 `if 条件: break`，写在循环体里。挑战题 `while True:` 里猜对 break。</details>

## 7. 一句话总结
break 和 continue 的区别是什么？各在什么场景用？
