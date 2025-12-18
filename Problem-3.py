def generate_odd_series_pattern(a):
    """
    Generate odd number series based on pattern:
    - For odd values of a: generate first a odd numbers
    - For even values of a: generate first (a-1) odd numbers
    
    Examples:
    a = 1 -> 1
    a = 2 -> 1
    a = 3 -> 1, 3, 5
    a = 4 -> 1, 3, 5
    a = 5 -> 1, 3, 5, 7, 9
    a = 6 -> 1, 3, 5, 7, 9
    """
    # If a is even, reduce by 1 to get count
    if a % 2 == 0:
        count = a - 1
    else:
        count = a
    
    # Generate odd numbers
    result = []
    for i in range(1, count + 1):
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
    series = generate_odd_series_pattern(a)
    print(f"Output: {series}")
    
    print("\n--- Test Cases ---")
    # Test with multiple examples
    test_cases = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    
    for test_a in test_cases:
        series = generate_odd_series_pattern(test_a)
        print(f"input a = {test_a}, then output : {series}")