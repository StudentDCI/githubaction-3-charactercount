# test_string_utils.py
import pytest
from string_utils import string_length

def test_string_length_normal():
    assert string_length("hello") == 5

def test_string_length_empty():
    assert string_length("") == 0

def test_string_length_with_spaces():
    assert string_length("hi there") == 8

def test_string_length_special_chars():
    assert string_length("ok") == 2
