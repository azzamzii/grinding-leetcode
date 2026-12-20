'''Solution 2: O(n), since searching the key in dict is fast with average O(n)'''

class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        # Add the new variable to help the gap checking
        checked_nums = {}
        # Loop all the nums
        for i in range (len(nums)):
            # Check the gap between the target and the index value
            gap = target - nums[i] # Here is the bug, this can be minus
            # Check if the checked_nums contain this gap value, if not add the current index and value to checked_nums
            if gap in checked_nums:
                # if the checked_nums contain this gap value, return the i and checked_nums value as a list
                return [checked_nums[gap], i]
            checked_nums[nums[i]] = i
        # If no solution is found, return an empty list
        return []