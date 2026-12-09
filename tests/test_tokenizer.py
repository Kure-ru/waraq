import pytest

from waraq.tokenizer import tokenize


def test_tokenize_basic_sentence():
    assert tokenize("3aslema! ena esmi Claire.") == [
        "3aslema",
        "ena",
        "esmi",
        "claire",
    ]


def test_tokenize_removes_edge_punctuation():
    assert tokenize("hello, 'world'! (test).") == [
        "hello",
        "world",
        "test",
    ]


def test_tokenize_lowercases_words():
    assert tokenize("Fransa TUNIS Claire") == [
        "fransa",
        "tunis",
        "claire",
    ]

def test_tokenize_preserves_duplicate_tokens():
    assert tokenize("ena ena behi ena") == [
        "ena",
        "ena",
        "behi",
        "ena",
    ]


def test_tokenize_preserves_original_order():
    assert tokenize("behi ena behi labes ena") == [
        "behi",
        "ena",
        "behi",
        "labes",
        "ena",
    ]

def test_tokenize_splits_on_whitespace():
    assert tokenize("ena\tbehi\nlabes   merci") == [
        "ena",
        "behi",
        "labes",
        "merci",
    ]


def test_tokenize_drops_punctuation_only_tokens():
    assert tokenize("ena ... !!! ؟؟ behi") == [
        "ena",
        "behi",
    ]


@pytest.mark.parametrize("text", ["", " ", "   ", "\n\t  "])
def test_tokenize_empty_or_whitespace_input(text):
    assert tokenize(text) == []


def test_tokenize_keeps_glued_slash_expression_as_one_token():
    assert tokenize("3aslema/mara7be") == [
        "3aslema/mara7be",
    ]


def test_tokenize_keeps_hyphen():
    assert tokenize("ena - behi") == [
        "ena",
        "-",
        "behi",
    ]
