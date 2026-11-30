#函数案例1
def triangle_area(l , h):
    """
    计算三角形的面积公式
    :param l : 底边长度
    :param h : 高长度
    :param  :面积
    """
    area = l * h / 2
    return area
print(triangle_area(2,3))


#函数案例2
#
# i = input("输入字符")
# def judge_yuan(i):
#     s0 = 0
#     for char in i:
#         if char in "a":
#             s0 += 1
#         elif char in "e":
#             s0 = s0 + 1
#         elif char in "i":
#             s0 = s0 + 1
#         elif char in "o":
#             s0 = s0 + 1
#         elif char in "u":
#             s0 = s0 + 1
#         elif char in "A":
#             s0 = s0 + 1
#         elif char in "E":
#             s0 = s0 + 1
#         elif char in "I":
#             s0 = s0 + 1
#         elif char in "O":
#             s0 = s0 + 1
#         elif char in "U":
#             s0 = s0 + 1
#         else:
#             pass
#     print(s0)
# judge_yuan(i)
#这写的都是什么啊，完全屎来的
def count_aeiou(s):
    count = 0
    for char in s:
        if char in "aeiouAEIOU":
            count += 1
    return count
print(count_aeiou("hello"))



#函数案例3
def fun_score(s_list):
    max_score = max(s_list)
    min_score = min(s_list)
    avg_score = round(sum(s_list)/ len(s_list), 1)
    return max_score, min_score, avg_score
s_list = [415, 532, 371, 712, 497]
max_score, min_score, avg_score = fun_score(s_list)
print(max_score, min_score, avg_score)



