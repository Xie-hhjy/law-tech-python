def calculate_litigation_fee(amount):
    """
    计算财产案件诉讼受理费（依据《诉讼费用交纳办法》）
    参数 amount: 诉讼请求金额（单位：元）
    返回: 应缴纳费用（单位：元）
    """
    if amount <= 10000:
        return 50
    elif amount <= 100000:
        return amount * 0.025 - 200
    elif amount <= 200000:
        return amount * 0.02 + 300
    elif amount <= 500000:
        return amount * 0.015 + 1300
    elif amount <= 1000000:
        return amount * 0.01 + 3800
    elif amount <= 2000000:
        return amount * 0.009 + 4800
    elif amount <= 5000000:
        return amount * 0.008 + 6800
    elif amount <= 10000000:
        return amount * 0.007 + 11800
    elif amount <= 20000000:
        return amount * 0.006 + 21800
    else:
        return amount * 0.005 + 41800


print("====== 诉讼费计算器（财产案件） ======")
while True:
    try:
            money = float(input("请输入诉讼请求金额（元）："))
    
            if money < 0:
                    print("金额不能为负数，请重新运行！")
            else:
                    fee = calculate_litigation_fee(money)
                    print(f"应缴纳受理费：{fee:.2f} 元")
                    print(f"（简易程序减半：{fee/2:.2f} 元）")

    except ValueError:
            print("输入错误！请确保输入的是纯数字。")
    again = input("是否继续计算？(输入y继续,按回车或输入n退出):")
    if again.lower()!= "y":
         print("感谢使用，再见！")
         break      
