def calculate_stats(numbers):
    """Calculate statistics from a list of numbers."""
    if not isinstance(numbers, list):
        raise TypeError("Input must be a list")
    if len(numbers) == 0:
        return {}

    count = len(numbers)
    total = sum(numbers)
    average = total / count
    maximum = max(numbers)
    minimum = min(numbers)

    return {
        "count": count,
        "sum": total,
        "average": average,
        "max": maximum,
        "min": minimum
    }

print(calculate_stats([2, 2, 5, 21, 2005]))                     # {'count': 5, 'sum': 2035, 'average': 407.0, 'max': 2005, 'min': 2}
print(calculate_stats([1, 2, 3, 4, 5]))                         # {'count': 5, 'sum': 15, 'average': 3.0, 'max': 5, 'min': 1}
print(calculate_stats([10, 20, 30, 40, 50]))                    # {'count': 5, 'sum': 150, 'average': 30.0, 'max': 50, 'min': 10}
print(calculate_stats([100, 200, 300, 400, 500]))               # {'count': 5, 'sum': 1500, 'average': 300.0, 'max': 500, 'min': 100}