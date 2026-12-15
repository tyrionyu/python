# 第 30 天：with 语句 —— 文件操作不再忘 close()

> 每天 30-45 分钟 · 一次只推 1 个新知识点 · 练习区不含答案

## 1. 昨日回顾
open() 的三个模式 `"w"`、`"r"`、`"a"` 是什么意思？为什么操作完文件必须 close()？

## 2. 今日知识点
手动 close() 忘了可能丢数据。`with` 能**自动帮你关闭**文件。

```python
with open("test.txt", "w", encoding="utf-8") as f:
    f.write("你好，with！")

with open("test.txt", "r", encoding="utf-8") as f:
    print(f.read())
```

输出 `你好，with！`。

- `with open(...) as f:` —— 打开文件并起名 f；
- 缩进里写操作；
- **缩进结束文件自动关闭**，不用 f.close()；
- 哪怕中间出错也会自动关。

> 术语卡：**上下文管理器** —— with 自动管理资源的开始和结束（这里是自动开关文件），你只管写中间操作。

## 3. 必做练习
**练习 1：用 with 写和读** — 输出 `坚持就是胜利`；验收：用 with 写 note.txt 再用 with 读出来打印，代码里不能出现 close()。

**练习 2：用 with 追加** — 读出内容 `第一行第二行`；验收：with+"w" 写第一行，with+"a" 追加第二行，最后读出验证。

## 4. 挑战练习（可选）
用 with 把列表 `["苹果","香蕉","橙子"]` 写进文件每个词一行（提示 `\n`），再读出来打印看是不是三行。

## 5. 自查清单
- [ ] 我知道 with 会自动关闭文件
- [ ] 我知道 `as f` 是给文件起名字
- [ ] 我知道操作写在 with 的缩进里
- [ ] 我能说清 with 比手动 close() 好在哪
- [ ] 练习 2 我能用 with 实现追加

## 6. 三级提示
<details><summary>一级：方向</summary>练习 1、2 就是把 open/close 换成 with 写法，模式不变。</details>
<details><summary>二级：定位</summary>`with open(...) as f:` 后缩进写 f.write 或 f.read。追加仍用 `"a"`。</details>
<details><summary>三级：关键语法</summary>`with open("文件","模式",encoding="utf-8") as f:` 换行缩进写操作，缩进结束自动关闭。</details>

## 7. 一句话总结
with 语句是干什么的？它比手动 close() 好在哪里？
