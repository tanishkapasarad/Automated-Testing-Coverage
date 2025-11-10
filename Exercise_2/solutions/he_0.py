from typing import List
from typing import List, Dict, Tuple, Optional, Any
def has_close_elements(numbers: List[float], threshold: float) -> bool:
    if not numbers or len(numbers) < 2:
        return False

    for i in range(len(numbers) - 1):
        for j in range(i + 1, len(numbers)):
            if abs(numbers[i] - numbers[j]) <= threshold:
                return True

    return False