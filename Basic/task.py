number1 = int(input("Enter the first number: "))
number2 = int(input("Enter the second number: "))
number3 = int(input("Enter the third number: "))
if number1 > number2 and number1 > number3:
    print("The first number is the largest.",number1)
elif number2 > number1 and number2 > number3:
    print("The second number is the largest.",number2)
else:
    print("The third number is the largest.",number3)


number1 = input("Enter the first number: ")
number2 = input("Enter the second number: ")
number3 = input("Enter the third number: ")

print(float(number1))
print(float(number2))
print(float(number3))


marks = int(input("Enter your marks: "))
if marks >= 90:
    print("Grade: A")
elif marks >= 75 and marks <90:
    print("Grade: B")
elif marks >=50 and marks <75:
    print("Grade: C")   
else:
    print("better luck next time")

count = 0
value = input("enter a string: ")
for i in value:
    if i in 'aeiou':
        count +=1
print("the number of vowels in the string is: ",count)


month_name = input("Enter the month name: ")

match month_name:
    case "February":
        print("28")
    case "April" | "June" | "September" | "November":
        print("30")
    case "January" | "March" | "May" | "July" | "August" | "October" | "December":
        print("31")
    case _:
        print("Invalid month name.")


number = input("Enter a number: ")
try:
    int(number)
    print("The number is valid.")
except ValueError:
    print("Invalid input. Please enter a valid integer.")

basic = float(input("Enter the basic salary: "))
hra = float(input("Enter the HRA: "))
bonus = float(input("Enter the bonus: "))

def calculate_salary(basic, hra, bonus):
    total_salary = basic + hra + bonus
    print("Total Salary: ", total_salary)

calculate_salary(basic, hra, bonus) 


def calculate_bonus(salary, experience):
    if experience>=10:
        return (20*salary)/100
    elif experience>=5 and experience<10:
        return (10*salary)/100
    elif experience<5:
        return (5*salary)/100
    
salary = float(input("Enter the salary: "))
experience = int(input("Enter the years of experience: "))
calculated_bonus = calculate_bonus(salary, experience)
print("Calculated Bonus: ", calculated_bonus)





def calculate_result(mark1, mark2, mark3):
    try:
        mark1 >=0 and marks <=100
        mark2 >=0 and marks <=100
        mark3 >=0 and marks <=100
        average = (mark1 + mark2 + mark3) / 3
        if average >= 75:
            return "Distinction"
        elif average >= 60 and average < 75: 
            return "First Class"
        elif average >= 40 and average < 60:
            return "Second Class"
        else:
            return "Fail"
    except ValueError:
        print("Invalid input. Please enter valid marks between 0 and 100.")
        return
    
mark1 = float(input("Enter the marks for subject 1: "))
mark2 = float(input("Enter the marks for subject 2: "))
mark3 = float(input("Enter the marks for subject 3: "))
print("Result: ", calculate_result(mark1, mark2, mark3))

