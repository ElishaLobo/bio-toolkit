import pytest

from bio_toolkit import gc_content, reverse_complement, split_codons


def test_reverse_complement_basic():
    assert reverse_complement("ATGC") == "GCAT"

def test_reverse_complement_lowercase():
    assert reverse_complement("atgc") == "GCAT"

def test_reverse_complement_invalid_letters_raise():
    with pytest.raises(ValueError):
        reverse_complement("abcd")

def test_gc_content_empty_raises():
    with pytest.raises(ValueError):
        gc_content("")
        
@pytest.mark.parametrize("seq, expected", [("ATGC", 50.0), ("AAAA", 0.0), ("GGCC", 100.0)])
def test_gc_content(seq, expected):
    assert gc_content(seq) == expected

def test_split_codons_short_returns_empty():
    assert split_codons("AT") == []

