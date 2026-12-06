############################################################
# Task A9_T5
# Kasra Zahedi
# Date: 2026 - 12 - 5
############################################################
GREEN = "\033[92m"
RESET = "\033[0m"
def collector(color_name):
    value1 = input(RESET + "Insert " + color_name + ": " + GREEN)
    try:
        final = int(value1)
    except ValueError:
        print('"' + value1 + '" is non-numeric value.')
        raise ValueError("Non-numeric input")
    if final < 0 or final > 255:
        print('Value "' + value1 + '" is out of the range 0-255.')
        raise ValueError("Out of range")
    return final

def main():
    print("Program starting.")
    try:
        red = collector("red")
        green = collector("green")
        blue = collector("blue")

        hex_color = "#{:02x}{:02x}{:02x}".format(red, green, blue)
        red_bin = "{:08b}".format(red)
        green_bin = "{:08b}".format(green)
        blue_bin = "{:08b}".format(blue)

        print(RESET + "RGB Details:")
        print("- Red " + str(red) + " (" + red_bin + ")")
        print("- Green " + str(green) + " (" + green_bin + ")")
        print("- Blue " + str(blue) + " (" + blue_bin + ")")
        print("- Hex " + hex_color)
    except ValueError:
        print("Couldn't perform the designed task due to the invalid input values.")
    print("Program ending.")

if __name__ == "__main__":
    main()