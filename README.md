# bio-toolkit

A small Python package for working with DNA sequences and cleaning patient tables. I built it to practise clean package structure, tests, type hints and git workflow.

## Install

```bash
git clone https://github.com/ElishaLobo/upskiller-coursework.git
cd upskiller-coursework/day14/bio-toolkit
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pip install -e .
```

## Usage

```python
from bio_toolkit import reverse_complement, gc_content, split_codons, clean_id, clean_sex

reverse_complement("ATGC")   # "GCAT"
gc_content("ATGC")           # 50.0
split_codons("ATGGCC")       # ["ATG", "GCC"]
clean_id("  p001 ")          # "P001"
clean_sex("female")          # "F"
```

Run the demo script with `python main.py`.

## Tests

```bash
python -m pytest
ruff check .
```

## Layout

```
bio_toolkit/
    __init__.py     public functions
    dna.py          reverse_complement, gc_content, split_codons
    cleaning.py     clean_id, clean_ids, clean_sex
    models.py       DnaSeq class
tests/              pytest tests
main.py             demo script
pyproject.toml      package and ruff settings
```

All examples use invented data. No real patient data is in this repository.
