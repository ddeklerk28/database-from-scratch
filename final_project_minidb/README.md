# Final Project — MiniDB (not scaffolded yet)

## Goal
Wrap exercise 7's on-disk B-tree as a small key-value store backed by a
single `.db` file:

```python
db = MiniDB("my.db")
db.set("foo", "bar")
db.get("foo")       # "bar"
db.delete("foo")    # optional -- only if you did B-tree delete
for k, v in db.scan("a", "m"):  # range scan
    ...
```

## Stretch goals (pick what's interesting)
- **Free-page list**: reuse page numbers freed by splits/deletes instead of
  growing the file forever
- **Convert to a B+tree**: move all values into leaves, link leaves together
  in a chain — this is what SQLite/Postgres/MySQL actually use, and it makes
  range scans trivial (walk the leaf chain instead of an in-order traversal)
- **Minimal WAL**: append-only log of writes, replayed on startup after a
  crash, for durability
- **Graphviz dump**: render the tree structure as you insert, to *see*
  splits happening
- **Compare against `sqlite3`**: same workload, compare file size / behavior
