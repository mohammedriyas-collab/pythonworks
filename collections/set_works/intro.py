"""
class set :                                # class date is 21/maY/2026

      
      set is not allow duplicate value & it stor values without index/order
      
      def union(self,set)      #it return values from set_a in set_b  .  it disallow duplicates  
      def intersection(self,set) # it returns commen valuse from set_a in set_b 
      def difference(self,set)   

      def is_subset() 
      def is_supperset()   

 
"""
set = {10,20,30,40,20}

for num in set:
    print(num)



set_a = {10,20,30,40}

set_b = {30,40,100,200}

union_set = set_a.union(set_b)
print("union set ",union_set)

intersection_set = set_a.intersection(set_b)
print("intersection set",intersection_set)

difference_set= set_a.difference(set_b)
print("difference set", difference_set)




print(set_a.issubset(set_b))

print(set_b.issuperset(set_a))
