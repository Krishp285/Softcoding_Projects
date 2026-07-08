class myerror(Exception):
    pass


def add(number1, number2):
    return number1 + number2

def subtract(number1, number2):
    return number1 - number2
    
def multiply(number1, number2):
    return number1 * number2

def divide(number1, number2):
    if number2 == 0:
        return "Error: Division by zero is not allowed."
    return number1 / number2
    
def calculate_power(base, exponent):
    if exponent < 0:
        raise myerror("Exponent must be a non-negative integer.")
    return base ** exponent