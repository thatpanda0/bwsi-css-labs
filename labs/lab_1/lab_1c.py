"""
lab_1c.py: Return the maximum sum of any contiguous subarray of a list
Source: https://leetcode.com/problems/maximum-subarray/
"""

def max_subarray_sum(nums: list[int]) -> int:
    # Kadane's
    res = mE =  nums[0]
    for i in range(1, len(nums)):
        mE = max(nums[i], mE + nums[i])
        res = max(res, mE)
    return res

# tests
def main():
    nums = [-2,1,-3,4,-1,2,1,-5,4]
    result = max_subarray_sum(nums)
    print(f"Maximum subarray sum: {result}")
    print(6)  # Expected output: 6

if __name__ == "__main__":
    main()