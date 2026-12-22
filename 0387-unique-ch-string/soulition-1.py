'''Time Complexity: O(n) since it is only use 2 for loop > O(2n), with space complexity is O(1)'''

class Solution:
    def firstUniqChar(self, s: str) -> int:
        dict_s = {}
        # inject each ch in s to dict_s, and if ch found in dict_s, add the value +1
        for ch in s:
            if ch in dict_s:
                dict_s[ch] += 1
                continue
            dict_s[ch] = 1

        # check again for every ch against dict_s by bringing its index, if value is exact 1, return the index
        for i in range(len(s)):
            if dict_s[s[i]] == 1:
                return i

        # if not found, return -1
        return -1