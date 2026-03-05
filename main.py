s1={2,3,1}
s2={'b','a','c'}
s3=list(zip(s1,s2))
print(s3,"\n")


list1=[10,20,30,40,50]
list2=[100,200,300,400,500]

for x,y in zip(list1,list2[::-1]):
    print(x,y)


s=["Reliance", "Infosys", "TCS", "Wipro"]
p=[2175, 1127, 2750, 650]


new={s: p for s, p in zip(s,p)}
print('\n{}'.format(new))