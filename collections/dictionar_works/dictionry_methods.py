"""
class dictionar:
      # def keys(self) return all keys
      # def values(self)return all valuse
      # def  items()  return keys and value

"""


roman = {
         "I":1,
         "v":5,
         "x":10,
         "L":50
         }

#add or updating

roman["C"]=100

roman["D"]=500

roman["M"]=1000



#to print keys /value  or keys and values


print("===keys===")

for k in roman.keys():
    print(k)


print("===value===")

for v in roman.values():
    print(v)


print("===keyandvalue====")
 
for k,v in roman.items():
    print(k,v)


