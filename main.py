from algorithms.heap import heap_sort
from core import Tracer

arr = [4, 10, 3, 5, 1]

tracer1 = Tracer()

for step in heap_sort(arr, tracer1):
    print(step)

print(tracer1.summary())

from algorithms.counting import counting_sort
tracer2 = Tracer()
arr = [4, 2, 2, 8, 3, 3, 1]

for step in counting_sort(arr, tracer2):
    print(step)
print(tracer2.summary())