def insertion_sort(arr, ascending=True):
    arr = arr.copy()
    n = len(arr)
    data = {}
    data['order'] = 'ascending' if ascending else 'descending'
    data['array'] = arr.copy()

    for i in range(1, n):
        key = arr[i]
        j = i - 1

        if ascending:
            while j >= 0 and arr[j] > key:
                arr[j + 1] = arr[j]
                j -= 1
        else:
            while j >= 0 and arr[j] < key:
                arr[j + 1] = arr[j]
                j -= 1

        arr[j + 1] = key

    data['sorted_arr'] = arr
    return data

 