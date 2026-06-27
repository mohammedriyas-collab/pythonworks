#date 26/may/2026


#     i             i start from the zeroth index  ,i itrrate stop at the second last position which is 2th index
#     0 1 2 3
arr =[2,3,4,5]  
#     0 1 2 3
#       j           j star from   1 index which is i+1, that is for i stand and j jump +1 at the last 

target = 9

length = len(arr)-1   

for i in range(0,length):
    for j in range(i+1,length+1):

       cur_sum = arr[i]+arr[j]

       if cur_sum == target:
           print(arr[i],arr[j])
