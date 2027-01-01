# w.a.p palindromes or not
a=input("enter any string:")
w=""
for i in a:
    w=i+w#w=a,i=a
if (a==w):
    print(a,"palindromes",w)
else:
    print(a,"not palindromes",w)