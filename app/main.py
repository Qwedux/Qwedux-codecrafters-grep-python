import app.regex_ast.ast as AST
import sys
from app.regex_ast.parse_pattern import parse_pattern
from app.engine.backtrack import backtrack_Concat_node
# import pyparsing - available if you need it!
# import lark - available if you need it!


def match_pattern(input_line, pattern):
    root_ast_node = parse_pattern(pattern)

    try:
        assert isinstance(root_ast_node, AST.Concat)
        return backtrack_Concat_node(input_line, 0, root_ast_node)
    except Exception as e:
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
