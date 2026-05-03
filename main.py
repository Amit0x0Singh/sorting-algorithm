from algorithm.bubble.bubble import bubble_sort 
from algorithm.insertion.insertion  import insertion_sort  
from algorithm.merge.merge import merge_sort  
from algorithm.quick.quick import quick_sort
from algorithm.selection.selection import selection_sort


def main():
    arr = [5, 45, 54, 18, 22, 83, 4, 165, 176, 237, 248, 10, 8]
    
    print(f"Bubble Sorting is used : "
          , bubble_sort(arr, ascending=True))
    print(f"Insertion Sorting is used : ",  insertion_sort(arr, ascending=True))
    print(f"Merge Sorting is used : ",  merge_sort(arr, ascending=True))
    print(f"Quick Sorting is used : ",  quick_sort(arr, ascending=True))
    print(f"Selection Sorting is used : ",  selection_sort(arr, ascending=True))
 
 

 
if __name__ == "__main__":
    main()