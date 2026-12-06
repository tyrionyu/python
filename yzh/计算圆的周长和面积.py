# 这是一个计算圆的周长和面积的程序
try:
    r=int(input('半径等于多少:'))
    if r>0:
        pi=3.14
        s=pi*r**2
        print('圆的面积等于=',s)
        c=2*pi*r
        print('圆的周长等于=',c)
    else:
        print('请输入正数')
except ValueError:
    print('你输入的不对')