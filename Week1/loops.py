for i in range(10):
    print(i)               #for loop


i=1
while(i<=10):             #while loop
    print(i)
    i=i+1


# fruits=['apple','grapes','dragon fruit']
# i=0
# while i<len(fruits):
#     print(fruits[i])
#     i+=1


# control statements
# 1.break
# 2.continue
# 3.pass


for i in range(10):
    print(i)               #break
    if i==5:
         break


i = 0
while i <= 11:
    i += 1               #continue
    if i == 6:
        continue
    print(i)


for i in range(5):
    if i == 3:
        pass                #pass
    else:
        print(i)





