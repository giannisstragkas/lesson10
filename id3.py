x = [1, 2] # list mutable [1, 2] => [1, 3, 5] with elements: mut/imm
print(f"x: {id(x)}, x[0]: {id(x[0])}, x[1]: {id(x[1])}")
print('')
y = x
print(f"y: {id(y)}, y[0]: {id(y[0])}, y[1]: {id(y[1])}")
print('')
y = x.copy() # y = x[:]
print(f"y: {id(y)}, y[0]: {id(y[0])}, y[1]: {id(y[1])}")
print('')
y[1] = 3 # y = [1, 3]
print(f"x[1, 2]: {id(x)}, x[0]: {id(x[0])}, x[1]: {id(x[1])}")
print(f"y[1, 3]: {id(y)}, y[0]: {id(y[0])}, y[1]: {id(y[1])}")
print(f"3: {id(3)}")