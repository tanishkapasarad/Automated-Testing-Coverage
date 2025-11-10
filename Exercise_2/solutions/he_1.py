from typing import List
import re
from typing import List, Dict, Tuple, Optional, Any
def separate_paren_groups(paren_string: str) -> List[str]:
    return re.findall(r'\(([^()]*)\)', paren_string)