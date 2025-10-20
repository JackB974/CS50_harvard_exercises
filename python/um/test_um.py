from um import count
import pytest

def test_count():
    assert count("um, um, um") == 3
    assert count("um") == 1

def test_um_in_sentence():
    assert count("Hello, um, you") == 1
    assert count("Um, who are you, um?") == 2

def test_words_with_um():
    assert count("yum, yum") == 0
    assert count("um, this yummy") == 1
