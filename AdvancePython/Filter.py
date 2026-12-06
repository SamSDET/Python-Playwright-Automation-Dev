numbers = [2,3,4,51,23]
def square(x):
    return x*x
new = list(map(square, numbers))
print(new)

#--------------------------------------------------------------

'''def is_greaterthan_9(x):
    if x>9:
        return True
    else:
        return False'''
a=[2,43,1,45,76,-1,87,-987,0,45,9992]
list1 = list(filter(lambda x: x>9,a))
list1.sort()
print(list1)
list2 = list(dict.fromkeys(list1))
print(list2)

#--------------------------------------------------------------

from functools import reduce

numbers = [1,2,3,4,5,6]
def sum(a,b):
    return a+b
c = reduce(sum,numbers)
print(c)
