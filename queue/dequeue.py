queue=[10,20,30]

#Dequeue operation
if len(queue)==0:
    print("Queen Underflow! Cannot dequeue")
else:
    removed=queue.pop(0)   #Remove from front
    print("Dequence element:",removed)
print("Queue after dequeue:",queue)