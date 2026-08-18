from datetime import datetime
import os


# Converts a Fahrenheit temperature to Celsius and returns the result.
def convertData(fahrenheit):
    celsius = (fahrenheit - 32) * 5 / 9
    return celsius


# Appends comma-separated data to a CSV file or creates the file.
def insertData(file_path, data):
    try:
        with open(file_path, "a", newline="") as file:
            file.write(data)
        return True
    except OSError as error:
        print(f"Error writing to the file: {error}")
        return False


# Displays the path and contents of the CSV file.
def viewData(file_path):
    try:
        print(f"The file {file_path} contains:")
        with open(file_path, "r") as file:
            print(file.read())
    except OSError as error:
        print(f"Error reading the file: {error}")


# Collects temperature data and saves each entry to the CSV file.
def getInput(file_path):
    try:
        number_of_entries = int(
            input("How many entries are you inputting? ")
        )

        # The variable entry represents each temperature entry.
        for entry in range(number_of_entries):
            date = input("\nEnter a date: ")
            fahrenheit = float(
                input("Enter the highest temperature in Fahrenheit: ")
            )

            celsius = convertData(fahrenheit)
            data = f"{date},{fahrenheit},{celsius}\n"

            if insertData(file_path, data):
                print(
                    f"The following data was saved at "
                    f"{datetime.now()}: {data.strip()}."
                )

    except ValueError:
        print("Error: Please enter a valid numerical value")


# Displays the main menu and processes the selected menu option.
def main():
    file_path = os.path.join(
        os.path.dirname(__file__), "ZooData.csv"
    )

    print("Anonas2638's Spreadsheet Automation Menu")
    print("Choose a number from the following options")
    print("1 Input Data")
    print("2 View Current Data")
    print("3 Generate Report")

    try:
        menu_selection = int(input("Enter your option number: "))

        if menu_selection < 1 or menu_selection > 3:
            print("Error: Please enter 1, 2, or 3")
        elif menu_selection == 1:
            print(f"You selected 1 at {datetime.now()}")
            getInput(file_path)
        elif menu_selection == 2:
            print(f"You selected 2 at {datetime.now()}")
            viewData(file_path)
        else:
            print(
                "Error: The chosen functionality is not implemented yet"
            )

    except ValueError:
        print("Error: Please enter a numerical menu option")


main()
