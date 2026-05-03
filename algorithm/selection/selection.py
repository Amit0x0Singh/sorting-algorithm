def selection_sort(arr, ascending=True):
    arr = arr.copy()
    n = len(arr)
    data = {}
    data['order'] = 'ascending' if ascending else 'descending'
    data['array'] = arr.copy()

    for i in range(n - 1):
        min_index = i

        for j in range(i + 1, n):
            if ascending and  arr[j] < arr[min_index]:
                min_index = j
            
            elif not ascending and arr[j] > arr[min_index]:
                min_index = j
            
        arr[i], arr[min_index] = arr[min_index], arr[i]

    data['sorted_arr'] = arr
    return data
 