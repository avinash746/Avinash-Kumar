def generate_odd_series(a):
    """
    Generate series of first 'a' odd numbers
    Formula: nth odd number = 2n - 1
    
    Examples:
    a = 1 -> 1
    a = 2 -> 1, 3
    a = 3 -> 1, 3, 5
    a = 4 -> 1, 3, 5, 7
    """
    result = []
    for i in range(1, a + 1):
        odd_number = 2 * i - 1
        result.append(odd_number)
    
    # Format output as comma-separated string
    output = ', '.join(map(str, result))
    return output


# Main execution
if __name__ == "__main__":
    # Take input from user
    a = int(input("Enter a number: "))
    
    # Generate and print the series
    series = generate_odd_series(a)
    print(f"Output: {series}")
    
    print("\n--- Test Cases ---")
    # Test with multiple examples
    test_cases = [1, 2, 3, 4, 5, 10]
    
    for test_a in test_cases:
        series = generate_odd_series(test_a)
        print(f"input a = {test_a}, then output : {series}")