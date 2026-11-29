import pytest

from bio_toolkit.cleaning import clean_id, clean_ids, clean_sex


def test_clean_sex_other_value_is_unknown():
    assert clean_sex("other") == "unknown"


def test_clean_ids_drops_empty_ids():
    assert clean_ids(["  p001", "", "   ", "p002 "]) == ["P001", "P002"]


def test_clean_sex_question_mark_and_empty_are_unknown():
    assert clean_sex("?") == "unknown"
    assert clean_sex("") == "unknown"


def test_clean_sex_wrong_type_raises():
    with pytest.raises(AttributeError):
        clean_sex(None)


def test_clean_id_wrong_type_raises():
    with pytest.raises(AttributeError):
        clean_id(5)