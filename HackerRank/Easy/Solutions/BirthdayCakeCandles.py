import math
import os
import random
import re
import sys


# solution 1
def birthdayCakeCandles(candles):
    # get the max number in the candles array
    if not 1<=len(candles)<=100000:
        return None
    tallest = max(candles)
    if not 1<=tallest<=10000000:
        return None
    initial_num = 1
    for i in range(1,len(candles)):
        if candles[i] == tallest :
            initial_num+=1
    return initial_num

# solution 2
def birthdayCakeCandles_2(candles):
    # order the array
    if not 1<=len(candles)<=100000:
        return None
    sortedCandles = sorted(candles, reverse=True)
    tallest = sortedCandles[0]
    if not 1<=tallest<=10000000:
        return None
    nums = sortedCandles.count(tallest)
    return nums

def birthdayCakeCandles_3(candles):
    if not 1<=len(candles)<=100000:
        return None
    tallest = max(candles)
    if not 1<=tallest<=10000000:
        return None
    nums = candles.count(tallest)
    return nums

res = birthdayCakeCandles([4,4,1,4,1000000021,1210000000,2,3,1,9])
print("RES : ", res)
# birthdayCakeCandles_2([4,4,1,4,1000000021,1210000000,2,3,1,9])