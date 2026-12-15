from sortviz import *

data = sorted_data(67)
results = benchmark_many(
    ALGORITHMS,
    data
)
for result in results:
    print(result)

arr = sorted_data(20)
tracer1 = Tracer()
print('BUBBLE')
for step in bubble_sort(arr, tracer1):
    print(step)
print(tracer1.summary())

tracer2 = Tracer()
print('COUNTING')
for step in counting_sort(arr, tracer2):
    print(step)
print(tracer2.summary())

tracer3 = Tracer()
print('HEAP')
for step in heap_sort(arr, tracer3):
    print(step)
print(tracer3.summary())

tracer4 = Tracer()
print('INSERTION')
for step in insertion_sort(arr, tracer4):
    print(step)
print(tracer4.summary())

tracer5 = Tracer()
print('SELECTION')
for step in selection_sort(arr, tracer5):
    print(step)
print(tracer5.summary())

tracer6 = Tracer()
print('MERGE')
for step in merge_sort(arr, tracer6):
    print(step)
print(tracer6.summary())

tracer7 = Tracer()
print('QUICK')
for step in quick_sort(arr, tracer7):
    print(step)
print(tracer7.summary())

tracer8 = Tracer()
print('SHELL')
for step in shell_sort(arr, tracer8):
    print(step)
print(tracer8.summary())