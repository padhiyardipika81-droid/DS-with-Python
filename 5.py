SIZE = 5
queue = [None] * SIZE
front = rear  = -1

#eq
def eq(vehicle):
    global front,rear

    if(rear + 1) % SIZE == front:
        print("queue full")
        return

    if front == -1:
        front = rear = 0
    else:
        rear =  (rear+ 1) % SIZE

        queue[rear] = vehicle

#dq

def dq():
    global front,rear

    if front == -1:
        print("queue empty")
        return
    
    print("vehicle passed:",queue[front])

    if front == rear:
        front = rear = -1
    else:
        front = (front + 1) % SIZE
    
eq("A")
eq("B")
eq("C")
eq("D")
eq("E")

dq()

eq("F")
print(queue)