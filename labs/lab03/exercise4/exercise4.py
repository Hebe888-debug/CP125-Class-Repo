# Lab 03 Exercise 4: Weather Trend Analyzer
def has_warming_trend (temp):
    for i in range (len(temp)-2):
        if temp[i]<temp[i+1]<temp[i+2]:
            return True
    return False