a=int(input('请输入您要的星星行数:')+1)
# if a!=int:
#     print('你输入的数字不对')
for i in range(1,a):
    print(' '*(a-i),'*'*i,)
