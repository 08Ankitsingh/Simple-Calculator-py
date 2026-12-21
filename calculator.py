a = int(input("Enter a number:"))
b = int(input("Enter another number:"))
op = input("Enter operator (+ ,-,*,**,/,%):")

if op == '+':
    print(a + b)
elif op == '-':
    print(a - b)    
elif op == '*':
    print(a * b)    
elif op == '/':
    print(a / b)
elif op == '**':
    print(a ** b)
elif op == '%':
    print(a % b)
else:
    print("Enter a valid operator ")    
    
