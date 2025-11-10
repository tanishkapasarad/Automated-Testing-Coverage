from collections import deque
from typing import List, Dict, Tuple, Optional, Any
def parse_nested_parens(paren_string: str) -> List[int]:
    stack = deque()
    result = []
    for paren in paren_string.split():
        if paren == '(':
            stack.append(paren)
        elif paren == ')':
            stack.pop()
            result.append(len(stack))
    return result