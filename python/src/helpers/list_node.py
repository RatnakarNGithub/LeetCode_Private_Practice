from __future__ import annotations

from collections.abc import Iterable


class ListNode:
    def __init__(self, val: int = 0, next: ListNode | None = None) -> None:
        self.val = val
        self.next = next

    @classmethod
    def from_iterable(cls, values: Iterable[int]) -> ListNode | None:
        dummy = cls()
        curr = dummy
        for value in values:
            curr.next = cls(value)
            curr = curr.next
        return dummy.next

    def to_list(self) -> list[int]:
        result: list[int] = []
        curr: ListNode | None = self
        while curr is not None:
            result.append(curr.val)
            curr = curr.next
        return result
