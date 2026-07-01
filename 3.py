from collections import deque

urgent = deque()
normal = deque()

normal.append("A")
normal.append("B")
urgent.append("C")
normal.append("D")
urgent.append("E")

while urgent or normal:
    if urgent:
        print("print:",urgent.popleft())
    else:
        print("print",normal.popleft())


 
