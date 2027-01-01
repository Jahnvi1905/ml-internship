# enter salary detect 10% tax from it
sal=float(input("enter sal :"))
tax=int(input("enter tax :"))
tax=sal*(tax/100)
net_salary=sal- tax
print("tax ",tax)
print("net_salary :",net_salary)