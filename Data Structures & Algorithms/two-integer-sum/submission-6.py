class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hashmap=collections.defaultdict(list)

        for i,e in enumerate(nums):
            if e not in hashmap:
                hashmap[e]=[i]
            elif e in hashmap:
                hashmap[e].append(i)
        for i,e in enumerate(nums):
            if target-e in hashmap:
                for j in hashmap[target-e]:
                    if j==i:
                        continue
                    elif j>i:
                        return [i,j]    

