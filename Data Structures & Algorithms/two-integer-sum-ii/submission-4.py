class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:        
        fd = 0
        i1 = 0
        i2 = len(numbers) - 1

        '''while (fd == 0):
            while (i1 < i2):
                if (numbers[i1]+numbers[i2] == target):
                    return([i1+1,i2+1])
                elif (numbers[i1]+numbers[i2] > target):
                    i2 = i2-1
                elif (i1==i2):
                    i1 = i1+1
                    i2 = len(numbers) - 1'''


        left, right = 0, len(numbers) - 1

        while left < right:
            current = numbers[left] + numbers[right]

            if current == target:
                return [left + 1, right + 1]   # 1-indexed
            elif current < target:
                left += 1     # need a bigger sum
            else:
                right -= 1    # need a smaller sumw
        