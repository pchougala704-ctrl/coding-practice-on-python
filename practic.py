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
# class Solution:
#     def isPalindrome(self, x: int) -> bool:

#         if x < 0:
#             return False

#         original = x
#         reverse = 0

#         while x > 0:
#             digit = x % 10
#             reverse = reverse * 10 + digit
#             x = x // 10

#         return original == reverse


# # Main program
# x = int(input("Enter a number: "))

# obj = Solution()
# result = obj.isPalindrome(x)

# print(result)




# // add two numbers represented by linked lists


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def addTwoNumbers(l1, l2):
    dummy = ListNode(0)
    current = dummy
    carry = 0

    while l1 or l2 or carry:
        n1 = l1.val if l1 else 0
        n2 = l2.val if l2 else 0

        total = n1 + n2 + carry
        carry = total // 10

        current.next = ListNode(total % 10)
        current = current.next

        if l1: l1 = l1.next
        if l2: l2 = l2.next

    return dummy.next

# Input
l1 = ListNode(2, ListNode(4, ListNode(3)))
l2 = ListNode(5, ListNode(6, ListNode(4)))

# Output
result = addTwoNumbers(l1, l2)



# Find factorial of a number
num = 5
fact = 1

for i in range(1, num + 1):
    fact = fact * i

print("Factorial is:", fact)


while result:
    print(result.val, end=" ")
    result = result.next
