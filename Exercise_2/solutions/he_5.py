from typing import List, Dict, Tuple, Optional, Any
def intersperse(numbers: List[int], delimeter: int) -> List[int]:
    result = [numbers[0]]
    for num in numbers[1:]:
        result.append(delimeter)
        result.append(num)
    return result + [delimiter] if numbers else []