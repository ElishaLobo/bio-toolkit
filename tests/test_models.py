import pytest

from bio_toolkit.models import DnaSeq


def test_dnaseq_stores_upper_case():
    assert DnaSeq("atgc").seq == "ATGC"


def test_dnaseq_len():
    assert len(DnaSeq("ATGCC")) == 5


@pytest.mark.parametrize("bad", ["", "ATGX", "AT GC", "12"])
def test_dnaseq_invalid_sequence_raises(bad):
    with pytest.raises(ValueError, match="invalid DNA sequence"):
        DnaSeq(bad)


@pytest.mark.parametrize(
    "seq, expected", [("ATGC", 50.0), ("AAAT", 0.0), ("GGCC", 100.0), ("ATGCCC", 66.7)]
)
def test_dnaseq_gc_content(seq, expected):
    assert DnaSeq(seq).gc_content() == expected


def test_dnaseq_reverse_complement_returns_dnaseq():
    result = DnaSeq("ATGC").reverse_complement()
    assert isinstance(result, DnaSeq)
    assert result.seq == "GCAT"


def test_dnaseq_reverse_complement_twice_gives_original():
    original = DnaSeq("AAACCCGT")
    assert original.reverse_complement().reverse_complement().seq == original.seq