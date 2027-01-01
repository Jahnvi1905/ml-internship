# Dictionary.. = (key,value)pair
company = {
    "id":100,
    "name":"compact",
    "assests" : 100000
}
# print(company)
# print(company['id'],",",company['name'],",",company['assests'])
print("key value")
for key,value in company.items():
    print(key,"==>",value)
if "name" in company:
    print(company['name'])
else:
    print("doesn't exist")