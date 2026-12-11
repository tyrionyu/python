# try:
#     cups=int(input("请输入您要购买的咖啡杯数量："))
#     print(f"您购买的咖啡杯数量为：{cups}杯")
# except ValueError:
#     print("输入无效，请输入一个整数。")

try:
    cups=int(input("请输入您要购买的咖啡杯数量："))
    if cups <= 0:
        print("数量不能为负数，请输入一个非负整数。")  
    else:  
        print(f"您购买的咖啡杯数量为：{cups}杯")
except ValueError:
    print("输入无效，请输入一个整数。")