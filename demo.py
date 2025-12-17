# demo.py

from models import AdjacencyList, NodeNames
from converter import adjacency_to_closure

# Пример данных из статей (FOOD → VEGETABLE → POTATO и т.д.)
ADJACENCY_LIST: AdjacencyList = {
    1: None,   # FOOD
    2: 1,      # VEGETABLE
    3: 2,      # POTATO
    4: 2,      # TOMATO
    5: 1,      # FRUIT
    6: 5,      # APPLE
    7: 5,      # BANANA
}

NODE_NAMES: NodeNames = {
    1: "FOOD",
    2: "VEGETABLE",
    3: "POTATO",
    4: "TOMATO",
    5: "FRUIT",
    6: "APPLE",
    7: "BANANA",
}

def main():
    closure = adjacency_to_closure(ADJACENCY_LIST)

    print("=== Closure Table (ancestor → descendant) ===")
    for ancestor, descendant in sorted(closure):
        print(f"{NODE_NAMES[ancestor]} ({ancestor}) → {NODE_NAMES[descendant]} ({descendant})")

if __name__ == "__main__":
    main()