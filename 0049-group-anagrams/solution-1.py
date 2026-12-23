'''
n = number of words, k = max word length
Time: O(n * k log k), sorting each word costs O(k log k)
Space: O(n * k), the dict stores up to n keys of length k
'''
class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        dict_result = {}
        # for every strs, sort the first ch inside the striing, then if match with the key, add the unsorted form
        for word in strs:
            sorted_word = "".join(sorted(word))
            # if the key is not in the dict yet, create a new key from sorted and value from unsorted and append to the dict
            if sorted_word in dict_result:
                dict_result[sorted_word].append(word)
            else:
                dict_result[sorted_word] = [word]

        # get the value for all the key
        result = []
        for sorted_word in dict_result:
            result.append(dict_result[sorted_word])

        # return all the value
        return result
