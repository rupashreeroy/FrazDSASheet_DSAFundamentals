def check_sorted(arr):
    is_ascending = True
    is_descending = True

    for i in range(len(arr) - 1):
        if arr[i] > arr[i + 1]:
            is_ascending = False
        if arr[i] < arr[i + 1]:
            is_descending = False

    if is_ascending:
       print("Forward Sorted Ascending")
    elif is_descending:
        print("Backward Sorted Descending")
    else:
        print("Not Sorted")
    
nums1 = [8,6,5,7,9]
nums2 = [1,2,3,4,5]
nums3 = [9,8,7,6,5]
check_sorted(nums1)
check_sorted(nums2)
check_sorted(nums3)