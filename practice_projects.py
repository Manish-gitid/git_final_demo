#Electricity Bill Calculation

electricity=(int(input("Enter units: ")))
if electricity <= 100:
    bill=electricity*5
else:
    bill=100*5+(electricity-100)*7
    
print(f"Total bill: ₹{bill}")
