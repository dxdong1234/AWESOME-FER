def quicksort(arr):
    """
    Sorts an array using the quicksort algorithm.

    Args:
        arr: A list of comparable elements.

    Returns:
        A new list containing the elements of arr in sorted order.
    """
    # Base case: arrays with 0 or 1 element are already sorted
    if len(arr) <= 1:
        return arr

    # Choose a pivot element (here, we choose the middle element)
    pivot_index = len(arr) // 2
    pivot = arr[pivot_index]

    # Partition the array into elements less than, equal to, and greater than the pivot
    less_than_pivot = [x for x in arr if x < pivot]
    equal_to_pivot = [x for x in arr if x == pivot]
    greater_than_pivot = [x for x in arr if x > pivot]

    # Recursively sort the 'less than' and 'greater than' sub-arrays
    sorted_less = quicksort(less_than_pivot)
    sorted_greater = quicksort(greater_than_pivot)

    # Combine the results: sorted less + equal + sorted greater
    return sorted_less + equal_to_pivot + sorted_greater

# Example usage
if __name__ == "__main__":
    unsorted_array = [3, 6, 8, 10, 1, 2, 1]
    sorted_array = quicksort(unsorted_array)
    print(f"Unsorted: {unsorted_array}")
    print(f"Sorted:   {sorted_array}")
