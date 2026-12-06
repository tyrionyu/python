# s = " hello "
# print(s.upper().split())

# nums = [1, 2, 3, 4]
# nums.append(5)
# nums[0]=10
# print(nums)

# age=17
# if age>=18:
#     print('成年')
# else:
#     print('未成年')

# n=int(input('请输入数字：'))
# if n==0:
#     print('零')
# elif n>0:
#     print('正数')
# elif n<0:
#     print('负数')

# nums = [3, 8, 5, 12, 7]
# for i in range(len(nums)):
#     if nums[i]>6:
#         print(nums[i])

secret = 42
i = 1
while i <= 5:
    a = int(input('数字'))
    if a > secret:
        print('太大了')
    elif a < secret:
        print('太小了')
    elif a == secret:
        print('恭喜，猜对了！')
        break
    i += 1  # i自增放在while里面，每次猜完次数+1
else:  # 和while对齐！循环正常结束（没break）才执行
    print('机会用完了，答案是 42')

