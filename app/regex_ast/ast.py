class Regex:
    pass


class Concat(Regex):
    """
    The individual parts must appear in sequence.
    """

    def __init__(
        self,
        parts: list[Regex],
        match_start: bool = False,
        match_end: bool = False,
    ):
        self.parts = parts
        self.match_start = match_start
        self.match_end = match_end

    def add_part(self, part: Regex):
        self.parts.append(part)

    def __repr__(self) -> str:
        return f"Concat(parts={self.parts.__repr__()}, match_start={self.match_start}, match_end={self.match_end})"


class Literal(Regex):
    """
    Holds a single character.
    """

    def __init__(self, char: str):
        self.char = char

    def __repr__(self) -> str:
        return f"Literal(char={self.char!r})"


class CharClass(Regex):
    """
    Matches character groups like [abc] or [a-z] or [^a-z], or just \\d for ascii digits or \\w for word characters.
    """

    def __init__(self, chars: set[str], negated: bool = False):
        self.chars = chars
        self.negated = negated

    def __repr__(self) -> str:
        return f"CharClass(chars={self.chars!r}, negated={self.negated})"


class Alternate(Regex):
    """
    Matches one of the options in (x|y|z|...)
    """

    def __init__(self, options: list[Concat]):
        self.options = options

    def add_option(self, option: Concat):
        self.options.append(option)
    
    def __repr__(self) -> str:
        return f"Alternate(options={self.options.__repr__()})"


class Plus(Regex):
    """
    Matches one or more repetitions of the inner pattern.
    """

    def __init__(self, inner: Regex):
        self.inner = inner

    def __repr__(self) -> str:
        return f"Plus(inner={self.inner.__repr__()})"


class Question(Regex):
    """
    Matches zero or one repetitions of the inner pattern.
    """

    def __init__(self, inner: Regex):
        self.inner = inner

    def __repr__(self) -> str:
        return f"Question(inner={self.inner.__repr__()})"


class Wildcard(Regex):
    """
    Matches any single character.
    """

    def __init__(self):
        pass

    def __repr__(self) -> str:
        return "Wildcard()"


class Backref(Regex):
    """
    Matches a previously captured group.
    """

    def __init__(self, index: int):
        self.index = index

    def __repr__(self) -> str:
        return f"Backref(index={self.index})"