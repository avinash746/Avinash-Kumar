class Calculator:
    def __init__(self, a, b, operation):
        """
        Initialize calculator with two numbers and operation type
        a: double - first number
        b: double - second number
        operation: string - type of operation
        """
        self.a = float(a)
        self.b = float(b)
        self.operation = operation.lower()
    
    def calculate(self):
        """Perform the calculation based on operation type"""
        if self.operation == "addition":
            return self.addition()
        elif self.operation == "subtraction":
            return self.subtraction()
        elif self.operation == "multiplication":
            return self.multiplication()
        elif self.operation == "division":
            return self.division()
        else:
            return "Error: Invalid operation. Use 'addition', 'subtraction', 'multiplication', or 'division'."
    
    def addition(self):
        """Add two numbers"""
        return self.a + self.b
    
    def subtraction(self):
        """Subtract b from a"""
        return self.a - self.b
    
    def multiplication(self):
        """Multiply two numbers"""
        return self.a * self.b
    
    def division(self):
        """Divide a by b"""
        if self.b == 0:
            return "Error: Division by zero is not allowed"
        return self.a / self.b


# Main execution
if __name__ == "__main__":
    print("=== Calculator using Class ===\n")
    
    # Take inputs from user
    a = float(input("Enter first number (a): "))
    b = float(input("Enter second number (b): "))
    operation = input("Enter operation (addition/subtraction/multiplication/division): ")
    
    # Create calculator object and perform calculation
    calc = Calculator(a, b, operation)
    result = calc.calculate()
    
    print(f"\nResult: {result}")
    
    print("\n--- Test Cases ---")
    # Test all operations
    calc1 = Calculator(10.5, 5.2, "addition")
    print(f"10.5 + 5.2 = {calc1.calculate()}")
    
    calc2 = Calculator(20.0, 8.0, "subtraction")
    print(f"20.0 - 8.0 = {calc2.calculate()}")
    
    calc3 = Calculator(7.5, 3.0, "multiplication")
    print(f"7.5 * 3.0 = {calc3.calculate()}")
    
    calc4 = Calculator(15.0, 3.0, "division")
    print(f"15.0 / 3.0 = {calc4.calculate()}")
    
    calc5 = Calculator(10.0, 0, "division")
    print(f"10.0 / 0 = {calc5.calculate()}")