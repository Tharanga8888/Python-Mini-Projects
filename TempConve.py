tempreture = float(input("Enter your tempreture: "))
unit = input("Enter the unit (C for Celisius, F for Fahrenhite): ")
convertedValue = 0
convertedUnit = ""
validity = ""

if unit == "C":
    convertedValue = (9 * tempreture) / 5 + 32
    convertedUnit = "Fahrenhites"
    unit = "Celisius"
elif unit =="F":
    convertedValue = (tempreture - 32) * 5 / 9
    convertedUnit = "Celisius"
    unit = "Fahrenhites"
else:
    print(f"Invalid unit!!\n{unit} is not valid, Enter C or F!.")
    validity = "InValid"


if not validity : print(f"{tempreture} {unit} are equal to {round(convertedValue, 2)} {convertedUnit}.")