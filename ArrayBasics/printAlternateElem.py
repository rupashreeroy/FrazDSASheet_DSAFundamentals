def alternateElem(nums):
    for i in range(len(nums)):
        if i == 0 or i % 2 == 0:
            print(nums[i])

nums1 = [10,20,30,40,50,60,70,80,90,100]
alternateElem(nums1)