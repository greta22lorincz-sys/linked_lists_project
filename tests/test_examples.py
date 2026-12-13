from core import (
    empty,
    prepend,
    to_tuple,
    tail,
    pop_front,
    remove_first_value
)

from domain import Ok, Err


def make_list(values):

    result = empty()

    for value in reversed(values):
        result = prepend(value, result)

    return result


def test_prepend():

    linked = make_list((2, 3))

    result = prepend(1, linked)

    assert to_tuple(result) == (1, 2, 3)


def test_old_version_unchanged():

    old = make_list((10, 20, 30))

    new = prepend(5, old)

    assert to_tuple(old) == (10, 20, 30)
    assert to_tuple(new) == (5, 10, 20, 30)


def test_tail():

    linked = make_list((1, 2, 3))

    result = tail(linked)

    assert result is not None
    assert to_tuple(result) == (2, 3)


def test_pop_front():

    linked = make_list((7, 8))

    result = pop_front(linked)

    assert isinstance(result, Ok)
    assert result.value[0] == 7
    assert to_tuple(result.value[1]) == (8,)


def test_pop_empty():

    result = pop_front(empty())

    assert isinstance(result, Err)


def test_remove_element():

    linked = make_list((1, 2, 3, 2))

    result = remove_first_value(linked, 2)

    assert isinstance(result, Ok)
    assert to_tuple(result.value) == (1, 3, 2)


def test_remove_missing_element():

    linked = make_list((1, 2))

    result = remove_first_value(linked, 9)

    assert isinstance(result, Err)