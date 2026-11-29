# sg=['a','b','c','d']
# print(sg[0],sg[3],len(sg))
cj=[99,99,98,97]
print(cj[0]+cj[1]+cj[2]+cj[3])
print((cj[0]+cj[1]+cj[2]+cj[3])/len(cj))
if cj[0]>cj[1] and cj[0]>cj[2] and cj[0]>cj[3]:
    max=cj[0]
elif cj[1]>cj[0] and cj[1]>cj[2] and cj[1]>cj[3]:
    max=cj[1]
elif cj[2]>cj[0] and cj[2]>cj[1] and cj[2]>cj[3]:
    max=cj[2]
elif cj[3]>cj[0] and cj[3]>cj[1] and cj[3]>cj[2]:
    max=cj[3]

if cj[0]<cj[1] and cj[0]<cj[2] and cj[0]<cj[3]:
    min=cj[0]
elif cj[1]<cj[0] and cj[1]<cj[2] and cj[1]<cj[3]:
    min=cj[1]
elif cj[2]<cj[0] and cj[2]<cj[1] and cj[2]<cj[3]:
    min=cj[2]
elif cj[3]<cj[0] and cj[3]<cj[1] and cj[3]<cj[2]:
    min=cj[3]
print(f"最高分：{max},最低分是{min}")