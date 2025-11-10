from typing import List, Dict, Tuple, Optional, Any
def sum_product(numbers: List[int]):
    sum_, product = 0, 1
    for number in numbers:
        sum_ += number
        product *= number
    return sum_, product