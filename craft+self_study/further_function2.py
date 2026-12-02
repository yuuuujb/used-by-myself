#需求1
out_line = lambda :print("-----------------")
out_line()

#需求2
add = lambda x, y: x + y
print(add(1, 2))


#需求3 对列表进行字符个数排序操作    在原有函数基础上进行改进，变成个性化的函数在，这个时候的函数效果 就可以根据实际情况进行改变
                                #方法调用，高阶函数的使用
data_list = ["C++", "C", "Python", "Java", "JavaScript", "JavaScript"]
data_list.sort(key = lambda item: len(item))
print(data_list)