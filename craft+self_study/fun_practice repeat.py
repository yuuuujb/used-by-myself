#案例1  AQI统计
def aqi_stats(values, standard=75):
    if not values:
        return 0,0,0
    avg_value = round(sum(values) / len(values), 1)
    max_value = max(values)
    s0 = 0
    for s in values:
        if s > standard:
            s0 += 1
    return avg_value, max_value, s0
list1 = [23, 78, 90, 64, 75]
avg_value, max_value, s0 = aqi_stats(list1)
print(avg_value, max_value, s0)
print(aqi_stats([45, 82, 120, 68, 95]))       # 期望 (82.0, 120, 3)
print(aqi_stats([45, 82, 120, 68, 95], 50))   # 期望 (82.0, 120, 4)
print(aqi_stats([]))                          # 期望 (0, 0, 0)