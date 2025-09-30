import app.regex_ast.ast as AST


def parse_concat_node(
    pattern: str, start_index: int = 0
) -> tuple[AST.Concat, int]:
    """
    Parses a concatenation from the pattern string.

    Args:
        pattern (str): The pattern string to parse.
        start_index (int): Index to start parsing from.

    Returns:
        tuple[AST.Concat, int]: The parsed Concat node and next index.
    """

    index = start_index
    root_node = AST.Concat([])

    # Handle anchors at the beginning
    if index < len(pattern) and pattern[index] == "^":
        root_node.match_start = True
        index += 1

    while index < len(pattern):
        char = pattern[index]

        # Handle end anchor
        if char == "$" and index == len(pattern) - 1:
            root_node.match_end = True
            index += 1
            break

        element, index = parse_next_element(pattern, index)

        # Handle postfix operators (+ and ?)
        if index < len(pattern) and pattern[index] in "+?":
            operator = pattern[index]
            if operator == "+":
                element = AST.Plus(element)
            elif operator == "?":
                element = AST.Question(element)
            index += 1

        root_node.add_part(element)

    return root_node, index

def parse_until_terminator(pattern: str, index: int, terminators: set[str]) -> tuple[AST.Concat, int]:
    """
    Parses a concatenation from the pattern string until one of the terminator characters is encountered.

    Args:
        pattern (str): The pattern string to parse.
        index (int): Index to start parsing from.
        terminators (set[str]): Set of characters that terminate parsing.

    Returns:
        tuple[AST.Concat, int]: The parsed Concat node and next index.
    """

    root_node = AST.Concat([])

    while index < len(pattern):
        char = pattern[index]

        if char in terminators:
            break

        element, index = parse_next_element(pattern, index)

        # Handle postfix operators (+ and ?)
        if index < len(pattern) and pattern[index] in "+?":
            operator = pattern[index]
            if operator == "+":
                element = AST.Plus(element)
            elif operator == "?":
                element = AST.Question(element)
            index += 1

        root_node.add_part(element)

    return root_node, index 

def parse_next_element(pattern: str, index: int) -> tuple[AST.Regex, int]:
    """
    Parses the next single regex element from the pattern.

    Returns:
        tuple[AST.Regex, int]: The parsed element and next index.
    """
    if index >= len(pattern):
        raise RuntimeError("Unexpected end of pattern")

    char = pattern[index]

    if char == "[":
        return parse_character_group_node(pattern, index + 1)
    elif char == "(":
        # Parse capture group - terminates on ')'
        return parse_capture_group(pattern, index + 1)
    elif char == "\\":
        return parse_escape_sequence(pattern, index + 1)
    elif char == ".":
        # Wildcard - matches any character except newline
        wildcard = AST.Wildcard()
        return wildcard, index + 1
    else:
        # Regular literal character
        literal = AST.Literal(char)
        return literal, index + 1


def parse_escape_sequence(pattern: str, index: int) -> tuple[AST.Regex, int]:
    if index >= len(pattern):
        raise RuntimeError("Pattern ends with a single backslash")

    char = pattern[index]

    if char == "d":
        char_class = AST.CharClass(set("0123456789"))
        return char_class, index + 1
    elif char == "w":
        char_class = AST.CharClass(
            set(
                "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789_"
            )
        )
        return char_class, index + 1
    elif char.isdigit():
        backref = AST.Backref(int(char))
        return backref, index + 1
    elif char == "\\":
        literal = AST.Literal("\\")
        return literal, index + 1
    else:
        # Treat as literal escaped character
        literal = AST.Literal(char)
        return literal, index + 1


def parse_character_group_node(
    pattern: str, index: int
) -> tuple[AST.CharClass, int]:
    """
    Parses a character group from the pattern string starting at the given index.

    Args:
        pattern (str): The pattern string.
        start_index (int): The index to start parsing from (should point to the '[' character).

    Returns:
        tuple[AST.CharClass, int]: A tuple containing the parsed CharClass object and the index of the character after the closing ']'.
    """
    if index >= len(pattern):
        raise RuntimeError("Unterminated character class")

    if pattern[index] == "^":
        negated = True
        index += 1
    else:
        negated = False

    char_set = set()
    while index < len(pattern):
        char = pattern[index]
        if char == "]":
            index += 1
            break
        char_set.add(char)
        index += 1

    return AST.CharClass(char_set, negated), index

def parse_capture_group(
    pattern: str, index: int
) -> tuple[AST.Alternate, int]:
    """
    Parses a character group from the pattern string starting at the given index.

    Args:
        pattern (str): The pattern string.
        start_index (int): The index to start parsing from (should point to the '[' character).

    Returns:
        tuple[AST.CharClass, int]: A tuple containing the parsed CharClass object and the index of the character after the closing ']'.
    """

    node = AST.Alternate([])
    while index < len(pattern):
        if pattern[index] == ")":
            return node, index + 1
        current_option = AST.Concat([])
        while index < len(pattern):
            if pattern[index] == "|":
                index += 1
                break
            if pattern[index] == ")":
                break
            element, index = parse_next_element(pattern, index)

            # Handle postfix operators (+ and ?)
            if index < len(pattern) and pattern[index] in "+?":
                operator = pattern[index]
                if operator == "+":
                    element = AST.Plus(element)
                elif operator == "?":
                    element = AST.Question(element)
                index += 1

            current_option.add_part(element)

        node.add_option(current_option)

    raise RuntimeError("Unterminated capture group")