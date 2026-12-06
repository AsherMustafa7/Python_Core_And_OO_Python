units = int(input("Unit Consumed: "))
if units < 0:
    print("Invalid Input")
elif units <= 100:
    electricity_bill = units * 0.0
elif units <= 200:
    electricity_bill = (100 * 0) + (units - 100) * 2.50
else:
    electricity_bill = (100 * 0) + (100 * 2.50) + ((units - 200) * 4.00)
fixed_charge = 50.00
total_bill = electricity_bill + fixed_charge
print(f"Units Consumed: {units}")
print(f"Energy charge: {electricity_bill:.2f}")
print(f"Fixed charge: {fixed_charge:.2f}")
print(f"Total payable: {total_bill:.2f}")
