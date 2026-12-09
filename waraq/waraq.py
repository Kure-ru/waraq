from store import get_conn, get_known_transliterations
from vocab_index import build_vocab_index
from validator import find_unknown_tokens


conn = get_conn("waraq.db")

try:
    entries = get_known_transliterations(conn, tag="a")
    vocab_index = build_vocab_index(entries)

    unknown = find_unknown_tokens(
        "3aslema mara7be bik chnowa",
        vocab_index,
    )

    print(unknown)
finally:
    conn.close()