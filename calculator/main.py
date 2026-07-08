from calc import add,subtract,multiply,divide,calculate_power,myerror

number1 = int(input("Enter the first number: "))
number2 = int(input("Enter the second number: "))
operator = input("Enter the operator (+, -, *, /): ")

match operator:
    case "+":
        print(add(number1, number2))
    case "-":
        print(subtract(number1, number2))
    case "*":
        print(multiply(number1, number2))
    case "/":
        print(divide(number1, number2))
    case "**":
        base =number1
        exponent = number2
        try:
            result = calculate_power(base, exponent)
            print(result)
        except myerror as e:
            print("Error:", e)