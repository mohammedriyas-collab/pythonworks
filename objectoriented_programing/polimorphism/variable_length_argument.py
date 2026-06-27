# * args (accept any number of parameter as tuple )

# ** kwargs [key word arguments ]  it accept in dictionary

def add(*args):     # * arg will accept any number of parametre as tuple

    print(args)    #(10) (10,20) (10,20,30)
    print(sum(args))

add(10)
add(10,20)
add(10,20,30)

