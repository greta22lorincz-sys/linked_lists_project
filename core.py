from typing import (
    Callable, Iterable, Iterator,
    Optional, TypeVar, Union
)

from functools import partial

from domain import Node, PersistentList, Ok, Err

T = TypeVar("T")
U = TypeVar("U")


Result = Union[Ok[T], Err[str]]


def empty() -> PersistentList[T]:
    return PersistentList()


# Add an element at the beginning
def prepend(value: T, linked: PersistentList[T]) -> PersistentList[T]:
    new_node = Node(value, linked.head)
    return PersistentList(new_node, linked.size + 1)


# Get the first element
def first(linked: PersistentList[T]) -> Optional[T]:
    if linked.head is None:
        return None

    return linked.head.value


# Return the list without its first element
def tail(linked: PersistentList[T]) -> Optional[PersistentList[T]]:
    if linked.head is None:
        return None

    return PersistentList(
        linked.head.next,
        linked.size - 1
    )


# Remove the first element
def pop_front(
    linked: PersistentList[T]
) -> Union[Ok[tuple[T, PersistentList[T]]], Err[str]]:

    if linked.head is None:
        return Err("The list is empty.")

    rest = PersistentList(
        linked.head.next,
        linked.size - 1
    )

    return Ok((linked.head.value, rest))


# Lazy traversal using a generator
def iter_values(linked: PersistentList[T]) -> Iterator[T]:
    current = linked.head

    while current is not None:
        yield current.value
        current = current.next


# Convert the linked list to a tuple
def to_tuple(linked: PersistentList[T]) -> tuple[T, ...]:
    return tuple(iter_values(linked))


# Search for an element
def contains(linked: PersistentList[T], target: T) -> bool:
    return any(value == target for value in iter_values(linked))


# Remove the first occurrence of a value
def remove_first_value(
    linked: PersistentList[T],
    target: T
) -> Union[Ok[PersistentList[T]], Err[str]]:

    if linked.head is None:
        return Err(f"{target} was not found.")

    if linked.head.value == target:
        return Ok(
            PersistentList(
                linked.head.next,
                linked.size - 1
            )
        )

    smaller = PersistentList(
        linked.head.next,
        linked.size - 1
    )

    result = remove_first_value(smaller, target)

    if isinstance(result, Err):
        return result

    new_node = Node(linked.head.value, result.value.head)

    return Ok(
        PersistentList(
            new_node,
            result.value.size + 1
        )
    )


# Higher-order functions
def filter_values(
    predicate: Callable[[T], bool],
    values: Iterable[T]
) -> Iterator[T]:

    for value in values:
        if predicate(value):
            yield value


def map_values(
    function: Callable[[T], U],
    values: Iterable[T]
) -> Iterator[U]:

    for value in values:
        yield function(value)


def take_values(
    count: int,
    values: Iterable[T]
) -> Iterator[T]:

    for index, value in enumerate(values):
        if index >= count:
            break

        yield value


# Partial application
keep_even = partial(
    filter_values,
    lambda number: number % 2 == 0
)


# Function composition
def compose(*functions):

    def composed(values):
        result = values

        for function in functions:
            result = function(result)

        return result

    return composed


# A pipeline with three stages
def make_pipeline(limit: int):

    return compose(
        lambda values: keep_even(values),
        lambda values: map_values(lambda x: x * 2, values),
        lambda values: take_values(limit, values)
    )