import app.regex_ast.ast as AST
from app.engine.backtrack import backtrack_Concat_node

def try_match(input_line: str, root_ast_node: AST.Concat) -> bool:
    try:
        for start_index in range(len(input_line)):
            if backtrack_Concat_node(input_line, start_index, root_ast_node):
                return True
        return False
    except Exception as e:
        raise RuntimeError(f"Error during matching: {e}")