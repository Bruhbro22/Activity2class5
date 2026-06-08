sale_amount=float(input("How much you sale your product?: "))
actual_amount=float(input("How much amount you buy your product?: "))
if (sale_amount>actual_amount):
    profit=sale_amount-actual_amount
    print("My profit is",profit)
else:
    print("No profit/loss")