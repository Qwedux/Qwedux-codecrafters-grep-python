import app.regex_ast.ast as AST
from app.engine.backtrack import backtrack_Concat_node

def try_match(input_line: str, root_ast_node: AST.Concat) -> bool:
    try:
        if root_ast_node.match_start:
            does_match, match_end_index = backtrack_Concat_node(input_line, 0, root_ast_node)
            if root_ast_node.match_end and match_end_index != len(input_line):
                return False
            return does_match
        for start_index in range(len(input_line)):
            does_match, match_end_index = backtrack_Concat_node(input_line, start_index, root_ast_node)
            if root_ast_node.match_end and match_end_index != len(input_line):
                continue
            if does_match:
                return True
        return False
    except Exception as e:
        raise RuntimeError(f"Error during matching: {e}")