# Problem 1.1 – Electricity Bill by Tariff Slabs

## 1. Problem Statement

A household consumes electricity every month. The electricity board calculates the bill using a slab-based tariff system.

The objective is to develop a Python program that accepts the number of electricity units consumed and calculates the total payable bill based on the applicable tariff slabs.

### Tariff Structure

| Consumption Slab | Rate |
|---|---:|
| First 100 units | Free |
| Next 100 units (101–200) | ₹2.50 per unit |
| Above 200 units | ₹4.00 per unit |
| Fixed monthly charge | ₹50.00 |

The program must also reject negative electricity consumption.

---

## 2. Understanding the Billing Logic

Before implementing the program, we first calculated the bill manually.

Consider a household that consumes **250 units**.

### Step 1 – First 100 Units

The first 100 units are free.

```text
100 × 0 = ₹0
```

### Step 2 – Next 100 Units

Units from 101 to 200 are charged at ₹2.50 per unit.

```text
100 × 2.50 = ₹250
```

### Step 3 – Remaining Units

The household consumed 250 units, so the remaining consumption is:

```text
250 - 200 = 50 units
```

These units are charged at ₹4.00 per unit.

```text
50 × 4.00 = ₹200
```

### Step 4 – Calculate Energy Charge

```text
Energy Charge = 0 + 250 + 200
              = ₹450
```

### Step 5 – Add Fixed Monthly Charge

```text
Total Payable = Energy Charge + Fixed Charge
              = 450 + 50
              = ₹500
```

### Expected Bill

| Description | Amount |
|---|---:|
| Units consumed | 250 |
| Energy charge | ₹450.00 |
| Fixed charge | ₹50.00 |
| **Total payable** | **₹500.00** |

---

## 3. Understanding the Conditional Logic

The billing calculation depends on which consumption slab the household falls into.

We can represent the logic using three conditions:

| Condition | Calculation |
|---|---|
| `units <= 100` | No energy charge |
| `units <= 200` | `(units - 100) * 2.50` |
| `units > 200` | `(100 * 2.50) + ((units - 200) * 4.00)` |

The conditions must be checked in order.

For consumption above 200 units, we must include the charge for the entire second slab as well as the remaining units.

For example, at 250 units:

```python
energy_charge = (100 * 2.50) + ((250 - 200) * 4.00)
```

This gives:

```text
250 + 200 = ₹450
```

### Why do we use nested conditionals?

We also need to reject negative consumption.

The outer conditional handles input validation:

```python
if units < 0:
    print("Invalid units consumed")
```

The inner conditional calculates the bill only when the input is valid.

This structure is called **nested conditional logic**.

---

## 4. Python Concepts Learned

### 4.1 Reading Input Using `input()`

In Java, we commonly use `Scanner` to read input from the console.

```java
Scanner scanner = new Scanner(System.in);
int units = scanner.nextInt();
```

In Python, we use the built-in `input()` function.

```python
units = input("Units consumed: ")
```

However, there is an important difference.

**Python's `input()` always returns a string (`str`).**

For example, when the user enters:

```text
250
```

Python initially receives:

```python
"250"
```

It does not automatically become an integer.

### 4.2 Type Conversion Using `int()`

We use `int()` to convert the string into an integer.

```python
units = int(input("Units consumed: "))
```

The execution happens in two stages:

1. `input()` reads the user's input as a string.
2. `int()` converts that string into an integer.

The resulting integer is assigned to `units`.

### Java Comparison

| Java | Python |
|---|---|
| `Scanner` | `input()` |
| `nextInt()` | `int(input())` |
| `nextDouble()` | `float(input())` |

---

## 5. Complete Implementation

**File:** `electricity_bill.py`

**Location:**

```text
features/
└── t01-python-syntax-dynamic-typing-type-hints/
    └── t01-p01-electricity-bill-by-tariff-slabs/
        └── electricity_bill.py
```

### Source Code

```python
units = int(input("Units consumed: "))

if units < 0:
    print("Invalid units consumed")

else:
    if units <= 100:
        energy_charge = 0.0

    elif units <= 200:
        energy_charge = (units - 100) * 2.50

    else:
        energy_charge = (100 * 2.50) + ((units - 200) * 4.00)

    fixed_charge = 50.00
    total_payable = energy_charge + fixed_charge

    print(f"Units: {units}")
    print(f"Energy charge: {energy_charge:.2f}")
    print(f"Fixed charge: {fixed_charge:.2f}")
    print(f"Total payable: {total_payable:.2f}")
```

---

## 6. Understanding the Implementation

### 6.1 Input and Type Conversion

```python
units = int(input("Units consumed: "))
```

Reads the number of units and converts the input into an integer.

### 6.2 Input Validation

```python
if units < 0:
    print("Invalid units consumed")
```

Electricity consumption cannot be negative in this problem.

If the input is negative, the program displays an error message and skips the billing calculation.

### 6.3 First Slab

```python
if units <= 100:
    energy_charge = 0.0
```

The first 100 units are free.

We initialize the energy charge with `0.0` rather than `0`.

This is useful because the other tariff calculations produce floating-point values.

It also avoids an inconsistent inferred type when using Mypy.

### 6.4 Second Slab

```python
elif units <= 200:
    energy_charge = (units - 100) * 2.50
```

When consumption is greater than 100 but does not exceed 200, only the units exceeding the first 100 are charged.

For 150 units:

```text
Chargeable units = 150 - 100
                 = 50

Energy charge = 50 × 2.50
              = ₹125
```

### 6.5 Third Slab

```python
else:
    energy_charge = (100 * 2.50) + ((units - 200) * 4.00)
```

When consumption exceeds 200 units, the calculation includes:

- The full second slab of 100 units at ₹2.50.
- The remaining units above 200 at ₹4.00.

For 250 units:

```text
Energy charge = (100 × 2.50) + (50 × 4.00)
              = 250 + 200
              = ₹450
```

### 6.6 Fixed Charge and Total Payable

```python
fixed_charge = 50.00
total_payable = energy_charge + fixed_charge
```

The fixed monthly charge is added regardless of the energy consumption, provided the input is valid.

### 6.7 Formatted Output Using f-Strings

```python
print(f"Energy charge: {energy_charge:.2f}")
```

We use an f-string to insert variable values into a string.

The formatting expression `.2f` ensures that the value is displayed with exactly two digits after the decimal point.

For example:

```python
energy_charge = 450

print(f"{energy_charge:.2f}")
```

Output:

```text
450.00
```

This is useful when displaying monetary values.

---

## 7. Running the Program

From the repository root, execute:

```powershell
uv run python features/t01-python-syntax-dynamic-typing-type-hints/t01-p01-electricity-bill-by-tariff-slabs/electricity_bill.py
```

### Sample Input

```text
Units consumed: 250
```

### Expected Output

```text
Units: 250
Energy charge: 450.00
Fixed charge: 50.00
Total payable: 500.00
```

---

## 8. Important Limitation

The current implementation handles negative electricity consumption.

However, it does not handle non-numeric input.

For example, if the user enters:

```text
abc
```

The following statement:

```python
units = int(input("Units consumed: "))
```

raises a `ValueError`, because `"abc"` cannot be converted into an integer.

We have not implemented exception handling for this scenario yet.

The original requirement specifically asks us to reject negative consumption, which is already implemented.

Handling non-numeric input is an additional robustness improvement that can be explored separately.

---

## 9. Development Tools – Ruff and Mypy

During this problem, we also explored two important Python development tools: **Ruff** and **Mypy**.

They help improve code quality and detect certain programming mistakes before deployment.

### 9.1 What Is Linting?

Linting is the process of analysing source code to identify potential problems, suspicious patterns and violations of coding standards.

Consider:

```python
name = "Asher"

print(name)

unused_variable = 100
```

The program can execute successfully, but `unused_variable` is never used.

A linter can identify such issues without executing the program.

### 9.2 Ruff

Ruff is a fast Python linter and formatter developed by Astral.

It can identify issues such as:

- Unused imports.
- Unused variables in applicable contexts.
- Undefined names.
- Code-style violations.
- Suspicious constructs and potential programming mistakes.

Ruff organises its rules into different categories.

| Rule Family | Purpose |
|---|---|
| `F` | Pyflakes rules, including unused imports and undefined names |
| `E` | pycodestyle errors |
| `W` | pycodestyle warnings |
| `B` | flake8-bugbear rules for potential bugs and design problems |

#### Understanding the Ruff Command

```powershell
uv run ruff check .
```

| Part | Meaning |
|---|---|
| `uv` | Python project and environment manager |
| `run` | Executes a command inside the project's environment |
| `ruff` | Runs the Ruff executable |
| `check` | Performs linting checks |
| `.` | Targets the current directory |

The dot means Ruff checks the current repository rather than just one particular Python file.

#### Automatically Fixing Supported Issues

```powershell
uv run ruff check --fix .
```

Ruff can automatically fix certain violations.

However, automatic fixes can modify source code, so the changes should be reviewed before committing.

#### Ruff Formatter

Ruff also provides a code formatter.

Consider:

```python
def calculate(a, b, c):
    result = a + b + c
    return result
```

After formatting:

```python
def calculate(a, b, c):
    result = a + b + c
    return result
```

Run:

```powershell
uv run ruff format .
```

The important distinction:

| Command | Responsibility |
|---|---|
| `ruff check .` | Finds code-quality problems |
| `ruff check --fix .` | Automatically fixes supported lint violations |
| `ruff format .` | Formats Python source code |

Linting and formatting are related, but they are not the same thing.

### 9.3 Mypy

Mypy is a static type checker for Python.

To understand why it is useful, we first need to understand Python's dynamic typing.

#### Python Is Dynamically Typed

Consider:

```python
value = 100

value = "Hello"

value = 45.5
```

All three assignments are valid Python.

The type belongs to the object, and a variable name can be reassigned to refer to objects of different types.

Java behaves differently:

```java
int value = 100;

value = "Hello"; // Compilation error
```

Java's static type system prevents assigning a `String` to an `int` variable.

Python does not impose that same restriction.

#### A Problem Dynamic Typing Can Create

Imagine an employee payroll application.

```python
def calculate_salary(basic_salary, bonus):
    return basic_salary + bonus
```

Consider:

```python
print(calculate_salary(50000, 5000))
print(calculate_salary("50000", 5000))
```

The first call returns:

```text
55000
```

The second raises a `TypeError` because Python cannot add a string and an integer.

The function does not communicate what types it expects.

This is where type hints become useful.

#### Introducing Type Hints

```python
def calculate_salary(basic_salary: float, bonus: float) -> float:
    return basic_salary + bonus
```

Understanding the syntax:

| Annotation | Meaning |
|---|---|
| `basic_salary: float` | Expected parameter type is `float` |
| `bonus: float` | Expected parameter type is `float` |
| `-> float` | Expected return type is `float` |

These are called type annotations.

An important distinction is that ordinary Python type hints are not enforced automatically at runtime.

Even with annotations, Python can still execute a call with an incompatible argument and encounter a runtime error.

#### How Mypy Helps

Mypy analyses Python source code and checks whether types used in the program are compatible with declared or inferred types.

Consider:

```python
def calculate_salary(basic_salary: float, bonus: float) -> float:
    return basic_salary + bonus


salary = calculate_salary("50000", 5000.0)
```

Mypy can identify that the first argument is a string when the function expects a float.

It can report this problem before the program is executed.

### 9.4 Understanding the Mypy Error We Encountered

During the electricity bill implementation, we encountered:

```text
Incompatible types in assignment
(expression has type "float", variable has type "int")
```

The original code contained:

```python
if units <= 100:
    energy_charge = 0
```

Mypy inferred `energy_charge` as an integer.

Later, the program assigned a floating-point result:

```python
elif units <= 200:
    energy_charge = (units - 100) * 2.50
```

Mypy detected that the assignments were inconsistent with its inferred type.

We corrected the initialization:

```python
energy_charge = 0.0
```

Now the variable is consistently treated as a floating-point value.

This was a practical example of how static type checking can help even in a small Python program.

---

## 10. Understanding Project Configuration

We configured Ruff and Mypy in the repository's root `pyproject.toml`.

### Development Dependencies

```toml
[dependency-groups]
dev = [
    "ruff",
    "mypy",
]
```

These are development-only dependencies.

They provide the tools required for code-quality checks without making them application runtime dependencies.

### Ruff Configuration

```toml
[tool.ruff]
line-length = 88
target-version = "py313"
```

| Setting | Purpose |
|---|---|
| `line-length = 88` | Configures Ruff's line-length limit |
| `target-version = "py313"` | Configures Ruff for Python 3.13 |

### Mypy Configuration

```toml
[tool.mypy]
python_version = "3.13"
strict = true
```

| Setting | Purpose |
|---|---|
| `python_version = "3.13"` | Tells Mypy which Python version to analyse against |
| `strict = true` | Enables a collection of stricter type-checking rules |

Strict mode makes Mypy more demanding about annotations and other type-related rules.

However, it does not mean Mypy can prove that an entire application is free of bugs.

Since we use `uv`, these tools are installed in the project's environment rather than requiring global installation on Windows.

---

## 11. Ruff vs Mypy vs Python Interpreter

This is an important distinction.

| Capability | Python Interpreter | Ruff | Mypy |
|---|---|---|---|
| Executes program | Yes | No | No |
| Checks syntax | Yes | Some related checks | Parses source |
| Detects unused imports | No | Yes | Some checks may overlap |
| Checks formatting | No | Yes, through `ruff format` | No |
| Checks type compatibility | Runtime behaviour | Limited rule-based checks | Yes |
| Checks type hints | No general enforcement | Some annotation-related rules | Yes |

Neither Ruff nor Mypy proves that the business logic is correct.

For example, the electricity bill program could pass both tools but still calculate an incorrect bill if we accidentally used ₹3.00 instead of ₹2.50.

That is why expected outputs and boundary cases must also be verified.

---

## 12. Repository Development Workflow

For this Python repository, the development workflow introduced during this problem is:

1. **Understand the problem:** Study the requirements, business rules and logic.
2. **Implement the solution:** Write the Python program and understand each part.
3. **Execute the program:**

   ```powershell
   uv run python path/to/file.py
   ```

4. **Format using Ruff:**

   ```powershell
   uv run ruff format .
   ```

5. **Run Ruff linting:**

   ```powershell
   uv run ruff check .
   ```

6. **Run Mypy:**

   ```powershell
   uv run mypy .
   ```

7. **Document the problem:** Add the problem README and relevant examples.
8. **Commit and push:** Maintain the problem-wise development history on the topic feature branch.

We are not adding `pytest` at this stage because testing will be covered separately in the learning plan.

---

## 13. README and File Encoding Issue

During development, we encountered an encoding issue with the repository's root `README.md`.

The file was saved as UTF-16 Little Endian rather than UTF-8.

The first bytes were:

```text
b'\xff\xfe#\x00 \x00P\x00'
```

The `FF FE` bytes represent the UTF-16 LE byte-order mark (BOM).

When Ruff attempted to read the file, it reported:

```text
error: Failed to read README.md: stream did not contain valid UTF-8
```

This was not a Python implementation issue. It was a text-file encoding issue.

### Resolution

We used Visual Studio Code:

1. Opened `README.md`.
2. Selected the encoding indicator in the bottom-right status bar.
3. Chose **Save with Encoding**.
4. Selected **UTF-8**.
5. Saved the file.

We then verified the encoding using Python:

```powershell
uv run python -c "from pathlib import Path; b = Path('README.md').read_bytes(); print('First bytes:', b[:8]); b.decode('utf-8'); print('Valid UTF-8: Yes')"
```

The conversion resolved the issue.

**Learning:** Keeping repository text files in UTF-8 helps maintain compatibility with development tools, operating systems and GitHub.

---

## 14. Final Development Check Results

After resolving the encoding issue, we ran:

```powershell
uv run ruff format --check .
uv run ruff check .
uv run mypy .
```

The recorded output was:

```text
2 files already formatted
All checks passed!
Success: no issues found in 1 source file
```

We also ran:

```powershell
ruff format .
```

Output:

```text
2 files left unchanged
```

These results confirmed that the recorded formatting, linting and static type checks passed.

---

## 15. Knowledge Check

The following questions were introduced to reinforce the distinction between Python execution, linting and static type checking.

**Question 1. Which tool identifies unused imports and common code-quality problems?**

- Mypy
- Ruff
- uv
- Python interpreter

**Correct answer:** Ruff

**Question 2. Which tool checks whether a function expecting an `int` is receiving a string, based on type information?**

- Ruff formatter
- Mypy
- uv lock
- pip

**Correct answer:** Mypy

**Question 3. If Mypy passes, does that guarantee the program's business logic is correct?**

- Yes, always
- No, it only checks types and related static rules

**Correct answer:** No. Passing Mypy does not guarantee that the business logic is correct.

---

## 16. Key Takeaways

Through this problem, we worked with the following concepts:

- Reading console input using `input()`.
- Converting input strings into integers using `int()`.
- Understanding Python's dynamic typing.
- Using conditional statements: `if`, `elif` and `else`.
- Implementing nested conditional logic.
- Performing slab-based calculations.
- Working with floating-point values for monetary calculations.
- Formatting output using f-strings and `.2f`.
- Understanding Python type annotations.
- Understanding linting and code formatting with Ruff.
- Understanding static type checking with Mypy.
- Configuring development tools through `pyproject.toml`.
- Understanding UTF-8 and UTF-16 LE file encodings.
- Establishing a consistent Python development workflow using `uv`.

**Problem 1.1 – Electricity Bill by Tariff Slabs** introduced the fundamentals of Python input handling, conditional logic, type conversion and development-quality tools through a practical billing scenario.
