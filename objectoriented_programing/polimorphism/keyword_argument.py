# * args (accept any number of parameter as tuple )

# ** kwargs [key word arguments ]  it accept in dictionary


def display_student(**kwrags):

    print(kwrags["name"])
    print(kwrags["course"])

display_student(roll=123,name="ajith",course="django")