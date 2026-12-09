#!/usr/bin/env python3

"""
vocab_cli.py — add one vocab (or grammar) entry to the known-vocab store.

Usage:
  python vocab_cli.py add --word "كتاب" --translit "kitab" --gloss "book" \
      --root "k-t-b" --pos noun --date-learned 2026-09-12 \
      --source "Assimil unit 3" --tags "ordering-coffee,introducing-yourself"

  python vocab_cli.py add --grammar-point "negating equational sentences (ma/laysa)" \
      --date-learned 2026-09-12 --source "teacher notes session 12" \
      --tags "introducing-yourself"

  python vocab_cli.py list --tag ordering-coffee
"""
import argparse
from waraq.insert import insert_vocab
from waraq.store import get_conn

def get_known_vocab(conn, tag=None, before_date=None):
        clauses, params = _build_filters(tag, before_date)

        join_clauses = "JOIN vocab_tag vt ON vt.vocab_id = v.id" if tag is not None else ""
        where_clauses = "WHERE " + " AND ".join(clauses) if clauses else ""

        sql = f"""
            SELECT *
            FROM vocab v
            {join_clauses}
            {where_clauses}
            ORDER BY v.date_learned
            """

        return conn.execute(sql, params).fetchall()

def _build_filters(tag, before_date):
    filters = [
        (tag, "vt.tag = ?"),
        (before_date, "v.date_learned < ?"),
    ]
    clauses = [frag for value, frag in filters if value is not None]
    params = [value for value, frag in filters if value is not None]
    return clauses, params

def cmd_add(args, conn):
    tags = [t.strip() for t in (args.tags or "").split(",") if t.strip()]

    vocab_id = insert_vocab(conn, word=args.word, translit=args.translit, gloss=args.gloss, root=args.root, pos=args.pos, grammar_point=args.grammar_point, related_to=args.related_to, date_learned=args.date_learned, source=args.source, tags=tags)

    if vocab_id is None:
        return

    label = args.word or args.grammar_point
    tag_str = f" [{', '.join(tags)}]" if tags else ""
    print(f"Added #{vocab_id}: {label}{tag_str}")


def cmd_list(args, conn):
    rows = get_known_vocab(conn, tag=args.tag, before_date=args.before_date)

    if not rows:
        print("No entries found.")
        return

    for row in rows:
        label = row["word"] or row["grammar_point"]
        gloss_str = f" - {row['gloss']}" if row["gloss"] else ""
        print(f"#{row['id']}: {label}{gloss_str}")



def main():
    parser = argparse.ArgumentParser(description="Known-vocab store CLI")
    parser.add_argument("--db", default="waraq.db", help="path to sqlite db file, default path is 'waraq.db'")

    sub = parser.add_subparsers(dest="command", required=True)
    p_add = sub.add_parser("add", help="add one vocab or grammar entry")

    p_add.add_argument("--word", help="word written in arabic script")
    p_add.add_argument("--translit", help="transliteration of word", dest="translit")
    p_add.add_argument("--gloss", help="meaning in English")
    p_add.add_argument("--root")
    p_add.add_argument("--pos")
    p_add.add_argument("--grammar-point", dest="grammar_point")
    p_add.add_argument("--date-learned", dest="date_learned")
    p_add.add_argument("--related-to", dest="related_to", type=int)
    p_add.add_argument("--source")
    p_add.add_argument("--tags", help="comma-separated, e.g 'ordering-coffee,introducing-yourself'")
    p_add.set_defaults(func=cmd_add)

    p_list = sub.add_parser("list", help="list entries, optionally by tag")
    p_list.add_argument("-t", "--tag")
    p_list.add_argument("-b", "--before-date", type=str, dest="before_date")
    p_list.set_defaults(func=cmd_list)

    args = parser.parse_args()
    conn = get_conn(args.db)
    args.func(args, conn)
    conn.close()

if __name__ == "__main__":
    main()



