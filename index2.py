my_dict={}
my_dict={1:"Apple",2:"Banana",3:"Carolina Riper"}
my_dict={'name':['Aditya','Tanny','Adrija','Bidhan'] , 'age':[14,36,7,43]}
print(my_dict['name'])
print(my_dict.get('age'))
my_dict['age']=[20,42,12,50]
print(my_dict)
my_dict['address']=['Bangladesh','India','United Kingdom']
print(my_dict)
my_dict.pop('age')
print(my_dict)
print("Address: ",my_dict.get('address'))
my_dict.clear()
print(my_dict)