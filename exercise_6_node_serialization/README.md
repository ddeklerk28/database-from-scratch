# Exercise 6 — Serializing a Node to a Page (not scaffolded yet)

## Goal
Pack a B-tree node (from exercise 4) into the page format (from exercises
2/3). The key conceptual jump: a child "pointer" stops being a Python object
reference and becomes a **page number**.

## Format sketch
```
[ is_leaf: bool ][ num_keys: uint ]
[ keys ... ]
[ children: page numbers (internal) OR values (leaf) ]
```

## Concepts
- In-memory pointers vs. on-disk pointers (page numbers) — this is the
  "pointer swizzling" problem in miniature
- Round-tripping: serialize a node, deserialize it, assert equality
