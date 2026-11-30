# Bracket Checker

A small Python project that uses a **stack** to check whether brackets such as `( ) [ ] { }` are balanced, and tells you exactly **where** the first problem is.

![python](https://img.shields.io/badge/python-3.8%2B-blue) ![license](https://img.shields.io/badge/license-MIT-green) ![deps](https://img.shields.io/badge/dependencies-none-brightgreen)

## Features

- Hand-written `Stack` class (push, pop, peek, is_empty), no libraries needed
- Detects all three error types: **unexpected closer**, **mismatched pair**, **unclosed opener**
- Reports the exact index of the error and points to it with a caret
- Step-by-step `--trace` mode that shows the stack after every bracket (great for learning)
- Check a string, a file, or use interactive mode
- Custom bracket pairs (for example `<` `>`)
- Unit tests using only the standard library

## Quick start

```bash
git clone https://github.com/<your-username>/bracket-checker.git
cd bracket-checker

python -m bracket_checker "({[]})"
```

Output:

```
BALANCED     : '({[]})'
```

### More examples

```bash
python -m bracket_checker "a(b]c"
```
```
NOT BALANCED : 'a(b]c'
  -> Mismatch at index 3: ']' closes '(' opened at index 1
  a(b]c
     ^
```

```bash
python -m bracket_checker --trace "{[()]}"
```
```
idx  char action stack
  0  {    push   {
  1  [    push   {[
  2  (    push   {[(
  3  )    pop    {[
  4  ]    pop    {
  5  }    pop    (empty)
BALANCED     : '{[()]}'
```

```bash
python -m bracket_checker --file examples/sample.txt   # check a file
python -m bracket_checker                              # interactive mode
```

The program exits with code `0` if balanced and `1` if not, so it can be used in scripts.

### Use as a library

```python
from bracket_checker import is_balanced, check

is_balanced("{[()]}")        # True
is_balanced("([)]")          # False

r = check("a((b)")
r.balanced, r.index, r.reason
# (False, 1, "Unclosed '(' opened at index 1")

is_balanced("<(a)>", {")": "(", ">": "<"})   # custom pairs -> True
```

## How it works

Brackets must close in the **reverse order** they were opened, which is exactly last-in, first-out (LIFO), so a stack is the natural fit.

```
for each character c at position i:
    if c is an opening bracket:      push (c, i)
    else if c is a closing bracket:
        if stack is empty:           ERROR  (nothing to close)
        pop top
        if top does not match c:     ERROR  (wrong type)
after the loop:
    if stack is not empty:           ERROR  (unclosed opener)
    else:                            BALANCED
```

Walk-through for `([)]`:

| Step | Char | Action | Stack (bottom to top) |
|-----:|:----:|--------|-----------------------|
| 0 | `(` | push | `(` |
| 1 | `[` | push | `( [` |
| 2 | `)` | pop `[`, which does not match `)` | **error** |

### Complexity

| | Cost |
|---|---|
| Time | **O(n)**, each character is handled once and each push/pop is O(1) |
| Space | **O(n)** worst case (e.g. `((((((`), O(1) extra for `""` |

## Project structure

```
bracket-checker/
├── bracket_checker/
│   ├── __init__.py      # public API
│   ├── __main__.py      # enables: python -m bracket_checker
│   ├── stack.py         # Stack data structure
│   ├── checker.py       # check(), is_balanced(), trace()
│   └── cli.py           # command-line interface
├── tests/
│   └── test_checker.py
├── examples/
│   └── sample.txt
├── README.md
├── LICENSE
└── .gitignore
```

## Running the tests

```bash
python -m unittest discover -v
```

## Limitations and ideas for improvement

- Brackets inside string literals or comments (like `"("` in code) are counted as real brackets; a future version could skip them.
- Add a GUI or a small web page (Streamlit / Flask) for the checker.
- Package for PyPI with `pyproject.toml`.
- Add GitHub Actions to run the tests on every push.

## Author

**Iman Sinha**, BTech CSE. Built as a Data Structures and Algorithms mini project.

## License

MIT, see [LICENSE](LICENSE).
