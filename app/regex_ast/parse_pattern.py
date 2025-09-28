import app.regex_ast.ast as AST


def parse_pattern(pattern: str) -> AST.Regex:
    """
    Parses a pattern string into an AST Regex object.

    Args:
        pattern (str): The pattern string to parse.

    Returns:
        AST.Regex: The parsed AST Regex object.
    """

    index = 0
    root_node = AST.Concat([])
    while index < len(pattern):
        char = pattern[index]

        if index == 0 and char == "^":
            root_node.match_start = True
            index += 1
            continue
        if index == len(pattern) - 1 and char == "$":
            root_node.match_end = True
            index += 1
            continue
        
        if char == "[":
            char_class, new_index = parse_character_group(pattern, index + 1)
            index = new_index
            root_node.add_part(char_class)
        elif char == "\\":
            if index + 1 >= len(pattern):
                raise RuntimeError("Pattern ends with a single backslash")
            next_char = pattern[index + 1]
            if next_char == "d":
                char_class = AST.CharClass(set("0123456789"))
                root_node.add_part(char_class)
                index += 2
            elif next_char == "w":
                char_class = AST.CharClass(
                    set("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789_")
                )
                root_node.add_part(char_class)
                index += 2
            elif next_char.isdigit():
                backref = AST.Backref(int(next_char))
                root_node.add_part(backref)
                index += 2
            elif next_char == "\\":
                literal = AST.Literal("\\")
                root_node.add_part(literal)
                index += 2
        # FIXME alternate (|) is missing
        # FIXME plus (+) is missing
        # FIXME question mark (?) is missing
        # FIXME wildcard (.) is missing
        # FIXME capture groups () are missing
        else:
            literal = AST.Literal(char)
            root_node.add_part(literal)
            index += 1
    return root_node


def parse_character_group(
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
