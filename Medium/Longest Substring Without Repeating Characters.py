class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        current_maximum_length = 0      # The current maximum length of substrings
        storage = []     # Record all the characters that appeared in current substring

        for char in s:
            if char not in storage:
                storage.append(char)
            
            else:
                # There are dupilicates, find out the index of it
                duplicate_index = storage.index(char)
                current_maximum_length = max(len(storage), current_maximum_length)
                storage = storage[duplicate_index + 1:len(storage)]
                storage.append(char)
        
        return max(len(storage), current_maximum_length)
