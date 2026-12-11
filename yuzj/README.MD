## 目录结构

python-practice/
├── README.md                  # 本文件：目录索引
├── 01_basics/                 # 变量、字符串、运算符、输入输出、类型转换、流程控制（134 个）
├── 02_data_structures/        # 列表、字典、集合、元组、切片、推导式（50 个）
├── 03_functions/              # 函数、参数、lambda、递归、作用域（21 个）
├── 04_oop/                    # 类与对象、继承、多态、私有变量、构造方法（7 个）
├── 05_files_io/               # 文件读写、异常处理 try/except（4 个）
├── 06_modules/                # import、标准库练习（6 个）
├── mini_projects/             # 算法题与综合项目，按主题分子文件夹
│   ├── algo_basic/            # 洛谷基础算法题（15 个）
│   ├── math_problems/         # 数学算法题：水仙花、斐波那契、百鸡百钱等（8 个）
│   ├── shizhan/               # 综合实战应用：计算器、猜数字、模拟查询等（23 个）
│   └── ks/                    # 考试练习题（9 个）
├── notes/                     # 笔记、易错点总结（md 文件，13 个）
└── temp/                      # 临时试验代码，可随时清空（2 个）


## 各目录内容说明

| 目录 | 练习内容 |
|------|----------|
| 01_basics | 变量、常量、数据类型（整型/浮点/复数/布尔）、字符串操作、运算符、输入输出、类型转换、if/for/while 流程控制 |
| 02_data_structures | 列表、字典、集合、元组的增删改查、切片、列表推导式、字典合并、元组拆包 |
| 03_functions | 函数定义、默认参数、可变参数、lambda、递归、作用域、返回值 |
| 04_oop | 类定义、对象创建、构造方法、私有变量、继承、多态 |
| 05_files_io | 文件读写（open）、文件路径处理、异常处理（try/except） |
| 06_modules | import 模块、from...import、标准库（random/math/this/collections） |
| mini_projects/algo_basic | 洛谷 OJ 基础题（B2024 输出浮点数、B2028 反向输出等） |
| mini_projects/math_problems | 数学算法题（水仙花数、斐波那契、素数、完数、百鸡百钱、猴子吃桃、回文数） |
| mini_projects/shizhan | 综合实战（计算器、用户登录、猜数字、圆面积、温度换算、10086 模拟、九九乘法表等） |
| mini_projects/ks | 考试练习题（ks01/ks02/ks03 系列） |


## 文件开头模板

```python
"""
练习：列表推导式筛选
知识点：list comprehension、条件过滤
运行：python 01_list_comprehension.py
"""

nums = [3, 8, 5, 10, 7, 2]
print([x for x in nums if x > 6])
```
