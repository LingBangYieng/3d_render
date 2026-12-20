from vec import *


a = vec(1, 2, 3)
b = vec(3, 2, 1)

vec.ndigits_str = 3

print("a * b: ", a * b) # mul vec, vec
print("a * 3: ", a * 3) # mul vec, int
print("a * 3: ", a * 3.1) # mul vec, float
print("a / 3: ", a / 3) # truediv vec, float
print("a / 3: ", a / 3.1) # truediv vec, float
print("a + b: ", a + b) # add vec, vec
print("a - b: ", a - b) # sub vec, vec
print("a ^ b: ", a ^ b) # xor vec, vec

print("a.normalize(): ", a.normalize()) 
print("a.mag: ", a.mag)
print("a.dot(b): ", a.dot(b))
print("a.cross(b): ", a.cross(b))