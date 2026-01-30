stock=input("Enter the stock name:").upper()
quantity=int(input("Enter the quantity of stock"))
buy_prize=int(input("Enter the buy prize"))
current_prize={"AAPL":180,"TSLA":250}
investment=buy_prize*quantity
current_value=current_prize[stock]*quantity
profit_loss=current_value-investment

f=open("portfolio.txt","w")
f.write(f"investment is:{investment}\n")
f.write(f"current_value is:{current_value}\n")
f.write(f"profit_loss is:{profit_loss}\n")
f.close()
print("Data is saved successfully!")

