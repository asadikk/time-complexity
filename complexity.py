import random
import time
from collections.abc import Callable


def random_access(arr: list[int], index: int) -> int:
    return arr[index]
    


def linear_search(arr: list[int], target: int) -> int:
    for i in range(len(arr)):
        if arr[i] == target:
            return i


def binary_search(arr: list[int], target: int) -> int:
    left = 0
    right = len(arr) - 1

    while left <= right:
        middle = (left + right) // 2
        if arr[middle] == target:
            return middle

        elif arr[middle] < target:
            left = middle + 1

        else:
            right = middle - 1


def builtin_sort(arr: list[int]) -> list[int]:
    arr.sort()
    return arr


def quadratic_sort(arr: list[int]) -> list[int]:
    n = len(arr)

    for i in range(n):
        for j in range(0, (n - i - 1)):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]

    return arr


def fibonacci(n: int) -> int:
    if n <= 1:
        return n

    return fibonacci(n - 1) + fibonacci(n - 2)


class Timer:

    """Runs a function across a range of input sizes and stores the results."""

    def run(
        self,
        func: Callable[..., object],
        input_data: Callable[[int], tuple[object, ...]],
        input_sizes: list[int],
    ) -> None:

        print("input_size,runtime_seconds")
        for size in input_sizes:
            args = input_data(size)

            start = time.perf_counter()
            func(*args)
            elapsed = time.perf_counter() - start

            print(f"{size},{elapsed:f}")


    def search_args(self, size: int) -> tuple[list[int], int]:
        # sorted numbers, searching for a target not present in the data
        return list(range(size)), -1


    def sort_args(self, size: int) -> tuple[list[int]]:
        # unsorted numbers
        arr = list(range(size))
        random.shuffle(arr)
        return (arr,)


    def int_args(self, n: int) -> tuple[int]:
        # any integer
        return (n,)


def main() -> None:
    # Adjust these input sizes as you explore each algorithm's behavior.
    # See the lab instructions for guidance on choosing starting points.

    timer = Timer()

    print("-" * 20)
    print("Random access")
    timer.run(func=random_access,
              input_data=timer.search_args,
              input_sizes=[1000, 5000, 50000, 500000, 1000000])

    print("-" * 20)
    print("Linear search")
    timer.run(func=linear_search,
              input_data=timer.search_args,
              input_sizes=[10000, 200000, 300000, 4000000, 5000000])

    print("-" * 20)
    print("Binary search")
    timer.run(func=binary_search,
              input_data=timer.search_args,
              input_sizes=[1000000, 500000, 1000000, 2000000, 5000000])

    print("-" * 20)
    print("Built-in sort")
    timer.run(func=builtin_sort,
              input_data=timer.sort_args,
              input_sizes=[10000, 50000, 100000, 250000, 500000])

    print("-" * 20)
    print("Quadratic sort")
    timer.run(func=quadratic_sort,
              input_data=timer.sort_args,
              input_sizes=[1000, 2000, 3000, 4000, 5000])

    print("-" * 20)
    print("Recursive Fibonacci")
    timer.run(func=fibonacci,
              input_data=timer.int_args,
              input_sizes=[5, 10, 15, 20, 25])


if __name__ == "__main__":
    main()
