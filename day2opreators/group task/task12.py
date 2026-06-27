"""mobile data usage
a user has a 2gb/day data plan for 28 days.
calculate total data avilable in the month
*if the user consumes 1.5gb daily,claculate 
remaining data at th end
"""
data_gbperday=2
days=28
consumes_daily=1.5
day=28
total_gb=data_gbperday*days
consumed_data=consumes_daily*day
print("total data in a month:",total_gb)
print("total consumed data:",consumed_data)