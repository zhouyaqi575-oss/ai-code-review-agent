def find_max(nums):

    max_num = 0

    for i in range(len(nums)):
        if nums[i] > max_num:
            max_num = nums[i]

    return max_num


print(find_max([-5, -2, -1]))
