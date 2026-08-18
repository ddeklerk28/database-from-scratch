# B-tree From Scratch

Learning project: build a file-backed B-tree from the ground up, one concept
at a time, then combine everything into a tiny working database file format.

No external dependencies — everything uses the Python standard library
(`struct`, `os`, `unittest`) so there's nothing to install.

## Roadmap

**Track A — storage mechanics**
1. `exercise_1_heap_file/` — fixed-length records, offset math, append/read
2. `exercise_2_paging/` — group records into fixed-size pages via a `Pager`
3. `exercise_3_slotted_pages/` — variable-length records within a page

**Track B — tree mechanics (in memory)**
4. `exercise_4_naive_btree/` — in-memory B-tree: search, insert, node splits
5. `exercise_5_btree_harness/` — property tests / invariant checks for the tree

**Track C — merge them**
6. `exercise_6_node_serialization/` — pack a B-tree node into a page (pointers become page numbers)
7. `exercise_7_disk_btree/` — search/insert operating on pages via the Pager, including root splits

**Final project**
- `final_project_minidb/` — `MiniDB` : `set` / `get` / range scan backed by a single `.db` file.
  Stretch goals: free-page reuse, convert to a B+tree (values only in leaves, linked leaves), a minimal WAL.

## How to work through each exercise

Each exercise folder has:
- `README.md` — the goal, the concepts it's teaching, and hints
- a skeleton `.py` file with method signatures + docstrings + `TODO`s (no solution)
- a `test_*.py` file you run to check yourself

Run tests for an exercise with:

```bash
python3 -m unittest exercise_1_heap_file/test_heap_file.py -v
```

Only exercise 1 is scaffolded right now — the rest get filled in as we go so
the later exercises can build on decisions you actually made in the earlier
ones (e.g. exercise 2's page format will reuse your exercise 1 record format).
