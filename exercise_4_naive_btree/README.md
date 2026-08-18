# Exercise 4 — Naive In-Memory B-tree (not scaffolded yet)

## Goal
A plain B-tree (not B+tree) living entirely in memory: values can be stored
in internal nodes, not just leaves. Node = `keys[]` + `children[]` (or
`values[]` if leaf), with a chosen branching factor / order.

## Concepts
- Split-on-overflow: when a node exceeds its max key count, split it and
  push the median key up to the parent
- Root splits: the one case that grows the tree's height
- Search: at each node, find the child whose key range contains the target

This is the core algorithmic piece — worth doing carefully with pen-and-paper
diagrams before coding, especially the split logic.

Delete (borrow-from-sibling / merge) is optional/stretch here — it's the
hardest part of B-trees and not required to get to the final project.
