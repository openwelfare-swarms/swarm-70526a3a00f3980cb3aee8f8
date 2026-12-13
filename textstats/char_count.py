def char_count(text: str) -> int:
    """Count characters, including spaces and newlines.

    >>> char_count("hi there")
    8
    >>> char_count("")
    0
    >>> char_count("a\\nb")
    3
    """
    return len(text)
