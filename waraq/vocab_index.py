from collections import defaultdict
from collections.abc import Iterable

from tokenizer import tokenize


Phrase = tuple[str, ...]
VocabIndex = dict[str, list[Phrase]]


def build_vocab_index(entries: Iterable[str]) -> VocabIndex:
    index: dict[str, list[Phrase]] = defaultdict(list)

    for entry in entries:
        phrase = tuple(tokenize(entry))

        if phrase and phrase not in index[phrase[0]]:
            index[phrase[0]].append(phrase)

    # Longest expressions must be checked first.
    return {
        first_token: sorted(phrases, key=len, reverse=True)
        for first_token, phrases in index.items()
    }
