"""
class  list:
       
    def append(self , object)  # add object at end of the list
    
    def insert(self,index,element) # add elemnt at specified index
    
    def  pop(self,index=-1) # remove the element at specified index
    
    def remove(self,element) # remove frist occurance of element

    def index(self,element)  # return index position frist occurence of element
    
    def count(self,element) # return number of occranceof element

    def reverse() #reverse the list
    
    def sort(self,revers = False)#
    
"""

# orders = [ "tea","coffee","juice","tea","dosa","juice","coffee"]
# #         #   0       1       2      3     4      5      6
 
# orders.append("fridrice")    # .append is used to add a data/value into last of the list/object


# print(orders)

# orders.insert(2,"idaly")     #.insert add elemnt into specifide index
# print(orders)

# orders.pop(2)       #.pop  is used to delet a elemnt from the list whith the help of index egorders.pop(2)=>it delet 2 index of the list
# print(orders)

# orders.remove("juice")   # it remove the element which we want , in list two elements are same name :it remove the fristelemnt from the list
# print(orders)

# pos=orders.index("juice")
# print(pos)

# frequency=orders.count("tea")
# print(frequency)

# orders.reverse()
# print(orders)

# orders.sort() 
# print(orders)

number = [4,1,3]
number.sort()
number.reverse() #.sort(revers=True) it hleps to order accending /decending orde  :it false acesnding and true is decending
print(number)