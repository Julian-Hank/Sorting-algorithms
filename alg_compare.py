import random as r
import time as t
from bubble_sort import bubble_sort
from cocktail_shaker_sort import cocktail_sort
from insertion_sort import insertion_sort
from selection_sort import selection_sort
from bucket_sort import bucket_sort
from quick_sort import quick_sort 

def clone_data(data):
    cloned_data = data.copy()
    return cloned_data

n = 6000
data = []

for i in range(n):
    data.append(i) 
r.shuffle(data)


d_bubble, time_bubble = bubble_sort(clone_data(data))
print(f"Bubblesort: \nTime needed: {time_bubble} seconds \n")

d_cocktail, time_cocktail = cocktail_sort(clone_data(data))
print(f"Cocktailsort: \nTime needed: {time_cocktail} seconds \n")

d_insertion, time_insertion = insertion_sort(clone_data(data))
print(f"Insertionsort: \nTime needed: {time_insertion} seconds \n")

d_selection, time_selection = selection_sort(clone_data(data))
print(f"Selectionsort: \nTime needed: {time_selection} seconds \n")

d_bucket, time_bucket = bucket_sort(clone_data(data))
print(f"Bucketsort: \nTime needed: {time_bucket} seconds \n")

q_bucket, time_quick = quick_sort(clone_data(data))
print(f"Quicksort: \nTime needed: {time_quick} seconds \n")

# start_time = t.time(); sorted(clone_data(data)); print(f"Python integrated sorted function: \nTime needed: {t.time() - start_time} seconds")