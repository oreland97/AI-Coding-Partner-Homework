from fastmcp import FastMCP
import os

mcp = FastMCP("Custom Lorem Ipsum Server")

LOREM_IPSUM_PATH = os.path.join(os.path.dirname(__file__), "lorem-ipsum.md")


def _read_words(word_count: int) -> str:
    """Read the first `word_count` words from lorem-ipsum.md."""
    with open(LOREM_IPSUM_PATH, "r", encoding="utf-8") as f:
        content = f.read()
    # Remove markdown headings and split into individual words
    words = [w for w in content.split() if not w.startswith("#")]
    return " ".join(words[:word_count])


@mcp.resource("lorem-ipsum://text/{word_count}")
def lorem_ipsum_resource(word_count: int) -> str:
    """Resource URI that returns the first `word_count` words from lorem-ipsum.md.

    URI pattern: lorem-ipsum://text/{word_count}
    Example:     lorem-ipsum://text/50

    Resources are URIs that the AI client can read from (e.g., files, APIs).
    This resource exposes a slice of the lorem-ipsum text file as readable content.
    """
    return _read_words(word_count)


@mcp.tool()
def read(word_count: int = 30) -> str:
    """Read content from lorem-ipsum.md and return the requested number of words.

    Tools are actions the AI client can call to perform operations.
    This tool lets the client request a specific word count of lorem ipsum text
    by reading from the lorem-ipsum://text/{word_count} resource.

    Args:
        word_count: How many words to return (default: 30).

    Returns:
        The first `word_count` words from lorem-ipsum.md.
    """
    return _read_words(word_count)


if __name__ == "__main__":
    mcp.run()

