class Solution:
    def search(self, nums: List[int], target: int) -> int:
        
        l,r = 0, len(nums)-1
        ans = -1
        while l<=r:
            mid = l + (r-l)//2
            if nums[mid] <= target:
                ans = mid
                l = mid + 1
            elif nums[mid] > target:
                r = mid -1
            
        if ans != -1 and nums[ans] == target:
            return ans
        return -1