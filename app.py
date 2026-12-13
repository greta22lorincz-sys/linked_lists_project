from core import (
    empty,
    prepend,
    to_tuple,
    pop_front,
    remove_first_value,
    make_pipeline,
    iter_values
)


def build_list(values):

    result = empty()

    for value in reversed(values):
        result = prepend(value, result)

    return result


def main():

    print("PERSISTENT LINKED LIST PROJECT")
    print("--------------------------------")

    # Create original list
    original = build_list((10, 20, 30))

    print("Original list:", to_tuple(original))

    # Create a new version
    newer = prepend(5, original)

    print("New version:", to_tuple(newer))

    # Check that original is unchanged
    print("Original remains:", to_tuple(original))

    # Remove an element
    removed = remove_first_value(newer, 20)

    if hasattr(removed, "value"):
        print("After removing 20:", to_tuple(removed.value))

    # First element
    print("First element:", next(iter_values(newer), None))

    # Lazy pipeline
    numbers = build_list((1, 2, 3, 4, 5, 6, 8))

    result = make_pipeline(3)(iter_values(numbers))

    print("Pipeline result:", tuple(result))

    # Test empty list
    print("Removing from empty list:", pop_front(empty()))


if __name__ == "__main__":
    main()