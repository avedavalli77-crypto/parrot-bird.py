class parrot:
    #instance attribute
   species = "bird" 

   #instance attribute
   def __init__(self, name, age):
       self.name = name
       self.age = age


blu = Parrot("blu", 10)
woo = Parrot("woo", 15)    

       # access the class attributes
print("blu is a {}".format (blu.__class__. species))
print("woo is also a {}".format (woo.__class__. species))

print("{} is {} years old" format(blu name,blu.age))
print("{} is {} years old" format(woo name,woo.age))