from hypothesis import given, strategies as st

from core import (
    empty,
    prepend,
    to_tuple,
    remove_first_value
)

from domain import Ok


def make_list(values):

    result = empty()

    for value in reversed(values):
        result = prepend(value, result)

    return result


# Property 1: The order is preserved
@given(st.lists(st.integers(), max_size=100))
def test_order(values):

    linked = make_list(values)

    assert to_tuple(linked) == tuple(values)


# Property 2: Adding increases size by one
@given(st.lists(st.integers(), max_size=100))
def test_size(values):

    linked = make_list(values)

    new_list = prepend(42, linked)

    assert new_list.size == linked.size + 1


# Property 3: Old versions never change
@given(st.lists(st.integers(), max_size=100))
def test_immutability(values):

    linked = make_list(values)

    original = to_tuple(linked)

    prepend(999, linked)

    assert to_tuple(linked) == original


# Property 4: Removing an element works
@given(
    st.lists(st.integers(), min_size=1, max_size=50),
    st.integers()
)
def test_removal(values, target):

    if target not in values:
        return

    linked = make_list(values)

    result = remove_first_value(linked, target)

    assert isinstance(result, Ok)

    expected = list(values)
    expected.remove(target)

    assert to_tuple(result.value) == tuple(expected)

    # Original is unchanged
    assert to_tuple(linked) == tuple(values)


# Property 5: Size equals the number of elements
@given(st.lists(st.integers(), max_size=100))
def test_size_matches_elements(values):

    linked = make_list(values)

    assert linked.size == len(to_tuple(linked))