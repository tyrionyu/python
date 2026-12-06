while True:
    sz1 = int(input("请输入第一个数字："))
    ysf = input("请输入运算符:+ - * /，输入q退出：")
    if ysf == 'q':
        break
    sz2 = int(input("请输入第二个数字："))

    if ysf == '+':
        print(sz1 + sz2)
    elif ysf == '-':
        print(sz1 - sz2)
    elif ysf == '*':
        print(sz1 * sz2)
    elif ysf == '/':
        if sz2 == 0:
            print('除数不能为0')
        else:
            print(sz1 / sz2)
    else:
        print("运算符输入错误")
