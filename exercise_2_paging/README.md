# Exercise 2 — Paging (not scaffolded yet)

## Goal
Introduce a fixed `PAGE_SIZE` (e.g. 4096 bytes, like real engines) and a
`Pager` class that is the *only* thing allowed to touch the file:
`get_page(n)` / `write_page(n, data)`. Pack several fixed-length records
(reuse your format from exercise 1) into each page, with a small page header
(`num_records`).

## Concepts
- Why DBs read/write in page-sized units instead of per-record
- Separating "how records are laid out" (page format) from "how pages get
  to/from disk" (Pager)
- Page number vs. byte offset (`offset = page_number * PAGE_SIZE`)

We'll scaffold this one together once exercise 1 is solid — it reuses
decisions from your `heap_file.py` (record format, struct packing style).
