# num = int(input("Enter a number: "))

# if num % 2 == 0:
#     print("Even number")
# else:
#     print("Odd number")


# two numbers add
class Solution:
    def twoSum(self, nums, target):
        for i in range(len(nums)):
            for j in range(i + 1, len(nums)):
                if nums[i] + nums[j] == target:
                    return [i, j]


# Get input from user
nums = list(map(int, input("Enter numbers: ").split()))
target = int(input("Enter target: "))

# Create object
obj = Solution()

# Call function
result = obj.twoSum(nums, target)

print("Output:", result)