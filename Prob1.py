from collections import deque

class Solution:
    def brokenCalc(self, startValue: int, target: int) -> int:
        #Method 1 - BFS - TC O(V) = O(max(start,target)), SC O(V) (seen + queue)
        #level by level -> the first time we reach target is the fewest moves. If a number was already seen at an
        #earlier or the same level, don't go through it again (hashset) -> each number enters the queue once
        # q=deque()
        # q.append(startValue)
        # seen=set()
        # seen.add(startValue)
        # if startValue==target: return 0
        # c=0
        # while q:
        #     size=len(q)
        #     for i in range(size):
        #         curr=q.popleft()
        #         if curr>1: #target is >= 1, so no point in curr becoming 0 or negative
        #             new_curr=curr-1
        #             if new_curr==target:
        #                 return c+1
        #             if new_curr not in seen:
        #                 seen.add(new_curr)
        #                 q.append(new_curr)
        #         if curr<target: #double only if curr < target, if it's already bigger doubling only moves away
        #             new_curr=curr*2
        #             if new_curr==target:
        #                 return c+1
        #             if new_curr not in seen:
        #                 seen.add(new_curr)
        #                 q.append(new_curr)
        #     c+=1
        # return -1


        #Method 2 - DFS + relaxation - TC up to O(V^2) worst case, SC O(V) (dict + recursion depth)
        #DFS doesn't go level by level -> the first time we reach target isn't necessarily the min -> keep trying,
        #with 2 prunings that catch DIFFERENT cases:
        #  steps>=best: this path can't beat the best answer found overall (works even on never-seen numbers)
        #  m[curr]<=steps: this exact number was reached before with fewer/equal steps -> already explored better
        #  (needed before target is ever found, when best is still inf)
        #a number gets re-explored whenever a shorter path to it shows up later -> worse than BFS
        #recursion can go start-target deep (only -1 moves when start > target) -> RecursionError risk
        # def dfs(curr,steps):
        #     nonlocal best #reassigned
        #     #base
        #     if steps>=best: return #can't beat the best answer already found
        #     if curr==target:
        #         best=steps
        #         return
        #     if curr in m and m[curr]<=steps: return #already reached curr with fewer or equal steps
        #     m[curr]=steps
        #     #logic
        #     if curr<target: #double only while below target
        #         dfs(2*curr,steps+1)
        #     if curr>1: #decrement, never go to 0 or negative
        #         dfs(curr-1,steps+1)
        # best=float('inf')
        # m={} #number -> fewest steps we've reached it with
        # dfs(startValue,0)
        # return best


        #Method 3 - Greedy, BACKWARD from target - TC O(log target), SC O(1)
        #BFS/DFS both TLE for target up to 10^9. Reverse the moves: target -> start using /2 and +1.
        #Going forward you don't know when to double vs decrement, going backward halving whenever possible is
        #always best (it shrinks fastest; a +1 before /2 only costs an extra step). Once target <= start, only
        #+1 steps are left (reverse of -1)
        c=0
        while target>startValue:
            if target%2==0: #even -> undo a double
                target//=2
            else: #odd -> can't halve, undo a decrement first
                target+=1
            c+=1
        return c+(startValue-target) #target <= start now -> (start-target) more +1 steps
