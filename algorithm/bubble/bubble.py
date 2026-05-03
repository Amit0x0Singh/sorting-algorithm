def bubble_sort(arr, ascending=True):
    arr = arr.copy()
    n = len(arr)
    data = {} 
    data['array'] = arr.copy()
    data['order'] = 'ascending' if ascending else 'descending' 
    
    for i in range(n):
        for j in range(0, n-i-1): 
            if (ascending and arr[j] > arr[j+1]) or (not ascending and arr[j] < arr[j+1]):
                arr[j], arr[j+1] = arr[j+1], arr[j]
           
    data['sorted_array'] = arr
    return  data
 