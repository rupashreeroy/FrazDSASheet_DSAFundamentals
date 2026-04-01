def sumprodElem(nums):
    sumArr = 0
    prodArr = 1
    for i in range(len(nums)):
        sumArr += nums[i]
        prodArr *= nums[i]

    print(sumArr)
    print(prodArr)

nums1 = [1,2,3,4,5]
sumprodElem(nums1)
