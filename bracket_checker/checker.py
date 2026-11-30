"""Core logic: check whether brackets in a string are balanced using a stack."""

from dataclasses import dataclass
from typing import Optional

from .stack import Stack

DEFAULT_PAIRS = {")": "(", "]": "[", "}": "{"}


@dataclass(frozen=True)
class Result:
    """Outcome of a check.

    balanced -- True if every bracket is correctly matched.
    index    -- 0-based position of the first problem (None if balanced).
    char     -- the offending character (None if balanced).
    reason   -- human-readable explanation.
    """

    balanced: bool
    index: Optional[int] = None
    char: Optional[str] = None
    reason: str = "Brackets are balanced"

    def __bool__(self):
        return self.balanced


def check(text, pairs=None):
    """Check `text` and report the first error found.

    Algorithm (O(n) time, O(n) worst-case space):
      1. Scan left to right.
      2. Opening bracket  -> push (bracket, position) on the stack.
      3. Closing bracket  -> stack empty? error (nothing to close).
                             top does not match? error (wrong type).
                             otherwise pop.
      4. After the scan, a non-empty stack means unclosed brackets.
    Characters that are not brackets are ignored.
    """
    pairs = pairs or DEFAULT_PAIRS
    openers = set(pairs.values())
    stack = Stack()

    for i, ch in enumerate(text):
        if ch in openers:
            stack.push((ch, i))
        elif ch in pairs:
            if stack.is_empty():
                return Result(False, i, ch, f"Unexpected closing '{ch}' at index {i}: nothing to close")
            top, top_i = stack.pop()
            if top != pairs[ch]:
                return Result(
                    False, i, ch,
                    f"Mismatch at index {i}: '{ch}' closes '{top}' opened at index {top_i}",
                )

    if not stack.is_empty():
        top, top_i = stack.peek()
        return Result(False, top_i, top, f"Unclosed '{top}' opened at index {top_i}")
    return Result(True)


def is_balanced(text, pairs=None):
    """Return True if all brackets in `text` are balanced."""
    return check(text, pairs).balanced


def trace(text, pairs=None):
    """Yield (index, char, action, stack_contents) for each bracket - handy for learning/demos."""
    pairs = pairs or DEFAULT_PAIRS
    openers = set(pairs.values())
    stack = Stack()
    for i, ch in enumerate(text):
        if ch in openers:
            stack.push(ch)
            yield i, ch, "push", list(stack._items)
        elif ch in pairs:
            if stack.is_empty() or stack.peek() != pairs[ch]:
                yield i, ch, "ERROR", list(stack._items)
                return
            stack.pop()
            yield i, ch, "pop", list(stack._items)
