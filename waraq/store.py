import sqlite3

SCHEMA = """
CREATE TABLE IF NOT EXISTS vocab (
    id              INTEGER PRIMARY KEY,
    word            TEXT,
    transliteration TEXT,
    gloss           TEXT,
    root            TEXT,
    pos             TEXT,
    grammar_point   TEXT,
    related_to      INTEGER REFERENCES vocab(id),
    date_learned    DATE,
    source          TEXT,
    CHECK (word IS NOT NULL OR grammar_point IS NOT NULL)
);

CREATE UNIQUE INDEX IF NOT EXISTS idx_vocab_label_source
ON vocab(COALESCE(word, grammar_point), source);

CREATE TABLE IF NOT EXISTS vocab_tag (
    vocab_id INTEGER NOT NULL REFERENCES vocab(id),
    tag      TEXT NOT NULL,
    PRIMARY KEY (vocab_id, tag)
);
"""


def get_conn(db_path: str) -> sqlite3.Connection:
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    conn.executescript(SCHEMA)
    return conn


def get_known_transliterations(
    conn: sqlite3.Connection,
    tag: str | None = None,
    before_date: str | None = None,
) -> list[str]:
    sql = """
        SELECT v.transliteration
        FROM vocab AS v
    """

    conditions = [
        "v.transliteration IS NOT NULL",
        "TRIM(v.transliteration) != ''",
    ]
    params = []

    if tag is not None:
        sql += """
            JOIN vocab_tag AS vt
                ON vt.vocab_id = v.id
        """
        conditions.append("vt.tag = ?")
        params.append(tag)

    if before_date is not None:
        conditions.append("v.date_learned < ?")
        params.append(before_date)

    sql += " WHERE " + " AND ".join(conditions)
    sql += " ORDER BY v.date_learned, v.id"

    rows = conn.execute(sql, params).fetchall()

    return [row["transliteration"] for row in rows]
