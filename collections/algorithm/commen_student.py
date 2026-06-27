ds_student =["abin","hari","revin","sreerag"]

da_student=["kishore","jiny","hari","jhon","revin"]

#display common students

ds_set=set(ds_student)

da_set=set(da_student)

commen_student=ds_set.intersection(da_set)

print(commen_student)