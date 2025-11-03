from functools import reduce

if __name__ == '__main__':
    pow = lambda a, b: a ** b
    print(pow(5, 2))
    nums = [-1,1, 2, 3, 4, 5]
    result = filter(lambda num: num % 2 ==0 ,nums)
    print (list(result))
    sen = ["das","dhgs","fhdbh","fdh"]
    result_sen = filter(lambda s: len(s)>3 , sen)
    print(list(result_sen))
    result_sum = reduce(lambda x,s: x+s , nums)
    print(result_sum)
    result_wor =filter (lambda s: str(s).startswith('d'),sen)
    print(list(result_wor))



