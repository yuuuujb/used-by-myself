def reg_stu(name, age, gender, city):
    print(f'姓名：{name} 年龄：{age}  性别；{gender} 城市：{city}')
    return {"name":name, "age":age, "gender":gender, "city":city}
#位置参数 传参
stu = reg_stu( "张三" , 18, "男", "shanghai")
print(stu)
#关键字传参
stu = reg_stu(gender= "男", age=18, name="wanglin", city="beijin")
print(stu)

#组合传参  位置参数在前，关键字参数在后
stu = reg_stu("wanglin",  gender="男" , city="beijin",age=18,)
print(stu)







#默认参数
def reg_stu(name, age, gender = "男", city = "beijin"):
    print(f'姓名：{name} 年龄：{age}  性别；{gender} 城市：{city}')
    return {"name":name, "age":age, "gender":gender, "city":city}
stu = reg_stu(name = "wanglin", age = 18, )
print(stu)



def calc_data(*args, **kwargs):
    max_score = max(args)
    min_score = min(args)
    avg_score = sum(args)/len(args)

    if kwargs.get("round") is not None:
        avg_score = round(avg_score, kwargs.get("round"))

    if kwargs.get("print") :
        print(max_score, min_score, avg_score)
    return max_score, min_score, avg_score

print(calc_data(1, 2, 3,77,88,99,1000027,round=3, print=True))