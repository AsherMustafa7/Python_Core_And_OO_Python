# T01-P02 – Employee Payslip Generator

## 1. Problem Overview

An HR payroll system needs to generate employee payslips by calculating gross salary, provident fund (PF) deductions, and net pay.

The program accepts the employee's name, basic salary, HRA percentage, and PF percentage, then calculates and displays the payslip.

**Difficulty:** Easy

## 2. Input Details

| Input | Description |
|---|---|
| Employee Name | Name of the employee |
| Basic Salary | Employee's basic salary |
| HRA Percentage | House Rent Allowance percentage |
| PF Percentage | Provident Fund deduction percentage |

## 3. Calculation Logic

**HRA Amount**

HRA = Basic Salary × HRA Percentage / 100

**Gross Salary**

Gross Salary = Basic Salary + HRA

**PF Deduction**

PF = Basic Salary × PF Percentage / 100

PF is calculated on the basic salary only, not on the gross salary.

**Net Pay**

Net Pay = Gross Salary − PF Deduction

## 4. Python Concepts Covered

- Variables and assignment
- Dynamic typing
- String input using `input()`
- Type conversion using `int()` and `float()`
- Arithmetic operators
- Percentage calculations
- Floating-point arithmetic
- F-strings
- Decimal formatting using `.2f`

## 5. Sample Execution

**Input:**

```text
Enter employee name: Asha
Enter basic salary: 50000
Enter HRA percentage: 40
Enter PF percentage: 12
```

**Output:**

```text
Employee Name: Asha
Gross Salary: 70000.00
PF Deduction: 6000.00
Net Pay: 64000.00
```

## 6. Calculation Breakdown

Given:

- Basic Salary = ₹50,000
- HRA = 40%
- PF = 12%

HRA = 50,000 × 40 / 100 = ₹20,000

Gross Salary = 50,000 + 20,000 = ₹70,000

PF Deduction = 50,000 × 12 / 100 = ₹6,000

Net Pay = 70,000 − 6,000 = ₹64,000

## 7. How to Run

From the repository root:

```powershell
uv run python features/t01-python-syntax-dynamic-typing-type-hints/t01-p02-employee-payslip-generator/employee_payslip.py
```

## 8. Industry Relevance

Payroll systems use arithmetic calculations to determine employee earnings and deductions. This exercise demonstrates how business rules can be translated into simple Python programs.