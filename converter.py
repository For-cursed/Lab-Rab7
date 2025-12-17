# converter.py

from collections import defaultdict
from typing import List
from models import AdjacencyList, ClosureTable

def build_children(adj: AdjacencyList) -> dict:
    """Строит mapping: parent_id → [child_ids]"""
    children = defaultdict(list)
    for node, parent in adj.items():
        if parent is None:
            children[None].append(node)  # корни
        else:
            children[parent].append(node)
    return children

def _dfs_collect_paths(
    node: int,
    path: List[int],
    closure: ClosureTable,
    children: dict
):
    """Рекурсивно собирает все ancestor → node связи"""
    for ancestor in path:
        closure.add((ancestor, node))
    closure.add((node, node))  # самозамыкание

    for child in children[node]:
        _dfs_collect_paths(child, path + [node], closure, children)

def adjacency_to_closure(adj: AdjacencyList) -> ClosureTable:
    """Конвертирует Adjacency List в Closure Table"""
    children = build_children(adj)
    closure = set()
    roots = children[None]

    for root in roots:
        _dfs_collect_paths(root, [], closure, children)

    return closure