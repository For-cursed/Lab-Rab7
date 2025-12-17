# models.py

from typing import Dict, Optional, Set, Tuple, List

# Adjacency List: id → parent_id (None = корень)
AdjacencyList = Dict[int, Optional[int]]

# Closure Table: множество пар (ancestor_id, descendant_id)
ClosureTable = Set[Tuple[int, int]]

# Для удобства — имена узлов (опционально)
NodeNames = Dict[int, str]