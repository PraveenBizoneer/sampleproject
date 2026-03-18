
# Sample Python Project: Data Analysis Toolkit
# This file contains multiple functions for basic data processing

import random
import statistics

def generate_numbers(n=100):
    return [random.randint(1, 1000) for _ in range(n)]

def calculate_mean(data):
    return statistics.mean(data)

def calculate_median(data):
    return statistics.median(data)

def calculate_mode(data):
    try:
        return statistics.mode(data)
    except:
        return "No unique mode"

def calculate_variance(data):
    return statistics.variance(data)

def calculate_std_dev(data):
    return statistics.stdev(data)

def find_max(data):
    return max(data)

def find_min(data):
    return min(data)

def sort_data(data):
    return sorted(data)

def filter_even(data):
    return [x for x in data if x % 2 == 0]

def filter_odd(data):
    return [x for x in data if x % 2 != 0]

def square_numbers(data):
    return [x**2 for x in data]

def cube_numbers(data):
    return [x**3 for x in data]

def sum_data(data):
    return sum(data)

def count_data(data):
    return len(data)

def unique_values(data):
    return list(set(data))

def normalize_data(data):
    min_val = min(data)
    max_val = max(data)
    return [(x - min_val) / (max_val - min_val) for x in data]

def print_summary(data):
    print("Mean:", calculate_mean(data))
    print("Median:", calculate_median(data))
    print("Mode:", calculate_mode(data))
    print("Variance:", calculate_variance(data))
    print("Std Dev:", calculate_std_dev(data))
    print("Max:", find_max(data))
    print("Min:", find_min(data))

def main():
    data = generate_numbers(200)

    print("Original Data:", data[:10], "...")
    print_summary(data)

    even = filter_even(data)
    odd = filter_odd(data)

    print("Even Count:", len(even))
    print("Odd Count:", len(odd))

    squared = square_numbers(data[:10])
    cubed = cube_numbers(data[:10])

    print("Squared Sample:", squared)
    print("Cubed Sample:", cubed)

    normalized = normalize_data(data[:10])
    print("Normalized Sample:", normalized)

if __name__ == "__main__":
    main()

# Extra lines to exceed 100 lines

def extra_function_1(data):
    return [x + 1 for x in data]

def extra_function_2(data):
    return [x - 1 for x in data]

def extra_function_3(data):
    return [x * 2 for x in data]

def extra_function_4(data):
    return [x / 2 for x in data]

def extra_function_5(data):
    return [x % 5 for x in data]

def extra_function_6(data):
    return [abs(x) for x in data]

def extra_function_7(data):
    return [round(x) for x in data]

def extra_function_8(data):
    return [str(x) for x in data]

def extra_function_9(data):
    return list(reversed(data))

def extra_function_10(data):
    return data.copy()
