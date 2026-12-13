from timeit import timeit

from core import empty, prepend


def linked_list_test(count):

    linked = empty()

    for number in range(count):
        linked = prepend(number, linked)


def tuple_test(count):

    values = ()

    for number in range(count):
        values = (number,) + values


if __name__ == "__main__":

    n = 5000

    linked_time = timeit(
        lambda: linked_list_test(n),
        number=5
    )

    tuple_time = timeit(
        lambda: tuple_test(n),
        number=5
    )

    print("Persistent linked list:", linked_time)
    print("Tuple copying:", tuple_time)