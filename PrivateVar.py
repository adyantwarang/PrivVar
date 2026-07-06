class myclass(): 

    _privVar = 27; 

    def __privMeth(self):
        print("Im inside class myclass")
    def hello(self): 
        print("Private variable value", myclass._privVar)

foo = myclass()
foo.hello()
foo.__privMeth