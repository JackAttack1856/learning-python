from simple_term_menu import TerminalMenu
def operation_select():
    print("Choose an operation:")
    options = ["+", "-", "*", "/", "^"]
    menu = TerminalMenu(options)
    index = menu.show()
    selected_operation = options[index]
    print(f"{selected_operation}")
    return selected_operation

def same_select(solution):
    print(f"Would you like to countiue with {solution} or use a new number?")
    s_options = [str(solution), "New Number"]
    s_menu = TerminalMenu(s_options)
    s_index = s_menu.show()
    same = s_options[s_index]
    return same

def add(num1, num2):
   solution = num1 + num2
   return solution

def subtract(num1, num2):
    solution = num1 - num2
    return solution

def multiply(num1, num2):
    solution = num1 * num2
    return solution

def divide(num1, num2):
    solution = num1 / num2
    return solution

def exponent(num1, num2):
    solution = num1 ** num2
    return solution

def num1_():
    print("\nCALCULATOR\n")
    num1 = float(input("What is your first number?: "))
    num2_op(num1=num1)

def num2_op(num1):
    selected_operation = operation_select()
    num2 = float(input("What is your second number?: "))
    if num2 == 0:
        print("Diving by zero is undefined! Try again")
        num2_op(num1=num1)
    else:
        calc(selected_operation=selected_operation, num1=num1, num2=num2)

def calc(selected_operation, num1, num2):
    if selected_operation == "+":
        solution = add(num1=num1, num2=num2)
    elif selected_operation == "-":
        solution = subtract(num1=num1,num2=num2)
    elif selected_operation == "*":
        solution = multiply(num1=num1, num2=num2)
    elif selected_operation == "/":
        solution = divide(num1=num1, num2=num2)
    elif selected_operation == "^":
        solution = exponent(num1=num1, num2=num2)
    print(f"{num1} {selected_operation} {num2} = {solution}")
    same = same_select(solution=solution)
    if same == str(solution):
        num2_op(num1=solution)
    elif same == "New Number":
        num1_()

num1_()

