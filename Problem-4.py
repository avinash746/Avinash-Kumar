def count_multiples(numbers):
    """
    Count how many numbers in the list are multiples of 1-9
    
    Example:
    input: [1,2,8,9,12,46,76,82,15,20,30]
    output: {1: 11, 2: 8, 3: 4, 4: 4, 5: 3, 6: 2, 7: 0, 8: 1, 9: 1}
    
    Logic: A number is a multiple of n if number % n == 0
    """
    result = {}
    
    # Check for multiples of 1 through 9
    for divisor in range(1, 10):
        count = 0
        for num in numbers:
            if num % divisor == 0:
                count += 1
        result[divisor] = count
    
    return result


# Main execution
if __name__ == "__main__":
    print("=== Count Multiples in List ===\n")
    
    # Take input from user
    input_str = input("Enter numbers separated by commas (e.g., 1,2,8,9,12): ")
    
    # Convert input string to list of integers
    numbers = [int(x.strip()) for x in input_str.split(',')]
    
    # Calculate multiples count
    output = count_multiples(numbers)
    
    print(f"\nInput: {numbers}")
    print(f"Output: {output}")
    
    print("\n--- Given Example ---")
    # Test with given example
    example_input = [1, 2, 8, 9, 12, 46, 76, 82, 15, 20, 30]
    example_output = count_multiples(example_input)
    
    print(f"input: {example_input}")
    print(f"Output: {example_output}")
    
    # Verify the example
    print("\n--- Detailed Breakdown ---")
    for divisor in range(1, 10):
        multiples = [num for num in example_input if num % divisor == 0]
        print(f"Multiples of {divisor}: {multiples} → Count: {len(multiples)}")