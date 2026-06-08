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
            print("1. Addition")
            print("2. Subtraction")
            print("3. Multiplication")
            print("4. Division")

