# -*- coding: utf-8 -*-
"""
Created on Thu May 21 11:27:36 2026

@author: USER
"""

#%%0521_函式
def add1toN(n):
    sum = 0
    for i in range(1,n+1):
        sum += i
    
    return sum

c = int(input('1加到:'))
r = add1toN(c)
print(r)

#加總參數，起始和終點
def total(a,b):
    sum = 0
    for i in range(a,b+1):
        sum += i
    
    return sum

x = int(input('第一個數字:'))
y = int(input('第二個數字:'))
r = total(x,y)
print('%d到%d的總和為%d' % (x,y,r))

#華氏轉攝氏
def CToF(c):
    f = 1.8 * c + 32
    
    return f

c1 = int(input('請輸入華氏溫度:'))
f1 = CToF(c1)
print('攝氏溫度為:',f1)

#BMI
def BMI(t,h):
    tm = t/100
    bmi = h/(tm**2)
    return '%.2f' % bmi

t = int(input('請輸入身高:'))
h = int(input('請輸入體重:'))
bmi = BMI(t, h)
print('你的BMI:', bmi)

#計算機
def conput(p,q,s):
    r = 0
    if s == '+':
        r = p + q
    elif s == '-':
        r = p - q
    elif s == '*':
        r = p * q
    elif s == '/':
        r = p / q
    else:
        print('無法辨識運算子')
        return(0)
    return(r)

x = int(input('請輸入第一個數字:'))
y = int(input('請輸入第二個數字:'))
z = input('請輸入運算方式+-*/:')
t = conput(x, y, z)
print(t)
        
#不同參數設定
'''
'''
def trap(top,bottom,height):
    area = (top+bottom) * height / 2
    print('梯形面積為:',area)
    
trap(10,20,6)
trap(10,height=6,bottom=20)
trap(height=6,top=10,bottom=20)
#trap(6,top=10,bottom=20)

x = int(input('梯形上底:'))
y = int(input('梯形下底:'))
z = int(input('梯形高:'))

trap(x,y,z)

def teatime(dessert,drink='綠茶'):
    print('甜點是:',dessert,'飲料是',drink)

teatime('S1','blacktea')
teatime('S2')
teatime('S3','咖啡')

#%%遞迴
#階層
def dee(n):
    if n == 0:
        return 1
    return(n*dee(n-1))

#dee(5)
x = int(input('輸入階層:'))
y = dee(x)
print('%d! = %d' % (x,y))

#費氏數列
def fee(n):
    if(n == 0 or n == 1):
        return 1

    return(fee(n-1) + fee(n-2))

fee(10)









































