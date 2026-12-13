def word_count(text):
    r"""Return the number of whitespace-separated words in text.

    >>> word_count("hello world")
    2
    >>> word_count("  spaced\tout\nwords  ")
    3
    >>> word_count("")
    0
    """
    return len(text.split())
