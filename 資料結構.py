# -*- coding: utf-8 -*-
"""
Created on Thu May 21 15:20:45 2026

@author: USER
"""
import random as rd
import random
#%%0521_list
#list
score = [96, 58, 73, 30, 6] 
print('score 串列第 1 個元素為 ', score[0])
print('score 串列第 2 個元素為 ', score[1])
print('score 串列第 3 個元素為 ', score[2])
print('score 串列第 4 個元素為 ', score[3])
print('score 串列第 5 個元素為 ', score[4])
print()
print('score 串列第 5 個元素為 ', score[-1])
print('score 串列第 4 個元素為 ', score[-2])
print('score 串列第 3 個元素為 ', score[-3])
print('score 串列第 2 個元素為 ', score[-4])
print('score 串列第 1 個元素為 ', score[-5])

score = [96, 58, 73, 30, 6] 
count = 0
for i in score:
    print(f'score 串列第 {count + 1} 個元素為 {score[count]}')
    count+=1

#串列特定擷取
score = [96, 58, 73, 30, 6] 
print('score 串列中所有元素為：', score[:])
print('score 串列中第 1~3 個元素為 ', score[0:3])
print('score 串列中第 2~4 個元素為 ', score[1:4])
print('score 串列中第 1、3、5 個元素為 ', score[0:5:2])
#-------------------------------------------------------

score = [96, 58, 73, 30, 6] 
print('score 串列中所有元素為：', score[:])
print('score 串列中元素個數為 ', len(score))
print('score 串列中的最小值為 ', min(score))
print('score 串列中的最大值為 ', max(score))
print('score 串列中所有元素的總和為 ', sum(score))
#-------------------------------------------------------

score = [96, 58, 73, 30, 6] 
print('score 串列中所有元素為：', score[:])
print('score 串列中第 1~3 個元素的最小值為 ', min(score[0:3]))
print('score 串列中第 2 個元素以後的最大值為 ', max(score[1:]))
print('score 串列中最後 3 個元素中的最小值為 ', min(score[-3:]))
#-------------------------------------------------------

list1 = [] 
for a in range(1, 6):
    txt = '請輸入第 ' + str(a) + ' 位評審的分數：'
    score = eval(input(txt))
    list1.append(score)     
print('該選手的總分為：', sum(list1))
#-------------------------------------------------------
#%%習題2~4
'''
#-------------------------------------------------------

【習題2】：
請設計一個成績統計程式，功能如下：
使用者可以一直輸入成績
輸入 -1 結束
成績必須在 0～100 之間
程式需要統計：
總分
人數
平均
最高分
最低分
'''

num = 0
sum = 0
avg = 0
MAX = 0
MIN = 0
while True:
    x = eval(input('請輸入成績(輸入-1結束):'))
    if x == -1:
        print('輸入完畢')
        break
    num += 1
    sum += x
    if num > 0:
        avg = sum/num
    if x > MAX:
        MAX = x
    if x < MIN or num == 1:
        MIN = x
print('人數:%d,總分:%d,平均:%d,最高分:%d,最低分:%d' % (num,sum,avg,MAX,MIN))

'''
#-------------------------------------------------------

【習題3】：
請建立一個函式 get_grade(score)，依照成績回傳等第：

分數	等第
90 以上	A
80～89	B
70～79	C
60～69	D
60 以下	E

使用者輸入成績後，程式輸出等第。
'''
st = ''
def get_grade(score):
    if score >= 90:
        st = 'A'
    else:
        if score >= 80:
            st = 'B'
        else:
            if score >= 70:
                st = 'C'
            else:
                if score >= 60:
                    st = 'D'
                else:
                    st = 'E'
    return st

x = int(input('請輸入成績:'))
c = get_grade(x)
print('你的成績為:',c)

'''
#-------------------------------------------------------

【習題4】：
請撰寫一個購物金額計算程式。

使用者可以輸入多筆商品金額，輸入 0 表示結束。

規則如下：

每次輸入一筆商品金額
輸入 0 結束
金額不可小於 0
結束後輸出：
商品總數
消費總金額
若消費總金額達 1000 元，打 9 折
最後輸出應付金額
'''
c = 0
while True:
    x = eval(input('請輸入金額:'))
    if x < 0:
        continue
    if x == 0:
        break
    c += x
    
if c >= 1000:
    c = c * 0.9

print('應付金額:',c)
#%%0522_list
'''
append:
    *只含一參數
    *一次只能一個元素
    *沒有回傳值
'''
lst1=[1,2,3,4,5,6]
print(lst1)
a = lst1.append(7)
print(a)
b = lst1.append([8,9])
print(b)
print(lst1)

#%%0522_函數

#import random as rd
#函式別名呼叫

lst = []
for i in range(1,8):
    r = rd.randint(1, 49)
    lst.append(r)

print('本期熱透號碼為:',end = ' ')
for j in lst:
    print(j,end = ' ')
print()
for a in lst:
    print('%4d' % a ,end='')

#消除重複
'''
建立50個元素的List
透過索引的方式，原所有值為0，生成過的數字之相對的索引設為1
判斷若索引為0
    判斷為非重複之後再加入串列    
'''
lotto = []
checkNum = []

for a in range(50):
    checkNum.append(0)

count = 1
while count <= 6:
    randNum = rd.randint(1, 49)

    if checkNum[randNum] == 0:
        lotto.append(randNum)   
        count += 1
    checkNum[randNum] = 1

print('樂透號碼是：\n',end = '')

for a in lotto:
    print(a, end = ' ')

#集合方式消除重複
lotto = []
n = 1
while n <= 6:
    randNum = rd.randint(1, 49)
    if randNum not in lotto:
        lotto.append(randNum)
        n += 1
print('樂透號碼是：\n',end = '')
for a in lotto:
    print('%4d' % a, end = ' ')

#排序
#由小到大
lotto.sort()
#由大到小
lotto.sort(reverse=True)
#lotto.sort(,,,,True)

#%%二維串列
scores = [[85,95,72],
          [95,100,63],
          [83,78,89],
          [72,98,87],
          [68,100,100]]
for a in range(5):
    total = 0 
    for b in range(3):
        total += scores[a][b]
    scores[a].append(total)
for c in range(5):
    print('學生', c + 1, '的總分為：', scores[c][3])

#二維隨機生成，輸入串列大小
rows = eval(input('請輸入二維串列的第一維數量(列數)：'))
cols = eval(input('請輸入二維串列的第二維數量(欄數)：'))
lst = []
for a in range(rows):
    lst.append([])  
    for b in range(cols):
        lst[a].append(random.randint(1, 100))
print('此二維串列為：', lst)
print()
for a in range(rows):
    for b in range(cols):
        print('lst[%d][%d] = %3d' % (a, b, lst[a][b]))

#%%
#預判

ClassScores = []
while True:
    chi = int(input('輸入國文成績:'))
    mat = int(input('輸入數學成績:'))
    eng = int(input('輸入英文成績:'))
    
    stuS = [chi,mat,eng]
    ClassScores.append(stuS)
    
    end = int(input('輸入0結束:'))
    if end == 0:
        break


for Stui in ClassScores:
    for depS in Stui:
        break

# %%================================================