# def fun(numbers):
#     num=[4,5,6,2,3,9,4]
#     for val in numbers:
#         if val in num:
#             print(val,end=" ")
# seq=[1,2,3,4,6,7,8,9,10]
# fun(seq)          
#  with filter  
def fun(val):
    num=[4,5,6,2,3,9,4]
    # for val in numbers:
    if val in num:
        return True
    else:
        return False
seq=[1,2,3,4,6,7,8,9,10]
print(list(filter(fun,seq)))