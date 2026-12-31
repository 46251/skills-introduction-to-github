from typing import Any


def sum_of_values(d: dict) -> int:
    """
    `d` maps keys to numbers. Return the sum of all values. An
    empty dictionary returns 0. Use values().
    """
    return sum(d.values())


def keys_with_max_value(d: dict) -> list:
    """
    `d` maps keys to numbers. Return a list of every key whose
    value equals the maximum value, in the dictionary's
    insertion order. An empty dictionary returns [].

    Example: keys_with_max_value({"a": 3, "b": 5, "c": 5})
             -> ["b", "c"]
    """
    m = []
    for key in d:
        if d[key] == max(d.values()):
            m.append(key)
    return m


def remove_where_value_below(d: dict, threshold: int) -> None:
    """
    Remove, in place, every entry of `d` whose value is less than
    `threshold`. Do not trigger a "changed size during
    iteration" error. Return nothing.
    """
    for key in list(d):
        if d[key] < threshold:
            del d[key]


def value_of(pair: tuple) -> Any:
    """
    Return the second element of a (key, value) pair.
    """
    return pair[1]


def items_by_value_desc(d: dict) -> list:
    """
    Return a list of (key, value) tuples ordered by value from
    largest to smallest. Entries with equal values must appear in
    ascending key order. Use two stable sorts: first
    sorted(d.items()), then sorted(..., key=value_of,
    reverse=True). `d` must not be modified.
    """
    result = sorted(d.items())
    return sorted(result, key = lambda item : item[1], reverse = True)
