
# ==================================================
# PROJECT: MATHEMATICAL EQUATION SOLVER
# ==================================================

# PART 1: LIBRARIES AND INITIAL SETUP

import sympy as sp
import numpy as np
import matplotlib.pyplot as plt
x = sp.symbols('x')


# PART 2: EQUATION SOLVER FUNCTIONS

def linear_solver():

    print("\nLINEAR EQUATION SOLVER")

    a = float(input("Enter coefficient a: "))
    b = float(input("Enter coefficient b: "))

    if a == 0:
        if b == 0:
            print("Infinitely many solutions.")
        else:
            print("No solution exists.")
        return

    equation = a*x + b
    solution = sp.solve(equation, x)

    print("Equation:", equation, "= 0")
    print("Solution:", round(float(solution[0]), 2))


def quadratic_solver():

    print("\nQUADRATIC EQUATION SOLVER")

    a = float(input("Enter coefficient a: "))
    b = float(input("Enter coefficient b: "))
    c = float(input("Enter coefficient c: "))

    if a == 0:
        print("Invalid quadratic equation.")
        return

    equation = a*x**2 + b*x + c
    solution = sp.solve(equation, x)

    print("Equation:", equation, "= 0")
    for root in solution:
        print(round(float(root)),2)


def polynomial_solver():

    print("\nPOLYNOMIAL EQUATION SOLVER")

    print("Example: x**3 - 6*x**2 + 11*x - 6")

    expression = input("Enter polynomial: ")

    equation = sp.sympify(expression)
    solution = sp.solve(equation, x)

    print("Polynomial:", equation, "= 0")
    print("Roots:", solution)
    


# PART 3: DIFFERENTIATION CALCULATOR

def differentiation_calculator():

    print("\nDIFFERENTIATION CALCULATOR")

    print("Example: x**3 + 2*x**2 + 5*x + 4")

    expression = input("Enter function f(x): ")

    function = sp.sympify(expression)

    first_derivative = sp.diff(function, x)
    second_derivative = sp.diff(function, x, 2)

    print("\nFunction:", function)
    print("First Derivative:", first_derivative)
    print("Second Derivative:", second_derivative)

    point = float(input("\nEnter point to evaluate first derivative: "))

    result = first_derivative.subs(x, point)

    print("Derivative at x =", point, ":", round(float(result), 2))



def integration_calculator():

    print("\nINTEGRATION CALCULATOR")

    print("Example: x**2 + 3*x + 5")

    expression = input("Enter function f(x): ")

    function = sp.sympify(expression)

    print("\n1. Indefinite Integration")
    print("2. Definite Integration")

    option = input("Enter your choice (1 or 2): ")

    if option == "1":

        result = sp.integrate(function, x)

        print("\nIntegration:", result, "+ C")

    elif option == "2":

        lower = float(input("Enter lower limit: "))
        upper = float(input("Enter upper limit: "))

        result = sp.integrate(function, (x, lower, upper))

        print("\nDefinite Integration:", round(float(result), 2))

    else:

        print("Invalid choice!")



# SIMPLIFICATION CALCULATOR

def simplification_calculator():

    print("\nSIMPLIFICATION CALCULATOR")

    print("Example: (x**2 + 2*x + 1)/(x + 1)")

    expression = input("Enter mathematical expression: ")

    function = sp.sympify(expression)

    result = sp.simplify(function)

    print("\nOriginal Expression:", function)
    print("Simplified Expression:", result)



# FACTORIZATION CALCULATOR

def factorization_calculator():

    print("\nFACTORIZATION CALCULATOR")

    expression = input("Enter polynomial: ")

    function = sp.sympify(expression)

    result = sp.factor(function)

    print("\nOriginal Expression:", function)
    print("Factorized Form:", result)



# GRAPH PLOTTING

def graph_plotter():

    print("\nGRAPH PLOTTING")

    expression = input("Enter function f(x): ")

    function = sp.sympify(expression)

    graph_function = sp.lambdify(x, function, modules=['numpy'])

    x_values = np.linspace(-10, 10, 400)

    y_values = graph_function(x_values)

    plt.plot(x_values, y_values, label=str(function))

    plt.xlabel("X-axis")
    plt.ylabel("Y-axis")
    plt.title("Mathematical Function Graph")

    plt.grid(True)
    plt.legend()

    plt.show()


# PART 4: MAIN MENU AND ERROR HANDLING

print("\n" + "=" * 50)
print("          MATHEMATICAL EQUATION SOLVER")
print("=" * 50)

print("1. Linear Equation")
print("2. Quadratic Equation")
print("3. Polynomial Equation")
print("4. Differentiation Calculator")
print("5. Integration Calculator")
print("6. Factorization Calculator")
print("7. Simplification Calculator")
print("8. Graph Plotting")

choice = input("\nEnter your choice (1-8): ")


try:

    if choice == "1":
        linear_solver()

    elif choice == "2":
        quadratic_solver()

    elif choice == "3":
        polynomial_solver()

    elif choice == "4":
        differentiation_calculator()

    elif choice == "5":
        integration_calculator()

    elif choice == "6":
        factorization_calculator()

    elif choice == "7":
        simplification_calculator()

    elif choice == "8":
        graph_plotter()

    else:
        print("Invalid choice! Please select 1-9.")

except ValueError:
    print("Error: Invalid numerical input.")

except (sp.SympifyError, TypeError, SyntaxError):
    print("Error: Invalid mathematical expression.")

except ZeroDivisionError:
    print("Error: Division by zero is not allowed.")

except Exception as e:
    print("An unexpected error occurred:", e)

finally:
    print("\nThank you for using Mathematical Equation Solver!")
