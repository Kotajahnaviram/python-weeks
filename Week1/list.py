a=['j','a','o','a',[4,6,8],'v','i']

print(a[2])   #indexing

print(a[2:4])   #slicing


a.append(7)
print(a)         #append


b=['janu',7,8,9]
a.extend(b)            #extend
print(a)


a.insert(3,'h')          #insert
print(a)


del a[1:3]             #deleting
print(a)


a.remove('a')            #remove
print(a)


