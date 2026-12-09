from collections import defaultdict

from tokenizer import tokenize


def build_vocab_index(entries):
    index = defaultdict(list)

    for entry in entries:
        phrase = tuple(tokenize(entry))

        if phrase:
            index[phrase[0]].append(phrase)

    return {
        word: sorted(set(phrases), key=len, reverse=True)
        for word, phrases in index.items()
    }

def find_match(tokens, position, index):
    for phrase in index.get(tokens[position], ()):
        end = position + len(phrase)

        if tuple(tokens[position:end]) == phrase:
            return phrase

    return None

def find_unknown_tokens(text, known_entries):
    index = build_vocab_index(known_entries)
    tokens = tokenize(text)

    unknown = []
    seen = set()

    i = 0
    while i < len(tokens):
        matches = index.get(tokens[i], ())

        match = next(
            (
                phrase
                for phrase in matches
                if tuple(tokens[i:i + len(phrase)]) == phrase
            ),
            None,
        )

        if match:
            i += len(match)
            continue

        word = tokens[i]

        if word not in seen:
            unknown.append(word)
            seen.add(word)

        i += 1

    return unknown