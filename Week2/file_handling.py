'''
open

read/write

close


'''


# s=open('Demo.txt',mode='r')
# print(s.read())                     #for reading
# s.close



# s = open('demo.txt', mode='w')       # 'w' = write (overwrites the file)
# s.write("kota")
# s.close()


s=open('demo.txt', mode='r+')
print(s.read())
s.write('Daughter of Ram Prasad')        #for reading and writing 
s.close()


