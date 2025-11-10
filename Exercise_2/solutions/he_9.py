from typing import List
from typing import List, Dict, Tuple, Optional, Any
def rolling_max(numbers: List[int]):
    if not numbers:
        return []

    result = [numbers[0]]
    for num in numbers[1:]:
        result.append(max(num, result[-1]))

    return result