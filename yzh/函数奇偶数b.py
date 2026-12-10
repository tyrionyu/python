def f(j):
    if j%2==0:
        return f'你输入的数字{j}是偶数'
    else:
        return f'你输出的数字{j}是奇数'  
print(f())