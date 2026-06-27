
#eg

cr_score = int(input("enter the credit score:"))

if cr_score >=300 and cr_score <=579 :
    print ("poor")
elif cr_score >= 580 and cr_score  <= 669:
    print("fair")
elif  cr_score >=670 and cr_score <= 739 :
    print("good")
elif cr_score >=740  and  cr_score <=799:
    print ("very good")
elif cr_score >=800 and cr_score <= 850:
    print("excelent")

else:
    print("invalid")
