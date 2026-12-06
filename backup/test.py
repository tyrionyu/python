s=42
for i in range(5):
    a=int(input('数字：'))
    if a==s:
        print('对了')
        break
    elif a<s:
        print('小了')
    elif a>s:
        print('大了')
else:
    print('错了')
    