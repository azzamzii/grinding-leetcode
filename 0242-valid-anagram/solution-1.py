'''
Time complexity: O(n) with three not nested loops = O(3n) = O(n)
Space O(1): input is lowercase a-z only, so each dict holds at most 26 keys
regardless of n. (O(k) for k unique chars if input were Unicode.)

To adress edge cases:
- Both empty ("" and "") -> lengths equal, dicts empty, loop never runs,
  falls through to return True (correct: two empty strings are anagrams).
'''

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # Check the length should be the same
        if len(s)!=len(t):
            return False

        dict_s = {}
        # For each s, store the key : value (freq) into dict
        for x in s:
            if x in dict_s:
                value_x = dict_s[x]
                dict_s[x] = value_x+1
            else:
                dict_s[x] = 1
        print(dict_s)

        dict_t = {}
        # For each t, store the key : value (freq) into dict
        for x in t:
            if x in dict_t:
                value_x = dict_t[x]
                dict_t[x] = value_x+1
            else:
                dict_t[x] = 1
        print(dict_t)
        
        # For each dict_t, check each key in dict_t whether it is exist or not in dict_s, if it exist, check the frequency, if it match, continue, if it is not, return False
        iteration = 0
        for x in dict_t:
            if x in dict_s and dict_t[x] == dict_s[x]:
                if iteration == len(dict_t)-1:
                    return True
                else:
                    iteration+=1
                    continue
            return False