'''Solution 1: Brute Force O(n^2), even though inner loop doesn't iterate over already checked pairs, 
   it still checks all possible pairs of elements in the list for the target sum'''

class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        # Loop the first element
        for i in range (0,len(nums)):
            # Loop the second element, start from i+1 (not use the same element twice)
            for j in range (i+1,len(nums)):
                # Add both of element and if the sum is == target, return the index
                if nums[i] + nums[j] == target:
                    return [i, j]
        # If no solution is found, return an empty list
        return []