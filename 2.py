stack = []

stack.append("H")
stack.append("E")
stack.append("L")
stack.append("L")
stack.append("o")

print("text:","".join(stack))

stack.pop()
print("After undo:","".join(stack))

stack.pop()
print("after second undo","".join(stack))
