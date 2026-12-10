def js(a,op,b):
    if op=='+':
        return a+b
    elif op=='*':
        return a*b
    elif op=='/':
        if b==0:
            return '除数不能为0'
        return a/b
    elif op=='-':
        return a-b
while True: 
    op=input("请输入运算符:+、-、*、|、或q退出:")
    if op=='q':
        break
    try:
        a=int(input("请输入第一个数字"))    
        b=int(input("请输入第二个数字"))
    except:
        print('请输入整数')
        continue
    res = js(a, op, b)
    print(f"{a} {op} {b} = {res}")
    # break