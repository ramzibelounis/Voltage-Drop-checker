COPPER_RESISTIVITY = 0.0175
MAX_DROP_PERCENT = 3
SECTIONS = [1.5, 2.5, 4, 6, 10, 16, 25]

def voltage_drop(current,length,section):
    drop = (2* length* current * COPPER_RESISTIVITY )/ section

    return drop

def value_check(question):
    while True:
        try:
            value = float(input(question))
            if value > 0:
                return value
            else:
                print("Value must be > 0" )
        except ValueError:
            print("Only numbers are allowed, insert again: " )

while True:
        
    voltage = value_check("voltage (V): ")
    current = value_check("Current (A): ")
    length = value_check("Length (m): ")
    for candidate in SECTIONS:
        drop = voltage_drop(current,length,candidate)
        percentage = drop / voltage * 100
        print (f"Section : {candidate}: {percentage:.2f}%")
        if percentage <= MAX_DROP_PERCENT:
            print(f"Recommended section: {candidate} mm² or higher")
            break
    else:
        print("No section is good enough forthese parameters.")
    again = input("Calculate another? (y/n): ")
    if again =='n':
        print("Thank you.")
        break
