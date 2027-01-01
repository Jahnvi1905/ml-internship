l1=[1,2,3,4,5]
l2=[1,2,3,4,5]
l3=[1,2,3,4,5]
def add(l1,l2,l3):
    return l1+l2+l3
r=map(add,l1,l2,l3)
print(list(r))