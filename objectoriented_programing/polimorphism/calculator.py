class calculator :
     
      def eval(self,*args,**kwargs):
            
            if kwargs["operand"]=="+":
                  print(sum(args))

            elif kwargs["operand"]=="*":
                  result = 1

                  for num in args :
                        
                        result=result*num

                  print(result)
            # elif kwargs["operend"]== "min":
                  
            #      return min(args)
            # elif kwargs["operend"]== "max":
                  
            #      return  max(args)

calc_instance = calculator()  

calc_instance.eval(10,20,30,40,operand = "+")
calc_instance.eval(10,20,30,40,operand = "*")
# calc_instance.eval(10,20,30,40,operand = "min")
# calc_instance.eval(10,20,30,40,operand = "max")



