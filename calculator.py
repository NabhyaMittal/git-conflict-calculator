def add(a, b):
    return a + b

def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Cannot divide by zero"
    return a / b


def calculate(a, b, op):
    if op == "+":
        return add(a, b)
    elif op == "-":
        return subtract(a, b)

    elif op == "*":
        return multiply(a, b)

    elif op == "/":
        return divide(a, b)

    else:
        return "Unsupported operation"

if __name__ == "__main__":
    print(calculate(10, 5, "+"))
    print(calculate(10, 5, "*"))
    print(calculate(10, 5, "/"))