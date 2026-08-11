# with passing parameter (with input)
# without returning value (without output)

def addition(num1, num2): # formal parameter / arguments

    sum = num1 + num2
    print(f"Addition of {num1}+{num2} is {sum}.")

n1 = int(input("Enter number1:"))
n2 = int(input("Enter number2:"))

addition(n1, n2)

