from dataclasses import dataclass
from typing import Generic, Optional, TypeVar

T = TypeVar("T")
E = TypeVar("E")


@dataclass(frozen=True)
class Node(Generic[T]):
    value: T
    next: Optional["Node[T]"] = None


@dataclass(frozen=True)
class PersistentList(Generic[T]):
    head: Optional[Node[T]] = None
    size: int = 0


@dataclass(frozen=True)
class Ok(Generic[T]):
    value: T


@dataclass(frozen=True)
class Err(Generic[E]):
    error: E