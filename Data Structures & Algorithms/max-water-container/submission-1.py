class Solution:
    def maxArea(self, heights: List[int]) -> int:
        max_water = float('-inf')
        left=0
        right = len(heights)-1
        while right > left:
            height = min(heights[right],heights[left])
            distance = right - left
            max_water = max(max_water,distance*height)
            if heights[right] < heights[left]:
                right-=1
            else:
                left+=1
        return max_water