#Local variable vs Gobal variable

x = "Rahul"

def inside():
    x = "Arjun"
    print ("Local variable :",x)

inside()
print("Global variable : ",x)
