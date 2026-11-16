# buggy_program.py — Contains 4 bugs. Find and fix them all.

def calculate_stats(numbers):
        # Reject empty input before calculating the average.
    if not numbers:
        raise ValueError("The numbers list cannot be empty.")
    total = sum(numbers)
    count = len(numbers)
    average = total / count
    
    above_average = []
    for num in numbers:
        if num > average:
            above_average.append(num)
    
    return {
        "total": total,
        "average": average,
        "above_average": above_average,
        "above_count": len(above_average)
    }

scores = [85, 92, 78, 95, 88, 70, 93]
result = calculate_stats(scores)

print(f"Total: {result['total']}")
print(f"Average: {result['average']:.2f}")
print(f"Above average: {result['above_average']} scores")

