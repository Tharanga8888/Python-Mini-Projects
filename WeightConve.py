weight = float(input("Enter your weight: "))
unit = input("Enter the unit (K for Killograms, P for Pounds): ")
convertedValue = 0
convertedUnit = ""

if unit == "K":
    convertedValue = weight * 2.205
    convertedUnit = "Pounds"
    unit = "Killograms"
elif unit =="P":
    convertedValue = weight / 2.205
    convertedUnit = "Killograms"
    unit = "Pounds"
else:
    print(f"Invalid unit!!\n{unit} is not valid, Enter K or P!.")

print(f"{weight} {unit} are equal to {round(convertedValue, 2)} {convertedUnit}.")
