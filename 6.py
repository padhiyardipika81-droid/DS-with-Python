back_stack = []
forward_stack = []
current = "Home"

def visit(place):
    global current
    back_stack.append(current)
    current = place
    forward_stack.clear()

def back():
    global current
    if not back_stack:
        print("No previous place")
        return
    forward_stack.append(current)
    current = back_stack.pop()

def forward():
    global current
    if not forward_stack:
        print("No forward place")
        return
    back_stack.append(current)
    current = forward_stack.pop()

visit("A")
visit("B")
visit("C")

back()
back()

forward()

visit("D")

print("Current:", current)
print("Back Stack:", back_stack)
print("Forward Stack:", forward_stack)