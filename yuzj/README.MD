## 目录结构

python-practice/
├── README.md               # 索引：每个目录练什么
├── 01_basics/              # 变量、字符串、运算符
│   ├── 01_string_upper.py
│   └── 02_type_convert.py
├── 02_data_structures/     # 列表、字典、集合
│   ├── 01_list_comprehension.py
│   └── 02_dict_loop.py
├── 03_functions/           # 函数、参数、lambda
├── 04_oop/                 # 类与对象
├── 05_files_io/            # 文件读写、异常处理
├── 06_modules/             # 模块、标准库练习
├── mini_projects/          # 小项目单独成文件夹
│   └── todo_cli/
│       ├── main.py
│       └── README.md
├── scratch/                # 临时试验代码，可随时清空
└── notes/                  # 笔记、易错点总结（md 文件）


## 文件开头模板


"""

练习：列表推导式筛选

知识点：list comprehension、条件过滤

运行：python 01_list_comprehension.py

"""

nums = [3, 8, 5, 10, 7, 2]

print([x for x in nums if x > 6])

