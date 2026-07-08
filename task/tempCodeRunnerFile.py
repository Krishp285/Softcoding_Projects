basic = float(input("Enter the basic salary: "))
hra = float(input("Enter the HRA: "))
bonus = float(input("Enter the bonus: "))

def calculate_salary(basic, hra, bonus):
    total_salary = basic + hra + bonus
    print("Total Salary: ", total_salary)

calculate_salary(basic, hra, bonus) 