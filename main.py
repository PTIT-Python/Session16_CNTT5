from functools import reduce

def demo(user_list, **kwargs):
    user_list.append(kwargs)
    
def filter_list(score):
    return score % 2 == 0

def map_list(score):
    return score + 5

def reduce_function(acc, cur):
    print(f"{acc} - {cur}")
    return acc + cur

def sort_function(a):
    return len(a)

def filter_less_than_50(score):
    return score >= 50

def increase_score(score):
    return score + 5 if score <=95 else 100

def calculate_score(acc, score):
    return acc + score

def main():
    # my_dict = {
    #     "name": "Nguyễn Văn A",
    #     "age": 16,
    #     "abc": "Abc"
    # }
    # my_string = "Hello, I'm {name}, I'm {age} year old."
    
    # new_string = my_string.format_map(my_dict)
    
    # print(new_string)
    # my_string = "Xin chào mọi người"
    
    # help(my_string.maketrans)
    
    # my_string_translate = my_string.maketrans("Xi", "Mk", "c")
    
    # print(my_string.translate(my_string_translate))
    # print(my_string.replace("Xi", "Mk"))
    
    scores = [40, 90, 20, 70, 65, 98, 100, 20]
    # scores = [score + 10 for score in scores if score < 96]
    
    # print(scores)
    
    # under_score = list(map(map_list, scores))
    
    # print(under_score)
    
    # result = reduce(reduce_function, scores, 0)
    
    # print(result)
    
    provinces = ["Tp. Hồ Chí Minh", "Hà Nội", "Hải Phòng", "Đà Nẵng"]
    # provinces = [10, 3, 5, 4]
    
    # scores.sort()
    # scores.reverse()
    
    # print(scores)
    
    '''
        Cho scores = [40, 90, 20, 70, 65]
            - filter: Những điểm < 50
            - map: Tăng 5 điểm, nếu như vượt quá 100 điểm, để là 100 điểm
            - reduce: Tính trung bình điểm
            - sort: Sắp xếp tăng dần, giảm dần
    '''
    
    # ld_function = lambda score: (
    #     score * 2
    # )
    
    # print(ld_function(20))
    
    # print(list(filter(filter_less_than_50, scores)))
    # print(list(map(increase_score, scores)))
    # print(reduce(calculate_score, scores, 0)/len(scores))
    
    print(list(filter(lambda score: score >= 50, scores)))
    print(list(map(lambda score: score + 5 if score <= 95 else 100, scores)))
    print(reduce(lambda acc, score: acc + score, scores, 0)/len(scores))

    # scores_2 = scores
    # scores.append(100)
    # scores.sort()
    
    # print(scores_2)

if __name__ == "__main__":
    main()