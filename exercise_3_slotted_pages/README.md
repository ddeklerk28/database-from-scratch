# Exercise 3 — Slotted Pages

## Goal

Support variable-length records within a single fixed-size page (`PAGE_SIZE`
bytes, same constant as exercise 2). This is the piece that makes real
records — a name that's 5 characters or 50 — fit into fixed-size pages
without wasting space or hardcoding a max length.

## Why exercise 1's approach doesn't work here

In exercise 1 every record was exactly 44 bytes, so `offset = index *
RECORD_SIZE` was all the addressing you needed. That breaks the moment
records vary in size — there's no fixed multiplier anymore. The fix used by
essentially every real storage engine is a **slot array**: a small,
fixed-size table of `(offset, length)` pairs living inside the page, one
entry per record. The record's "address" becomes its **slot number**, not a
byte offset — a level of indirection that's the whole trick.

## The layout

```
[ header: num_slots, free_space_start ]
[ record 0 ][ record 1 ][ record 2 ]  -->            (grows forward)
                 ... free space ...
   <--  [ slot 2 ][ slot 1 ][ slot 0 ]                (grows backward)
                                            ends at PAGE_SIZE
```

- Records are appended one after another starting right after the header.
  `free_space_start` tracks where the next one goes.
- Slots grow backward from the very end of the page. Slot 0 occupies the
  last 4 bytes of the page, slot 1 the 4 bytes before that, and so on.
- Whatever's unused in the middle is free space. Once a new record plus its
  new slot entry can't both fit in that gap, the page is full.

(Postgres does this with the two directions swapped — line pointers grow
forward, tuples grow backward from the end. Doesn't matter which way you
pick; the "two arrays converging on a shrinking middle" idea is the point.)

## What to build

Open `slotted_page.py`. The `SlottedPage` class wraps one page's raw bytes
and exposes:

- **`create_empty()`** — a fresh page with `num_slots=0`
- **`insert(record_bytes)`** — store a variable-length blob, return its slot number
- **`read(slot_number)`** — get the raw bytes back for a slot
- **`free_space()`** — how much room is left
- **`to_bytes()`** — the page's raw bytes, ready to hand to `Pager.write_page()`

Note this class takes raw `bytes` in and out — it doesn't know or care if
what's inside is a name+balance record like exercise 1, or (later) a B-tree
node. That's deliberate: the slotted page only manages *where* things are
stored, not *what* they are.

## Hints

- `_slot_byte_offset(i)` — slot `i` starts at `PAGE_SIZE - (i+1) * SLOT_SIZE`.
  Work this out on paper for slots 0, 1, 2 with a small PAGE_SIZE if it's not
  clicking.
- `free_space()` should NOT account for the new record you're about to
  insert — that check belongs in `insert()`, comparing
  `len(record_bytes) + SLOT_SIZE` against the current free space.
- A record's slot number is just "how many slots existed before this
  insert" — you don't need to search for a free slot, slots are only ever
  appended.
- This exercise doesn't implement delete — a deleted slot leaving a "hole"
  that later needs reclaiming is a real complication real engines handle
  with tombstones/vacuum, and it's optional/stretch here.

## Check yourself

```bash
python3 -m unittest test_slotted_page.py -v
python3 -m unittest test_integration_with_pager.py -v
```

The second file is the interesting one — it loads your actual `Pager` from
`../exercise_2_paging/pager.py` and proves a `SlottedPage` really does
round-trip through a file on disk. This is the first moment two exercises
in this project literally plug into each other.
