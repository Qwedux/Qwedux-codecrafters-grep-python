import app.regex_ast.ast as AST
import sys
from app.regex_ast.parse_pattern import parse_concat_node
from app.engine.main_loop import try_match
# import pyparsing - available if you need it!
# import lark - available if you need it!


def match_pattern(input_line, pattern):
    root_ast_node, _ = parse_concat_node(pattern)
    print(f"Parsed AST: {root_ast_node}", file=sys.stderr)
    assert isinstance(root_ast_node, AST.Concat)
    try:
        return try_match(input_line, root_ast_node)
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        raise RuntimeError(f"Error matching pattern: {e}")


def main():
    pattern = sys.argv[2]
    input_line = sys.stdin.read()

    if sys.argv[1] != "-E":
        print("Expected first argument to be '-E'")
        exit(1)

    # You can use print statements as follows for debugging, they'll be visible when running tests.
    print("Logs from your program will appear here!", file=sys.stderr)

    # Uncomment this block to pass the first stage
    if match_pattern(input_line, pattern):
        exit(0)
    else:
        exit(1)


if __name__ == "__main__":
    main()
