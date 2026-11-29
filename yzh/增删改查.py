czxt=['a',82,'b',94,'c',85]
cz=input('请输入操作指令(A)查询(B)新增(C)删除(D)修改').upper()
if cz=='A':
    name=input('请输入要查询的名字:')
    if name not in czxt:
        print('查无此人')
    else:
        sw=czxt.index(name)
        print(f'{name}的成绩是{czxt[sw+1]}')
elif cz=='B':
    zl=input('请输入要新增的姓名/成绩:')
    czxt.extend(zl.split('/'))
    print('成绩新增完毕')
    print(czxt)
elif cz=='C':
    sc=input('请输入要删除的姓名')
    wz=czxt.index(sc)
    czxt.pop(wz)
    czxt.pop(wz)
    print(czxt)
elif cz=='D':
    name=input('请输入名字:')
    cj=input('请输入分数:')
    wz=czxt.index(name)
    czxt[wz+1]=cj
    print(czxt)