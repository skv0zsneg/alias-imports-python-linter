# alias-imports-python-linter

Simple linter for checking imports alias

## Rules

There is only one rule:

```python
from foo.buzz import bar as buzz_bar  # OK
from foo.buzz import bar as special_bar  # BAD
```

## How to use

The usage is simple:

```bash
$ alias_imports_python_linter module_to_check.py
```

## How to install

This linter will never be on PYPi registry (maybe), so you can only install it localy:

```bash
$ git clone https://github.com/skv0zsneg/alias-imports-python-linter.git
```

```bash
$ poetry install
```

or 

```bash
$ pip install .
```
