name = str(input("Enter employee name: "))
basic = int(input("Enter basic salary: "))
HRA_percent = float(input("Enter HRA percentage: "))
PF_percent = float(input("Enter PF percentage: "))
Gross_salary = basic + (basic * HRA_percent / 100)
PF_deduction = basic * PF_percent / 100
Net_pay = Gross_salary - PF_deduction

print(f"Employee Name: {name}")
print(f"Gross Salary: {Gross_salary:.2f}")
print(f"PF Deduction: {PF_deduction:.2f}")
print(f"Net Pay: {Net_pay:.2f}")
