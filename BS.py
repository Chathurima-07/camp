#Input: nums = [-1,0,3,5,9,12], target = 9 
#Output: 4
#Explanation: The target integer 9 exists in nums and its index is 4
arr=list(map(int,input().split()))
x=int(input())
for i in range(len(arr)):
    if arr[i]==x:
        print(i)
        break