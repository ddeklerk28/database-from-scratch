# Exercise 5 — B-tree Invariant Harness (not scaffolded yet)

## Goal
A test harness that inserts random keys into your exercise 4 tree and
checks it's still a valid B-tree, not just that individual operations "look"
right.

## Checks to write
- Every key you inserted is findable via `search`
- Keys within a node are sorted
- Every leaf is at the same depth
- Node key counts stay within `[min, max]` bounds for the chosen order
  (except the root, which is allowed fewer keys)

This kind of property-based check matters more here than in exercise 1-3 —
tree bugs are easy to introduce and easy to miss by eyeballing a few
manual inserts.
