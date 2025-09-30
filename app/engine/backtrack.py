import app.regex_ast.ast as AST


def backtrack_Concat_node(
    input_line: str,
    index_in_line: int,
    node: AST.Concat,
    unprocessed_part_index: int = 0,
) -> tuple[bool, int]:
    current_index = index_in_line
    for part_index, part in enumerate(node.parts[unprocessed_part_index:]):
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
        elif isinstance(part, AST.Question):
            for reps in (0, 1):
                node_matches, new_index = execute_repetitions(
                    input_line, current_index, part.inner, reps
                )
                if not node_matches:
                    break
                backtrack_result, final_index = backtrack_Concat_node(
                    input_line,
                    new_index,
                    node,
                    unprocessed_part_index=unprocessed_part_index + part_index + 1,
                )
                if backtrack_result:
                    return True, final_index
            return False, current_index
        elif isinstance(part, AST.Plus):
            # Try all possible repetitions, starting from 1
            reps = 1
            while True:
                node_matches, new_index = execute_repetitions(
                    input_line, current_index, part.inner, reps
                )
                if not node_matches:
                    break
                backtrack_result, final_index = backtrack_Concat_node(
                    input_line,
                    new_index,
                    node,
                    unprocessed_part_index=unprocessed_part_index + part_index + 1,
                )
                if backtrack_result:
                    return True, final_index
                reps += 1
            return False, current_index
        elif isinstance(part, AST.Wildcard):
            node_matches = backtrack_Wildcard_node(
                input_line, current_index, part
            )
            current_index += 1
            if not node_matches:
                return False, current_index
    return True, current_index


def execute_repetitions(
    line: str, index_in_line: int, node: AST.Regex, reps: int
) -> tuple[bool, int]:
    current_index = index_in_line
    for _ in range(reps):
        if isinstance(node, AST.Literal):
            node_matches = backtrack_Literal_node(line, current_index, node)
            current_index += 1
            if not node_matches:
                return False, current_index
        elif isinstance(node, AST.CharClass):
            node_matches = backtrack_CharClass_node(line, current_index, node)
            current_index += 1
            if not node_matches:
                return False, current_index
        elif isinstance(node, AST.Concat):
            node_matches, new_index = backtrack_Concat_node(
                line, current_index, node
            )
            if not node_matches:
                return False, current_index
            current_index = new_index
        elif isinstance(node, AST.Wildcard):
            node_matches = backtrack_Wildcard_node(line, current_index, node)
            current_index += 1
            if not node_matches:
                return False, current_index

    return True, current_index

def backtrack_Wildcard_node(
    input_line: str, index_in_line: int, node: AST.Wildcard
) -> bool:
    if index_in_line >= len(input_line):
        return False
    return input_line[index_in_line] != "\n"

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
