import app.regex_ast.ast as AST


def backtrack_Concat_node(
    input_line: str, index_in_line: int, node: AST.Concat
) -> tuple[bool, int]:
    current_index = index_in_line
    for part in node.parts:
        if isinstance(part, AST.Literal):
            node_matches = backtrack_Literal_node(
                input_line, current_index, part
            )
            current_index += 1
            if not node_matches:
                return False, current_index
        elif isinstance(part, AST.CharClass):
            node_matches = backtrack_CharClass_node(
                input_line, current_index, part
            )
            current_index += 1
            if not node_matches:
                return False, current_index
        else:
            raise RuntimeError(f"Unhandled part type in Concat: {type(part)}")
    return True, current_index


def backtrack_Literal_node(
    input_line: str, index_in_line: int, node: AST.Literal
) -> bool:
    if index_in_line >= len(input_line):
        return False
    return input_line[index_in_line] == node.char


def backtrack_CharClass_node(
    input_line: str, index_in_line: int, node: AST.CharClass
) -> bool:
    if index_in_line >= len(input_line):
        return False
    if (input_line[index_in_line] in node.chars) == node.negated:
        return False
    return True


# FIXME: Alternate, Plus, Question, Capture, Wildcard, Capture, Backref
