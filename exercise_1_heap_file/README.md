# Exercise 1 — Fixed-Length Record Heap File

## Goal

Build a file-backed "table" of fixed-size records with no indexing at all —
just append and read-by-position. This is the simplest possible storage
engine, and it's the foundation everything else in this project builds on.

## Concepts this teaches

- Why fixed-width records make random access O(1): `offset = header_size + index * record_size`
- Packing/unpacking binary data with `struct`
- The difference between a record's **logical index** (0, 1, 2, ...) and its
  **byte offset** in the file
- A minimal file header (magic bytes + record count) — every real DB file
  format starts with something like this

## What to build

Open `heap_file.py`. There's a `HeapFile` class with method stubs. Fill in
the `TODO`s. Don't look at later exercises yet — the point is to feel the
offset arithmetic yourself.

Record format for this exercise (already defined as `RECORD_FORMAT`):

```
id:      unsigned int   (4 bytes)
name:    32-byte string
balance: double         (8 bytes)
```

File layout:

```
[ header (magic + record_count) ][ record 0 ][ record 1 ][ record 2 ] ...
```

## Hints

- `struct.calcsize(fmt)` gives you the byte size of a format string — use it,
  don't hardcode sizes.
- Open the file in `'r+b'` mode if it exists, `'w+b'` if you're creating it.
  You'll need both read and write.
- After appending, you need to update the record count in the header. Think
  about whether you re-read the whole header or just seek to the count field.
- `str.encode()` / `bytes.decode()` for the name field — watch out for the
  fixed-width padding `struct` does with `Ns` format codes (trailing null bytes).

## Check yourself

```bash
python3 -m unittest test_heap_file.py -v
```

All tests should pass, including the "reopen the file and data is still
there" test — that one catches people who only update state in memory and
forget to flush/persist the header.
