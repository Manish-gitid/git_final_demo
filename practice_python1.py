total= 0
highest=0
count=0
sales=[1200,450,3000,800]
for sale in sales:
    total += sale
    if sale > highest:
        highest = sale
    if sale >1000:
        count=count + 1

print(f'Total sales:  {total}')
print(f'Highest sale:  {highest}')
print(f'sales above 1000: {count}')
