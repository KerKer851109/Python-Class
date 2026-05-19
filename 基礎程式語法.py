# -*- coding: utf-8 -*-
"""
Created on Mon May 18 15:07:22 2026

@author: USER
"""
x = 1
#20260518
#輸出
print('1.輸出')
print('my first python PG')
'''
變數輸出方式兩種
1.用,相隔
2.f""
'''
print('my ', x , ' python PG')
print(f"my {x} python PG")
print('')

#20260519
#換行
print('2.換行')
print(1+2+3+4+5+6+7\
      +8+9+10)
print('')
    
'''
跳脫字元
def:字串中加入\能讓後面的符號成為字串，並且\不在字串中
*使用r""會直接讓符號變成字串，所以裡面就自然不會有跳脫字元
'''
print('3.跳脫字元')
print('my \'1\' python PG')
print(r"my '1' python PG/")
print('')

#變數
#同行宣告方式，逗號或是分號
#輸出變數，同第一項輸出之3
a = 10 ; b = 20
c,d = 30, 40
print('4.變數輸出')
print(f"a的變數值 = {a}, b的變數值 = ",b)
print('')




    