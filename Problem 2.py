from collections import deque

def maxSlidingWindow(nums, k):
    if not nums:
        return []
    
    q = deque()
    result = []
    
    for i, num in enumerate(nums):
        while q and q[0] < i - k + 1:
            q.popleft()
        
        while q and nums[q[-1]] < num:
            q.pop()
        
        q.append(i)
        
        if i >= k - 1:
            result.append(nums[q[0]])
    
    return result


nums = [1,3,-1,-3,5,3,6,7]
k = 3
print(maxSlidingWindow(nums, k))  
