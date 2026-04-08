class stack:
    def __init__(self,size):
        self.stack=[]
        self.size=size

    def push(self,value):
        if self.isFull():
            print("Stack Overflow!")
        else:
            self.stack.append(value)
            print(value,"pushed")
    
    def pop(self):
        if self.isEmpty():
            print("Stacked Underflow!")
        else:
            print(self.stack.pop(),"popped")
    
    def peek(self):
        if self.isEmpty():
            print("Stack is empty")
        else:
            print("Top:",self.stack[-1])
    
    def isEmpty(self):
        return len(self.stack)==0
    
    def isFull(self):
        return len(self.stack)==self.size
    
    def display(self):
        print(self.stack)

# CREATE OBJECT HERE
s=stack(5)
#THEN MENU
while True:
    while True:
        print("\n--- Stack menu---")
        print("1.Push")
        print("2.Pop")
        print("3.Peek")
        print("4.isEmpty")
        print("5.isFull")
        print("6.Display")
        print("7.Exit")
        choice=int(input("Enter choice:"))
        
        if choice==1:
            val=int(input("Enter value:"))
            s.push(val)
        elif choice==2:
            s.pop()
        elif choice==3:
            s.peek()
        elif choice==4:
            print(s.isEmpty())
        elif choice==5:
            print(s.isFull())
        elif choice==6:
            s.display()
        elif choice==7:
            break