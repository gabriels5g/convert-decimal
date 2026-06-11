def convert_decimal(decimal_number):
    if decimal_number == 0:
        print("Decimal: 0")
        print("Binary: 0")
        print("Hexadecimal: 0")
        print("Octal: 0")
        return

    print("Decimal:", decimal_number)

    temp = decimal_number
    binary = ""
    while temp > 0:
        remainder = temp % 2
        binary = str(remainder) + binary
        temp = temp // 2
    print("Binary:", binary)

    temp = decimal_number
    octal = ""
    while temp > 0:
        remainder = temp % 8
        octal = str(remainder) + octal
        temp = temp // 8
    print("Octal:", octal)

    temp = decimal_number
    hexadecimal = ""
    while temp > 0:
        remainder = temp % 16
        if remainder == 10:
            hex_digit = "A"
        elif remainder == 11:
            hex_digit = "B"
        elif remainder == 12:
            hex_digit = "C"
        elif remainder == 13:
            hex_digit = "D"
        elif remainder == 14:
            hex_digit = "E"
        elif remainder == 15:
            hex_digit = "F"
        else:
            hex_digit = str(remainder)
        hexadecimal = hex_digit + hexadecimal
        temp = temp // 16
    print("Hexadecimal:", hexadecimal)

convert_decimal(45)
