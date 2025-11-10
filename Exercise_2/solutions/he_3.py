from typing import List, Dict, Tuple, Optional, Any
def below_zero(operations: List[int]):
    balance = 0
    for operation in operations:
        balance += operation
        if balance < 0:
            return True
    return False