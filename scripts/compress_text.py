
import re

def compress_text(text):
    """Remove redundant whitespace without changing meaning."""
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()


if __name__ == "__main__":
    sample = """
    This is an example.


    Text with unnecessary spacing.
    """

    print(compress_text(sample))
