# class Demo:
#     def add(self,a,b):
#         return a+b
#     def add(self,a,b,c):
#         return a+b+c
# d=Demo()
# print(d.add(2,3))
# print(d.add(2,3,10))

# class Demo:
#     def add(self,a,b,c=0):
#         return a+b+c
    
# d=Demo()
# print(d.add(2,3))
# print(d.add(2,3,10))

class Demo:
    def add(self,*args):
        total =0
        for i in args:
            total=total+i
        return total
            
    
d=Demo()
print(d.add(2,3))
print(d.add(2,3,10,4,6,8,9,50))