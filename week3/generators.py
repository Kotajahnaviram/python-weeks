def generator():
    for i in range(1,5):     
        print(i)
        yield;               
obj=generator()     
print(obj)
