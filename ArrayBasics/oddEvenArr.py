def oddEvenArr(nums):
    listodd = []
    listeven = []
    for i in range(len(nums)):
        if nums[i] % 2 == 0:
            listeven.append(nums[i])
        else:
            listodd.append(nums[i])

    print(listeven)
    print(listodd)

nums1 = [11,12,13,14,15,16,17,18]
oddEvenArr(nums1)
