try:
    gross = float(input("Enter gross salary: "))
    children = int(input("Enter number of children: "))

    # Base tax rate
    if gross < 1000:
        tax = 0.10
    elif gross < 2000:
        tax = 0.12
    elif gross < 4000:
        tax = 0.14
    else:
        tax = 0.18

    # Child tax reduction
    if gross < 2000:
        tax = tax - (children * 0.01)
    else:
        tax = tax - (children * 0.005)

    # Prevent negative tax
    if tax < 0:
        tax = 0

    net = gross * (1 - tax)

    print("Net salary:", net)

except ValueError:
    print("Invalid input. Please enter numbers only.")
