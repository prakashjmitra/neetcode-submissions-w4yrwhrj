class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        seen = defaultdict()
        for num in nums:
            if num in seen:
                seen[num] += 1
            else:
                seen[num] = 1
        answer = []
        seen = dict(sorted(seen.items(), key=lambda item: item[1], reverse=True))
        choose = list(seen.keys())
        counter = 0
        while counter < k:
            answer.append(choose[counter])
            counter +=1
        return answer


                
        
        
 
        
      
        

