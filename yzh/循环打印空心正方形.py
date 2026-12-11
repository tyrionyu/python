n = int(input("请输入边长: "))

for i in range(n):                 # 外循环：第 i 行
    for j in range(n):             # 内循环：第 j 列
        if i == 0 or i == n - 1 or j == 0 or j == n - 1:
            print("*", end="")
        else:
            print(" ", end="")
    print()