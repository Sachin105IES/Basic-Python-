class Queue :
    def __init__(self):
        self.queue=[] 

    def enqueue (self,element):
        self.queue.append(element)


    def dequeue (self):
        if self.isEmpty():
            return "queue is empty"
        return self.queue.pop(0)
    
    def peek (self):
        if self.isEmpty():
            return "queue is empty"
        return self.queue[0]
     
    def isEmpty (self):
        return len(self.queue)==0
    
    def size (self):
        return len(self.queue)
    
# Creat a queue
myqueue = Queue ()
myqueue.enqueue('B')
myqueue.enqueue('C')
myqueue.enqueue('A')
myqueue.enqueue('D')
print("Queue =",myqueue.queue)
print("Dequeue =",myqueue.dequeue())
print("Queue =",myqueue.peek())
print("Queue =",myqueue.isEmpty())
print("Queue =",myqueue.size())

