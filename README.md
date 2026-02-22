# array-first (Python)

Get the first element or first n elements of a list. Python port of [js-array-first-clone](https://github.com/mattstrick/js-array-first-clone).

## Installation

```bash
pip install -e .
```

Or from the project directory, use the module directly.

## Usage

```python
from array_first import first

first(['a', 'b', 'c', 'd', 'e', 'f'])
# => 'a'

first(['a', 'b', 'c', 'd', 'e', 'f'], 1)
# => 'a'

first(['a', 'b', 'c', 'd', 'e', 'f'], 3)
# => ['a', 'b', 'c']
```

## API

- **`first(arr)`** — Returns the first element, or `None` if the list is empty.
- **`first(arr, 1)`** — Same as `first(arr)`.
- **`first(arr, n)`** — Returns the first `n` elements as a list (for `n > 1`).

Raises `TypeError` if the first argument is not a list.

## Running tests

From the project root (with pytest installed, e.g. `pip install pytest`):

```bash
PYTHONPATH=. pytest tests/ -v
```

Or install in development mode (requires a recent pip/setuptools) then run pytest:

```bash
pip install -e ".[dev]"
pytest
```

## License

MIT
