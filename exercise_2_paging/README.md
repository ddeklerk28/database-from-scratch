# Exercise 2 — Paging

## Goal

Build a `Pager` class that is the **only** thing allowed to touch the file.
All file I/O goes through `get_page(n)` and `write_page(n, data)`. No one
else should know or care about byte offsets, seeks, or how pages are stored.

## Concepts this teaches

- **Abstraction**: the Pager hides file details; the caller just thinks about
  pages (page 0, page 1, page 2, ...)
- **Fixed-size pages**: DB engines use fixed-size pages (4096 bytes is standard)
  because random access via `offset = page_number * PAGE_SIZE` is O(1)
- **Page allocation**: pages must be allocated contiguously (you can't write
  page 2 if page 1 doesn't exist yet)
- **Separation of concerns**: once you have a Pager, later exercises can layer
  a HeapFile on top that packs *records* into pages, and then a B-tree on top
  that packs *nodes* into pages — the Pager doesn't care what's inside

## What to build

The `Pager` class in `pager.py` has these methods:

- **`__init__(path)`** — open or create a paged file
- **`get_page(n)`** — return PAGE_SIZE bytes from page n
- **`write_page(n, data)`** — write PAGE_SIZE bytes to page n (allocate if needed)
- **`allocate_page()`** — allocate a new empty page, return its page number
- **`num_pages()`** — return how many pages exist
- **`close()`** — close the file

## Hints

- The file is just a sequence of PAGE_SIZE byte chunks, numbered 0, 1, 2, ...
  Page n always starts at byte offset `n * PAGE_SIZE`.
- When the file doesn't exist, start with `_num_pages = 0`. When reopening,
  calculate `_num_pages = file_size / PAGE_SIZE`.
- `write_page(0, data)` on a fresh file creates page 0 automatically.
- `write_page(2, data)` when pages 0 and 1 don't exist is an error — raise
  `ValueError("cannot skip pages")`. This keeps the file compact.
- An empty allocated page is just `b'\x00' * PAGE_SIZE`.

## Check yourself

```bash
python3 -m unittest test_pager.py -v
```

All 11 tests should pass. The key test is `test_pages_persist_after_reopen` —
that's where you'll catch bugs if you forget to flush or incorrectly track
`_num_pages`.
