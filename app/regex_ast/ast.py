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


class Literal(Regex):
    """
    Holds a single character.
    """

    def __init__(self, char: str):
        self.char = char


class CharClass(Regex):
    """
    Matches character groups like [abc] or [a-z] or [^a-z], or just \\d for ascii digits or \\w for word characters.
    """

    def __init__(self, chars: set[str], negated: bool = False):
        self.chars = chars
        self.negated = negated


class Alternate(Regex):
    """
    Matches one of the options in (x|y|z|...)
    """

    def __init__(self, options: list[Regex]):
        self.options = options


class Plus(Regex):
    """
    Matches one or more repetitions of the inner pattern.
    """

    def __init__(self, inner: Regex):
        self.inner = inner


class Question(Regex):
    """
    Matches zero or one repetitions of the inner pattern.
    """

    def __init__(self, inner: Regex):
        self.inner = inner


class Wildcard(Regex):
    """
    Matches any single character.
    """

    def __init__(self):
        pass


class Capture(Regex):
    """
    Captures the inner pattern for backreferencing later.
    """

    def __init__(self, inner: Regex):
        self.inner = inner


class Backref(Regex):
    """
    Matches a previously captured group.
    """

    def __init__(self, index: int):
        self.index = index
