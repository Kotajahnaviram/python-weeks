def add(x,y):
    return(x+y)
def sub(x,y):
    return(x+y)
def mul(x,y):
    return(x+y)
def div(x,y):
    if y==0:
        print("cannot divide by zero")
    return(x/y)
print("calculator")
while True:
    
        print("1.Addition")
        print("2.subtraction")
        print("3.multiplication")
        print("4.division")
        print("5.Exit")
        choice=int(input("Enter your choice:"))
        if choice==5:
            print("Thankyou")
            break
        elif choice==1 or choice==2 or choice==3 or choice==4:
            x = int(input("Enter the first number"))
            y = int(input("Enter the second number"))
            if choice==1:
                result=add(x,y) 
            elif choice==2:
                result=sub(x,y)
            elif choice==3:
                result=mul(x,y)
            elif choice==4:
                result=div(x,y)
            print('The result is:',result)
        else:
            print("please enter the values from 1 to 5")
            continue
                                        
                

