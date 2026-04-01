def freqOfNum(nums,n):
    count = 0
    for i in range(len(nums)):
        if nums[i] == n:
            count += 1

    print(count)

nums1= [2,3,2,3,4,5,6,7,2,3]
freqOfNum(nums1,9)