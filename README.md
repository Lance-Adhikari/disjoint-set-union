# Disjoint Set Union

Four Python examples of finding set representatives and merging disjoint sets.

- `minimum_id_union.py`: merges sets by relabeling their elements with the smallest ID.
- `linked_list_find.py`: follows a chain to its terminal representative.
- `linked_list_union.py`: joins one chain's tail to another chain's head.
- `shared_root_union.py`: connects two chains to a shared terminal representative.

The array approach has O(1) Find and O(n) Union. Linked Find takes O(chain length); the shown pointer changes take O(1) because the nodes are already known. The examples use unique values and acyclic chains. They do not implement path compression or union by rank.

Run an example with `python minimum_id_union.py`.
