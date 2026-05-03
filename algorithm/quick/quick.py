def quick_sort(arr, ascending=True):
    arr = arr.copy()
    data = {}
    data['order'] = 'ascending' if ascending else 'descending'
    data['array'] = arr.copy()

    def quick_sort_recursive(arr):
        if len(arr) <= 1:
            return arr

        pivot = arr[len(arr) // 2]

        if ascending:
            left = [x for x in arr if x < pivot]
            middle = [x for x in arr if x == pivot]
            right = [x for x in arr if x > pivot]
        else:
            left = [x for x in arr if x > pivot]
            middle = [x for x in arr if x == pivot]
            right = [x for x in arr if x < pivot]

        return quick_sort_recursive(left) + middle + quick_sort_recursive(right)

    sorted_arr = quick_sort_recursive(arr)
    data['sorted_arr'] = sorted_arr
    return data

 