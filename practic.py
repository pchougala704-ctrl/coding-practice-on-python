# num = int(input("Enter a number: "))

# if num % 2 == 0:
#     print("Even number")
# else:
#     print("Odd number")


# two numbers add
# class Solution:
#     def twoSum(self, nums, target):
#         for i in range(len(nums)):
#             for j in range(i + 1, len(nums)):
#                 if nums[i] + nums[j] == target:
#                     return [i, j]


# # Get input from user
# nums = list(map(int, input("Enter numbers: ").split()))
# target = int(input("Enter target: "))

# # Create object
# obj = Solution()

# # Call function
# result = obj.twoSum(nums, target)

# print("Output:", result)





# //Palindrome Number
class Solution:
    def isPalindrome(self, x: int) -> bool:

        if x < 0:
            return False

        original = x
        reverse = 0

        while x > 0:
            digit = x % 10
            reverse = reverse * 10 + digit
            x = x // 10

        return original == reverse


# Main program
x = int(input("Enter a number: "))

obj = Solution()
result = obj.isPalindrome(x)

print(result)
