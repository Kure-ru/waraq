import string

EDGE_CHARS = (
    string.punctuation.replace("-", "")
    + "،؟…«»“”‘’"
    + string.whitespace
)


def normalize(token: str) -> str:
    return token.lower().strip(EDGE_CHARS)


def tokenize(text: str) -> list[str]:
    return [
        cleaned
        for token in text.split()
        if (cleaned := normalize(token))
    ]
