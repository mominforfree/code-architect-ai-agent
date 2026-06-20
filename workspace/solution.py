# Python program to calculate mean, median, and mode from a fixed sample list of numbers

from collections import Counter

def calculate_mean(numbers):
    if not numbers:
        return None
    return sum(numbers) / len(numbers)

def calculate_median(numbers):
    n = len(numbers)
    if n == 0:
        return None
    sorted_nums = sorted(numbers)
    mid = n // 2
    if n % 2 == 1:
        return sorted_nums[mid]
    else:
        return (sorted_nums[mid - 1] + sorted_nums[mid]) / 2

def calculate_mode(numbers):
    if not numbers:
        return None
    count = Counter(numbers)
    max_freq = max(count.values())
    if max_freq == 1:
        # No mode if all numbers appear only once
        return []
    modes = [num for num, freq in count.items() if freq == max_freq]
    return modes

def parse_numbers(input_str):
    # Replace commas with spaces, split by whitespace
    tokens = input_str.replace(',', ' ').split()
    numbers = []
    for token in tokens:
        try:
            # Convert to float, if possible convert to int to keep int where applicable
            num = float(token)
            if num.is_integer():
                num = int(num)
            numbers.append(num)
        except ValueError:
            # Ignore invalid tokens
            pass
    return numbers

def main():
    # Fixed sample input string for demonstration
    sample_input = "1, 2, 2, 3.5, 4, 4, 4, 5, six, 7.0"
    
    numbers = parse_numbers(sample_input)
    
    if not numbers:
        print("No valid numbers were entered.")
        return
    
    mean = calculate_mean(numbers)
    median = calculate_median(numbers)
    mode = calculate_mode(numbers)
    
    print(f"Input numbers: {numbers}")
    print(f"Mean: {mean}")
    print(f"Median: {median}")
    if mode == []:
        print("Mode: No mode found (all values are unique)")
    else:
        print(f"Mode: {mode}")

if __name__ == "__main__":
    main()
# This file will store the latest generated Python solution.
# Code Architect will overwrite this file during execution.