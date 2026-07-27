"""
Task 8: Develop a Net-Salary Calculator Program
File: task8_net_salary_calculator.py
"""


def calculate_paye(gross_pay):
    """Calculates PAYE tax percentage based on gross pay brackets."""
    if gross_pay > 80000:
        return gross_pay * 0.06
    elif gross_pay > 50000:
        return gross_pay * 0.05
    elif gross_pay > 20000:
        return gross_pay * 0.04
    else:
        return 0.0


def main():
    print("==========================================")
    print("      NET SALARY CALCULATOR SYSTEM        ")
    print("==========================================")

    # a. Capture employee details
    payroll_no = input("Enter Payroll Number: ")
    name = input("Enter Employee Name: ")
    gender = input("Enter Gender: ")
    department = input("Enter Department: ")
    basic_salary = float(input("Enter Basic Salary (Ksh): "))

    # Fixed allowances
    house_allowance = 6500.0
    medical_allowance = 5500.0

    # b. Calculate Gross Pay
    gross_pay = basic_salary + house_allowance + medical_allowance

    # c & d. Calculate Deductions
    paye = calculate_paye(gross_pay)
    nhif = gross_pay * 0.02         # 2% of gross pay
    nssf = basic_salary * 0.03      # 3% of basic salary

    # e. Compute Total Deductions and Net Pay
    total_deductions = paye + nhif + nssf
    net_pay = gross_pay - total_deductions

    # f. Display Formatted Output
    print("\n" + "=" * 45)
    print("            EMPLOYEE PAYSLIP               ")
    print("=" * 45)
    print(f"Payroll No:     {payroll_no}")
    print(f"Name:           {name}")
    print(f"Gender:         {gender}")
    print(f"Department:     {department}")
    print("-" * 45)
    print(f"Basic Salary:     Ksh {basic_salary:10.2f}")
    print(f"House Allowance:  Ksh {house_allowance:10.2f}")
    print(f"Medical Allowance:Ksh {medical_allowance:10.2f}")
    print(f"GROSS PAY:        Ksh {gross_pay:10.2f}")
    print("-" * 45)
    print("DEDUCTIONS:")
    print(f"  PAYE Tax:       Ksh {paye:10.2f}")
    print(f"  NHIF (2%):      Ksh {nhif:10.2f}")
    print(f"  NSSF (3%):      Ksh {nssf:10.2f}")
    print(f"TOTAL DEDUCTIONS: Ksh {total_deductions:10.2f}")
    print("=" * 45)
    print(f"NET PAY:          Ksh {net_pay:10.2f}")
    print("=" * 45)


if __name__ == "__main__":
    main()