def sum_negative_between_min_max(arr):
    if not arr:
        return 0

    min_index = arr.index(min(arr))
    max_index = arr.index(max(arr))

    left = min(min_index, max_index)
    right = max(min_index, max_index)

    total = 0
    for i in range(left + 1, right):
        if arr[i] < 0:
            total += arr[i]

    return total


if __name__ == "__main__":
    A = [3, -2, 5, -7, 1, -4, 9]
    result = sum_negative_between_min_max(A)
    print("Сумма:", result)
