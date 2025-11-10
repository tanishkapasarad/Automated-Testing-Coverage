from typing import List, Dict, Tuple, Optional, Any
def mean_absolute_deviation(numbers: List[float]) -> float:
    if not numbers:
        return 0

    mean = sum(numbers) / len(numbers)
    deviations = [abs(x - mean) for x in numbers]
    return sum(deviations) / len(numbers)