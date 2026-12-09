class Solution:
    def longestPalindrome(self, s: str) -> str:
        maximum_palindrome = ""  # Start from empty character
        
        for i in range(len(s)):
            # One char in the center
            left_index = i
            right_index = i
            while left_index >= 0 and right_index < len(s) and s[left_index] == s[right_index]:
                current_palindrome = s[left_index : right_index + 1]
                if len(current_palindrome) > len(maximum_palindrome):
                    maximum_palindrome = current_palindrome
                left_index -= 1
                right_index += 1
                
            # 2. Two chars in the center
            left_index = i
            right_index = i + 1
            while left_index >= 0 and right_index < len(s) and s[left_index] == s[right_index]:
                current_palindrome = s[left_index : right_index + 1]
                if len(current_palindrome) > len(maximum_palindrome):
                    maximum_palindrome = current_palindrome
                left_index -= 1
                right_index += 1
                
        return maximum_palindrome
