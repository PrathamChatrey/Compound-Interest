def yearly(p, r, t):
    amount = p * (1 + r / 100) ** t
    ci = amount - p
    print("Yearly Compound Interest:", round(ci, 2))
    print("Total Amount:", round(amount, 2))


def half_yearly(p, r, t):
    amount = p * (1 + r / 200) ** (2 * t)
    ci = amount - p
    print("Half-Yearly Compound Interest:", round(ci, 2))
    print("Total Amount:", round(amount, 2))


def quarterly(p, r, t):
    amount = p * (1 + r / 400) ** (4 * t)
    ci = amount - p
    print("Quarterly Compound Interest:", round(ci, 2))
    print("Total Amount:", round(amount, 2))


# Main Program
p = float(input("Enter Principal Amount: "))
r = float(input("Enter Rate of Interest: "))
t = float(input("Enter Time in Years: "))

print("\n--- Compound Interest Calculation ---")

yearly(p, r, t)
half_yearly(p, r, t)
quarterly(p, r, t)
