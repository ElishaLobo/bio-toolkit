import pytest

from bio_toolkit.cleaning import clean_ids, clean_sex


def test_clean_sex_other_value_is_unknown():
    assert clean_sex("other") == "unknown"


def test_clean_ids_drops_empty_ids():
    assert clean_ids(["  p001", "", "   ", "p002 "]) == ["P001", "P002"]


def test_clean_sex_question_mark_and_empty_are_unknown():
    assert clean_sex("?") == "unknown"
    assert clean_sex("") == "unknown"


def test_clean_sex_wrong_type_raises():
    with pytest.raises(TypeError):
        clean_sex(None)


def test_clean_ids_wrong_type_raises():
    with pytest.raises(TypeError):
        clean_ids(5)
        
def test_clean_sex_handles_spaces_and_case():
    assert clean_sex("  FEMALE ") == "F"

def test_clean_ids_empty_list():
    assert clean_ids([]) == []