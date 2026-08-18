# Exercise 7 — On-Disk B-tree (not scaffolded yet)

## Goal
Rewire exercise 4's search/insert so every node access goes through
`pager.get_page(n)` (exercise 2) instead of an in-memory reference, using
the serialization format from exercise 6.

## The hard part: root splits on disk
When the root splits, the tree grows a level. You need:
1. Allocate a new page number for one half of the split
2. Write both halves as pages
3. Allocate yet another new page number for the *new* root
4. Update a fixed "header page" (e.g. page 0) to record which page number
   is currently the root

This is essentially what SQLite's `btree.c` does — worth reading afterward
to compare your approach.
