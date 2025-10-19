print('Welcome to calculator!')
import operator
ops = {
    '+': operator.add,
    '*': operator.mul,
    '-': operator.sub,
    '/': operator.truediv
}

input_number = input('Input: ').split()
while input_number:
    if len(input_number) != 3:
        print("Enter a valid combination: 'number operator number'")
    else:
        a, oper, b = input_number
        try:
            a = float(a)
            b = float(b)
            if oper in ops:
                result = ops[oper](a, b)
                print(f'Result: {result}')
            else:
                print('Unsupported operator')
        except ValueError:
            print('Error: Invalid number input')
        except ZeroDivisionError:
            print('Error: Cannot divide by zero')
    input_number = input('Input: ').split()
print('Thanks for using the calculator!')