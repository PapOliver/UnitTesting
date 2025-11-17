def sum(a,b):
    return a + b

def sub(a,b):
    return a - b

def multy(a,b):
    return a * b

def divide(a,b):
    try:
        return a/b
    except ZeroDivisionError:
            return "Error: Division by zero"    
    
    