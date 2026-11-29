gwc=[]
n=int(input('您要几件商品:'))
for i in range(n):

    wp=input(f'请输入第{i+1}件商品是：')

    gwc.append(wp)

print('你的商品是',gwc,'您一共买了',len(gwc),'件商品品')