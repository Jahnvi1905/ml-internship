# w.a.p to input principle amount , rate of interst, no. of year and find out maturaietc amount also find interst u got on amount
principle_amount=int(input("enter amount"))
rate_interst=float(input("enter interst"))
number_year=int(input("enter year"))
interst=((principle_amount*rate_interst/100)*number_year)
matureity_amount=interst+principle_amount
print("interst ",interst)
print("matureity_amount",matureity_amount)