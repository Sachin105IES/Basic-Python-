class Stack:
    def __init__(self):
        self.stack=[]

    def push (self,element):
        self.stack.append(element)   

    def pop (self):
       if self.isEmpty(): 
           return "stack is empty"
       return self.stack.pop()

    def peek (self):
        if self.isEmpty():
            return "stack is empty"
        return self.stack[-1]
    
    def isEmpty(self):
        return len(self.stack)==0
    
    def size (self):
        return len(self.stack)
    
# Create a stuck 

mystack = Stack()
mystack.push('A')
mystack.push('B')
mystack.push('C')
mystack.push('D')
print("stack =",mystack.stack)
print("pop =",mystack.pop())
print("peek =",mystack.peek())
print("isEmpty =",mystack.isEmpty())
print("Size =",mystack.size())


