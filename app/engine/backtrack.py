import app.regex_ast.ast as AST


def backtrack_Concat_node(
    input_line: str,
    index_in_line: int,
    node: AST.Concat,
    unprocessed_part_index: int = 0,
) -> tuple[bool, int]:
    current_index = index_in_line
    for part_index, part in enumerate(node.parts[unprocessed_part_index:]):
        # print(
        #     f"Backtracking Concat part {part} at index {current_index}, {input_line[current_index:]}"
        # )
        if isinstance(part, AST.Literal):
            # print(input_line)
            # print(f"Trying to match Literal {input_line[current_index]} at index {current_index} with char {part.char}")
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
                inside_matches, backtrack_result, final_index = execute_repetitions(
                    input_line,
                    current_index,
                    part.inner,
                    reps,
                    node,
                    unprocessed_part_index=unprocessed_part_index
                    + part_index
                    + 1,
                )
                # print(f"Question tried {reps} reps: {inside_matches}, {backtrack_result}, {final_index}")
                if not inside_matches:
                    continue
                if node.match_end and final_index != len(input_line):
                    continue
                if backtrack_result:
                    return True, final_index
            return False, current_index
        elif isinstance(part, AST.Plus):
            # Try all possible repetitions, starting from 1
            reps = 1
            while True:
                inside_matches, backtrack_result, final_index = (
                    execute_repetitions(
                        input_line,
                        current_index,
                        part.inner,
                        reps,
                        node,
                        unprocessed_part_index=unprocessed_part_index
                        + part_index
                        + 1,
                    )
                )
                if not inside_matches:
                    return False, current_index
                if node.match_end and final_index != len(input_line):
                    reps += 1
                    continue
                if backtrack_result:
                    return True, final_index
                reps += 1

        elif isinstance(part, AST.Wildcard):
            node_matches = backtrack_Wildcard_node(
                input_line, current_index, part
            )
            current_index += 1
            if not node_matches:
                return False, current_index
        elif isinstance(part, AST.Alternate):
            # print(f"Trying to match Alternate at index {current_index} with options {part.options}")
            for option in part.options:
                # print(f"Alternate option {option}")
                # print(input_line[current_index:])
                node_matches, new_index = backtrack_Concat_node(
                    input_line,
                    current_index,
                    option,
                )
                # print(f"Match result: {node_matches}, new index: {new_index}")
                if node_matches:
                    backtrack_result, final_index = backtrack_Concat_node(
                        input_line,
                        new_index,
                        node,
                        unprocessed_part_index=unprocessed_part_index
                        + part_index
                        + 1,
                    )
                    if backtrack_result:
                        return True, final_index
            return False, current_index
    return True, current_index


def execute_repetitions(
    line: str,
    index_in_line: int,
    node: AST.Regex,
    reps: int,
    concat_node: AST.Concat,
    unprocessed_part_index: int = 0,
) -> tuple[bool, bool, int]:
    current_index = index_in_line
    for _ in range(reps):
        if isinstance(node, AST.Literal):
            node_matches = backtrack_Literal_node(line, current_index, node)
            current_index += 1
            if not node_matches:
                return False, False, current_index
        elif isinstance(node, AST.CharClass):
            node_matches = backtrack_CharClass_node(line, current_index, node)
            current_index += 1
            if not node_matches:
                return False, False, current_index
        elif isinstance(node, AST.Concat):
            node_matches, new_index = backtrack_Concat_node(
                line, current_index, node
            )
            if not node_matches:
                return False, False, current_index
            current_index = new_index
        elif isinstance(node, AST.Wildcard):
            node_matches = backtrack_Wildcard_node(line, current_index, node)
            current_index += 1
            if not node_matches:
                return False, False, current_index
        elif isinstance(node, AST.Alternate):
            for option in node.options:
                node_matches, new_index = backtrack_Concat_node(
                    line,
                    current_index,
                    AST.Concat([option]),
                )
                if node_matches:
                    inside_matches, backtrack_result, final_index = (
                        execute_repetitions(
                            line,
                            new_index,
                            node,
                            reps - 1,
                            concat_node,
                            unprocessed_part_index=unprocessed_part_index,
                        )
                    )
                    if not inside_matches:
                        return False, False, current_index
                    if backtrack_result:
                        return inside_matches, True, final_index
            return False, False, current_index

    backtrack_result, final_index = backtrack_Concat_node(
        line,
        current_index,
        concat_node,
        unprocessed_part_index=unprocessed_part_index,
    )
    return True, backtrack_result, final_index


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
