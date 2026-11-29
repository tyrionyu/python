zqmm='0000'
for mm in range(5):
    srmm=input('请输入密码:')
    if srmm==zqmm:
        print('密码正确,已进入账户')
        break
    elif srmm!=zqmm and mm<4:
        print(f'密码错误，请重新输入,还有{4-mm}次机会')
    else:
        print('我的账户密码错误多次，已被锁定')