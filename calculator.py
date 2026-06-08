class Calculator:
    def __init__(self):
        self.num1 = 0
        self.num2 = 0
        self.result = 0

    def add(self):
            self.result = self.num1 + self.num2

    def subtract(self):
            self.result = self.num1 - self.num2

    def multiply(self):
            self.result = self.num1 * self.num2

    def divide(self):
            self.result = self.num1 / self.num2

    def run(self):

        while True:
            print("\n===== SIMPLE CALCULATOR =====")
            print("1. Addition")
            print("2. Subtraction")
            print("3. Multiplication")
            print("4. Division")

            try:
                choice = int(input("Choose an operation (1-4): "))

                self.num1 = float(input("Enter first number: "))
                self.num2 = float(input("Enter second number: "))

                if choice == 1:
                    self.add()

                elif choice == 2:
                    self.subtract()

                elif choice == 3:
                    self.multiply()

                elif choice == 4:
                    self.divide()

                else:
                    print("Invalid choice!")
                    continue


                print("Result:", self.result)

            except ValueError:
                print("Error: Please enter valid numbers.")

            except ZeroDivisionError:
                print("Error: Cannot divide by zero.")

            except Exception as e:
                print("Unexpected Error:", e)

            again = input("\nDo you want to try again? (Y/N): ").upper()

            if again == "Y":
                continue

            print("Thank you!")
            break

my_calculator = Calculator()

my_calculator.run()