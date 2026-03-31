import random
import colorama
from colorama import Fore

colorama.init(autoreset=True)


def quick_select(arr, k):
    """
    Finds the k-th smallest element in an unsorted array
    using the Quick Select algorithm.
    """
    if len(arr) == 1:
        return arr[0]

    pivot = random.choice(arr)
    left = [x for x in arr if x < pivot]
    mid = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]

    if k <= len(left):
        return quick_select(left, k)
    elif k <= len(left) + len(mid):
        return pivot
    else:
        return quick_select(right, k - len(left) - len(mid))


if __name__ == "__main__":
    numbers = [12, 4, 19, 33, 7, 1, 25, 18]
    k = 3  

    print(Fore.GREEN + "Array of numbers:", numbers)
    kth_element = quick_select(numbers, k)
    print(Fore.YELLOW + f"{k}-th smallest element: {kth_element}")
