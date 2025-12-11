import random as r
import time as t
from sorted_check import *

data = [1,2,3,4,5,6,7,8]
r.shuffle(data)


def bogo_sort(d):
    start_time = t.time()
    while not is_sorted(d):
        r.shuffle(d)
        print(d)
    return d, t.time() - start_time


sorted_data,time = bogo_sort(data)
time = float(str(time)[:4])
print(f"{data} \n time needed: {time} seconds")