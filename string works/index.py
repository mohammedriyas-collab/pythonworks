
"""
class str:
   
   def .index(self,sub_str) return index of frist occurance of sub_st , if value is not found raises an error/exception
   def .find(self,sub_str) return index of occurance of sub_str   ,  if value is not found return-1
   def .rfind(self,sub_str) returnn index of last occerance of sub-str
   def .count(self,sub_str) return number of occurance of substing
   def .strip (self)  it remove white spaces from left and right , also remove what we want   :asume strip("")


"""

text = " python programing "
#        01234567890123456
#                  1

postion= text.index("p")

print(postion)


postion = text.find("p")

print(postion)


position= text.rfind("p")
print(position)

frequency = text.count("p")

print(frequency)

                                      #           text = "$python programing$"
straped_text=text.strip()             #same =>   straped_text=text.strip("$")      

print("....",straped_text,"....")       #          print(straped_text)



