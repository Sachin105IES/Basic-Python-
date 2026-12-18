class Student:
    college_name = "IES College"  # class attr
    name         = "Nothing"      # class attr
    def __init__ (self,name,marks): 
        self.name = name # obj attr > class attr
        self.marks= marks
        print("adding new student in Database")

s1 = Student("Sachin",89)
print (s1.name,s1.marks)
#print(s1.college_name)
s2 = Student("karan",99)
print (s2.name,s2.marks)
print(s2.college_name)
print(s2.name)




