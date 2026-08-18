# Exercise 3 — Slotted Pages (not scaffolded yet)

## Goal
Support variable-length records within a fixed-size page: records grow from
the front of the page, a slot array (offsets into the page) grows from the
back, and the gap between them is free space.

## Concepts
- How real engines (Postgres, SQLite) fit variable-length rows into
  fixed-size pages
- Free-space tracking within a page
- Slot indirection: a record's "address" becomes (page_number, slot_number)
  instead of a raw byte offset — this indirection is what later lets you
  move a record within a page without updating every pointer to it

Scaffolded after exercise 2 — it builds directly on the `Pager`.
