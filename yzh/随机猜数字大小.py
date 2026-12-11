import random
i=random.randint(10,101)
for x in range(10):
    a =int(input('数字:'))
    if a > i:
        print('太大了')
    elif a < i:
        print('太小了')
    elif a == i:
        print('恭喜，猜对了！')
        break
else:
    print(f'机会用完了，答案是{i}')

