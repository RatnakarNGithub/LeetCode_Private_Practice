from __future__ import annotations

from collections import deque
from collections.abc import Sequence


class TreeNode:
    def __init__(
        self,
        val: int = 0,
        left: TreeNode | None = None,
        right: TreeNode | None = None,
    ) -> None:
        self.val = val
        self.left = left
        self.right = right

    @classmethod
    def from_level_order(cls, values: Sequence[int | None]) -> TreeNode | None:
        if not values or values[0] is None:
            return None

        root = cls(values[0])
        queue: deque[TreeNode] = deque([root])
        i = 1

        while queue and i < len(values):
            node = queue.popleft()
            if i < len(values) and values[i] is not None:
                node.left = cls(values[i])  # type: ignore[arg-type]
                queue.append(node.left)
            i += 1
            if i < len(values) and values[i] is not None:
                node.right = cls(values[i])  # type: ignore[arg-type]
                queue.append(node.right)
            i += 1

        return root
