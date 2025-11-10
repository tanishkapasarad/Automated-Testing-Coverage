from typing import List, Dict, Tuple, Optional, Any
from solutions.he_0 import *
from solutions.he_1 import *
import pytest
def test_empty_list():
    assert has_close_elements([], 1.0) == False

def test_single_element_list():
    assert has_close_elements([3.14], 1.0) == False

def test_no_close_elements():
    numbers = [1.0, 10.0, 20.0] # These are all far apart
    for threshold in range(1, 9):  # Stop *before* 9
        assert not has_close_elements(numbers, threshold)

def test_close_elements_edge_case():
    numbers = [-1.0, -1.00001, -1.1]
    assert has_close_elements(numbers, 0.001)

def test_close_elements():
    numbers = [1.0, 1.1, 3.0, 4.5, 5.5] # List now has close elements (1.0, 1.1)
    # Test a few specific float thresholds
    for threshold in [0.5, 1.1, 2.1]:
        assert has_close_elements(numbers, threshold) # Use the 'numbers' variable!

def test_threshold_zero():
    numbers = [1.0, -1.0, 2.0]
    assert not has_close_elements(numbers, 0)

def test_empty_string():
    assert separate_paren_groups("") == []

def test_no_parentheses():
    assert separate_paren_groups("hello world") == []

def test_nested_parentheses():
    assert separate_paren_groups("(abc( def ) gh) ( ijk)") == ["abc(def) gh", "ijk"]

def test_multiple_groups():
    assert separate_paren_groups("(( a ) b ( c d ) e f ( g h ))") == ["a", "b c d", "e f", "g h"]

def test_he_0_at_threshold_boundary():
    # Test what happens when the difference is EXACTLY the threshold.
    # The correct code (<) should return False.
    # Your buggy code (<=) will incorrectly return True.
    assert has_close_elements([1.0, 5.0], 4.0) == False
