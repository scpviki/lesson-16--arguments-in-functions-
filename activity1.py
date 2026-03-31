def total_amount(Bill_amount,tip):
    total=Bill_amount*(1+0.01*tip)
    total=round(total,2)
    print(f"you have to pay{total}")
total_amount(150,20)