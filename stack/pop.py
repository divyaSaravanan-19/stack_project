stack=[10,20,30,40,50,60,70,80,90,100]
#pop operation
if len(stack)==0:
    print("Stack Underflow")
else:
    removed=stack.pop()
    print("Popped element:",removed)
print("Stack after pop:",stack)
