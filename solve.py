print("Interest Comparison System")

principal = int(input("Enter principal: "))
rate1 = int(input("Enter rate1: "))
rate2 = int(input("Enter rate2: "))
years = int(input("Enter years: "))

if years == 0:
    print("Invalid duration")
else:
    amount1 = principal
    amount2 = principal
    i = 1

    while i <= years:
        amount1 = amount1 + amount1 * rate1 / 100
        amount2 = amount2 + amount2 * rate2 / 100
        i = i + 1

    print("Amount1:", amount1)
    print("Amount2:", amount2)

    if amount1 > amount2:
        print("Plan 1 better")
    elif amount2 > amount1:
        print("Plan 2 better")
    else:
        print("Both equal")

    difference = abs(amount1 - amount2)
    print("Difference:", difference)