# -*- coding: utf-8 -*-
"""
Created on Mon May 18 15:07:22 2026

@author: USER
"""
x = 1
#20260518
#輸出
'''
\n換行
\r切到行首，同時清除前面字串
'''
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
print('4.變數輸出')
print(f"a的變數值 = {a}, b的變數值 = ",b)
c,d,e = 30, 40, 50
p = c + d + e + 100
print('p = ',p)
print('')

#執行期錯誤
print('5.執行期錯誤')
'''
--TypeError: unsupported operand type(s) for +: 'int' and 'str'--
def:+號無法使用在int和str之間
ex:
    a = 123
    b = 'Something'
    c = a + b //報錯
'''
print('')

#輸出範例
print(10+20)
print('茶葉' + '蛋') 
print(50-20)
print(5 + True)    #6布林值計算
print(6 - False)
print('----------')
print(6*3)
print(3*'xyz')    #連續字串_xyzxyzxyz
print(7/3)     #商數_取小數_2.3333333333333335
print(7//3)    #商數_取整_2
print(7%3)    #餘數_1
print('----------')
print(9**2)    #指數9的2次
'''
30
茶葉蛋
30
6
6
----------
18
xyzxyzxyz
2.3333333333333335
2
1
----------
81
'''
print('')
#----------------------------------------------------------
#格式化輸出
a = 123
b = 789.123
c = 'Python'
#至少5個字，不夠左邊補空格
print('%5d' % a)
#完整10個字
#*包含小數點及點後數字總共10位，不夠前面補空格
#小數點後為4位，太多去掉太少補0
print('%10.4f' % b)
#至少8個字，不夠左邊補空格
print('%8s' % c)

#----------------------------------------------------------

#input輸入字串
name = input('請輸入姓名:')
print('姓名:',name)
#input輸入字串轉成數值計算
cost = eval(input('請輸入價格:'))
dis = int(cost * 0.8)
print('折扣後價格 = ',dis)

#----------------------------------------------------------

'''
輸入圓半徑,求出下列項目:
    圓周長:2*圓周率*半徑
    圓面積:圓周率*半徑*半徑
    圓體積:圓周率*半徑*半徑*半徑*4/3
    圓周率:3.1415926
'''
PI = 3.1415926
D = eval(input('請輸入半徑:'))
周長 = 2*PI*D
面積 = PI*D*D
體積 = (PI*(D**3)*4)/3

print('圓周長 : ','%10.2f' % 周長)
print('圓面積 : ','%10.2f' % 面積)
print('圓體積 : ','%10.2f' % 體積)

#----------------------------------------------------------

'''
輸入國文、英文、數學成績並計算三科總分與平均，
最後輸出總分與平均(小數2位)
'''
name = input('姓名:')
ch = eval(input('請輸入國文成績:'))
en =  eval(input('請輸入英文成績:'))
math = eval(input('請輸入數學成績:'))
to = ch + en + math
al = to/3

print('總分 : ','%10.2f' % to)
print('平均 : ','%10.2f' % al)
print('%s,\n總分:%d,\n平均:%d,\n' % (name,to,al))

#----------------------------------------------------------

#判斷輸入數值
num = eval(input('請輸入:'))
if num > 0 :
    print('輸入的數值',num,'大於0')
print('end')

#判斷成績及格
score = eval(input('請輸入分數:'))
if score >= 60 :
    print('及格')
else :
    print('不及格')


#判斷半徑正數
PI = 3.1415926
r = eval(input('請輸入圓半徑:'))
if r >= 0 :
    面積 = PI*r*r
    print('面積:',面積)
else :
    print('不可為負數')  

    
#----------------------------------
#0520
#輸入考試成績判斷成績評比
d = eval(input('請輸入成績:'))
if d > 100:
    print('重新輸入')
elif d >= 90:
    print('優等')
elif d >= 80 :
    print('甲等')
elif d >= 70 :
    print('乙等')
elif d >= 60 :
    print('丙等')
else :
    print('不及格')
    
#巢狀
d = eval(input('請輸入成績:'))
if d > 100:
    print('重新輸入')
else :
    if d >= 90:
        print('優等')
    else :
        if d >= 80 :
            print('甲等')
        else :
            if d >= 70 :
                print('乙等')
            else :
                if d >= 60 :
                    print('丙等')
                else:
                    print('不及格')

#奇偶判斷
n = eval(input('請輸入數值:'))
if n%2 == 0:
    print('偶數')
else:
    print('奇數')


#迴圈
for i in range(18,11,-1):
    print(i)

#連續家法
j = 0
for i in range(101):
    j += i
print(j)




























