'''Time Complexity: O(n) since it is only iterate 1 time, and the check method only use the lookup for the set'''

class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        # use set, the different with list, set values are always unique
        checked_nums = set()
        for i in range(len(nums)):
            # Check whether nums[i] is exist in checked_nums
            if nums[i] in checked_nums:
                return True
            # if it is not, and currently the last index, return false
            elif i == (len(nums)-1):
                return False
            # if it is not, add the nums[i] as a key into checked_nums
            else:
                checked_nums.add(nums[i])