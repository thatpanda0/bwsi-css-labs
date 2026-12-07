"""
lab_1c.py: Return the maximum sum of any contiguous subarray of a list
Source: https://leetcode.com/problems/maximum-subarray/
"""

def max_subarray_sum(nums: list[int]) -> int:
    max_current = max_global = nums[0]
    for num in nums:
        max_current = max(num, max_current + num)
        max_global = max(max_global, max_current)
        # will fix later, am debugging EFI right now
    return max_global

# tests
def main():
    nums = [-2,1,-3,4,-1,2,1,-5,4]
    result = max_subarray_sum(nums)
    print(f"Maximum subarray sum: {result}")
    print(6)  # Expected output: 6

if __name__ == "__main__":
    main()