import sortviz.algorithms as alg
from sortviz.core import *
from sortviz.datasets import random_data, reversed_data, sorted_data
from sortviz.analysis.benchmark import benchmark_many


algorithms = {
    "Bubble": alg.bubble_sort,
    "Selection": alg.selection_sort,
    "Insertion": alg.insertion_sort,
    "Merge": alg.merge_sort,
    "Quick": alg.quick_sort,
    "Heap": alg.heap_sort,
    "Shell": alg.shell_sort,
    "Counting": alg.counting_sort
}
data = sorted_data(67)
results = benchmark_many(
    algorithms,
    data
)
for result in results:
    print(result)

arr = sorted_data(20)
tracer1 = Tracer()
print('BUBBLE')
for step in alg.bubble_sort(arr, tracer1):
    print(step)
print(tracer1.summary())

tracer2 = Tracer()
print('COUNTING')
for step in alg.counting_sort(arr, tracer2):
    print(step)
print(tracer2.summary())

tracer3 = Tracer()
print('HEAP')
for step in alg.heap_sort(arr, tracer3):
    print(step)
print(tracer3.summary())

tracer4 = Tracer()
print('INSERTION')
for step in alg.insertion_sort(arr, tracer4):
    print(step)
print(tracer4.summary())

tracer5 = Tracer()
print('SELECTION')
for step in alg.selection_sort(arr, tracer5):
    print(step)
print(tracer5.summary())

tracer6 = Tracer()
print('MERGE')
for step in alg.merge_sort(arr, tracer6):
    print(step)
print(tracer6.summary())

tracer7 = Tracer()
print('QUICK')
for step in alg.quick_sort(arr, tracer7):
    print(step)
print(tracer7.summary())

tracer8 = Tracer()
print('SHELL')
for step in alg.shell_sort(arr, tracer8):
    print(step)
print(tracer8.summary())