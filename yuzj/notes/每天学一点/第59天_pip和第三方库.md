# 第 59 天：pip 和第三方库 —— 站在巨人的肩膀上

> 每天 30-45 分钟 · 一次只推 1 个新知识点 · 练习区不含答案

## 1. 昨日回顾
字典推导式和列表推导式有什么异同？怎么生成「键: 值」？

## 2. 今日知识点
Python 自带的是「内置模块」（random、math）。网上还有海量**第三方库**，用 **pip** 安装。

⚠️ pip 是**命令行工具**，在终端/命令提示符里运行，**不是**写在 .py 文件里的 Python 代码。

**安装**（命令行）：
```
pip install requests
```

**使用**（Python 代码）：
```python
import requests

r = requests.get("https://www.baidu.com")
print(r.status_code)
```

联网且已安装时输出 `200`。

- `pip install 库名` —— 从网上下载并安装；
- `import requests` —— 像内置模块一样导入；
- `requests.get(网址)` —— 请求网页，status_code 是状态码（200 表示成功）。

> 术语卡：**第三方库** = 别人写好、需 pip 安装的库；**pip** = Python 的包管理工具，负责安装库。

## 3. 必做练习
**练习 1：安装一个库** — 命令行运行 `pip install requests`；输出看到 `Successfully installed`；验收：安装成功无红色报错。

**练习 2：导入并使用** — `import requests`，用 `requests.get()` 请求一个网址并打印状态码；验收：状态码如 200（需联网）。

## 4. 挑战练习（可选）
安装并使用 pyecharts 或 pillow 任意一个库，查官方文档跑通一个最简单示例。提示：学会「查文档」是自学的核心能力。

## 5. 自查清单
- [ ] 我知道 pip 是命令行工具，不是 Python 代码
- [ ] 我知道 `pip install 库名` 是安装
- [ ] 我知道安装后用 import 导入
- [ ] 我能区分「内置模块」和「第三方库」
- [ ] 我知道查官方文档很重要

## 6. 三级提示
<details><summary>一级：方向</summary>练习 1 在命令行操作，练习 2 在 Python 代码里，先装后用。</details>
<details><summary>二级：定位</summary>pip 报错时试试 `pip3 install` 或 `python -m pip install`。</details>
<details><summary>三级：关键语法</summary>命令行 `pip install 库名`；代码里 `import 库名` 后按该库文档调用。</details>

## 7. 一句话总结
pip 是干什么的？第三方库和内置模块有什么区别？
