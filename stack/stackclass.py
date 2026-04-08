class stack:
    def __init__(self,size):
        self.stack=[]
        self.size=size

    #push
    def push(self,value):
        if len(self.stack)==self.size:
            print("Stack Overflow")
        else:
            self.stack.append(value)
            print(value,"pushed")
    
    #pop
    def pop(self):
        if len(self.stack)==0:
            print("Stack Underflow")
        else:
            print(self.stack.pop(),"popped")

    #peek
    def peek(self):
        if len(self.stack)==0:
            print("Stack is empty")
        else:
            print("Top:",self.stack[-1])
    
    #isEmpty
    def isEmpty(self):
        return len(self.stack)==0
    
    #Full
    def isFull(self):
        return len(self.stack)==self.size
    
    #Display
    def display(self):
        print("Stack:",self.stack)

#Create object
s=stack(3)

#Operations
s.push(10)
s.push(20)
s.push(30)
s.push(40)    #overflow

s.display()

s.pop()
s.peek()

print("Empty?",s.isEmpty())
print("Full?",s.isFull())