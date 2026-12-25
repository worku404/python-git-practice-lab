def moveZeros(nums):
    position = 0
    for i in range(len(nums)):
        if(nums[i]!=0):
            nums[position] = nums[i]
            position+= 1
    while(position< len(nums)):
          nums[position] = 0
          position+=1
        

nums = [10,20,0,30,0,40,0,50]
moveZeros(nums)
print(nums)
        