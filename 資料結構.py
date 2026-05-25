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

#練
lst = ['apple','orange','banana','kiwi']

cont = 0
for i in lst:
    cont += 1
    #print('list[',cont,']',' = ',i)
    print('lst[%d]=%s' % (cont,i))

#len = lst索引
for j in range(len(lst)):
    #print('list[',cont,']',' = ',i)
    print('lst[%d]=%s' % (j,lst[j]))
    
#%%Tup
'''
Tuple
List不同點
    *元素資料不可改
'''


num = (10,20,30,40,50)
fruit = ('orange','apple','banana')
#if tup only 1 el ，必後面加逗號
tup1 = (100,)
print(num[0])
print(num[4])
print(fruit[0])
print(fruit[2])
print(tup1[0])

#不可修改
tup1 = (1,2,3,4,5)
tup2 = (1,'香蕉',True)
tup3 = ('蘋果','香蕉','橘子')
print(tup3[1])
#error:數組資料不可更改
#tup3[1] = '葡萄'

#[]可以生成串列
lst = [x for x in range(1,6)]
print(lst)
tup4 = tuple([x for x in range(1,6)])
print(tup4)
for a in tup4:
    print(a,end='')

#============================================================
data = (('香蕉', 2, 34), ('芭樂', 3, 28), ('水梨', 2, 50))
total = []
print ('品  名\t數  量\t單  價\t小  計')
for t1 in data: 
    name,s1,s2 = t1
    total.append(s1 * s2)
    print(f'{name:>4}{s1:8}{s2:8}{total[-1]:8}')
print(f'總  計:{sum(total):23}')

#%%f字串輸出
'''
score
'''
score = 85
print(f'你的成績為{score}分')
#格式化
print(f'你的成績為{score:5d}分')
avg = 86.6666666666666
print(f'平均成績:{avg:.2f}')

#
a,b = 10,20
print(f'{a} + {b} = {a+b}')

#<靠左，>靠右
name = 'Amy'
print(f'{name:<10}分')

#置中
title = '成績單'
print(f'{title:^20}')

#補0
num = 7
print(f'學生編號:{num:03d}')
print(f'學生編號:{num:0>3}')
money = 1234567
print(f'金額:{money:,}')

#
name1 = 'Amy'
score1 = 95
name2 = 'Bob'
score2 = 10
print(f'{'姓名':<8}{'成績':<5}')
print(f'{name1:<10}{score1:<5}')
print(f'{name2:<10}{score2:<5}')



#%%習題5~9
'''
#-------------------------------------------------------

【習題5】：
請建立以下成績串列：
scores = [80, 55, 90, 45, 70, 60]
請統計有幾位學生及格。
及格條件：60 分以上。
'''

scores = [80, 55, 90, 45, 70, 60]
sum = 0
for st in scores:
    if st > 60:
        sum +=1
print(f'共有{sum}位及格')


'''
#-------------------------------------------------------

【習題6】：
請建立以下成績串列：
scores = [80, 55, 90, 45, 70, 60]
請將所有及格成績放入新的串列 pass_scores。
'''

pass_scores = []
for st in scores:
    if st > 60:
        pass_scores.append(st)
print(pass_scores)

'''
#-------------------------------------------------------

【習題7】：
請設計一個程式，讓使用者可以一直輸入成績，直到輸入 -1 結束。
請將有效成績存入串列 scores。
最後輸出：
所有成績
人數
總分
平均

【習題8】：
延續上一題，請加入成績範圍檢查：
輸入 -1 結束
成績必須是 0～100
不合法的成績不加入串列
最後輸出所有有效成績與平均

'''

ClassScores = []
num,sum,avg = 0,0,0
while True:
    x = int(input('輸入成績:'))
    
    if x == -1:
        break
    if x < 0 or x > 100:
        print('請輸入有效數字')
        continue
    
    ClassScores.append(x)
    num += 1
    sum += x
    if num > 1:
        avg = sum/num
#所有成績
print('所有成績:',ClassScores)
print(f'人數:{num},總分:{sum},平均:{avg}')

'''
#-------------------------------------------------------

【習題9】：
請建立一個完整的班級成績分析程式。
使用者可以一直輸入學生成績，輸入 -1 結束。
規則：
成績必須是 0～100
不合法成績不加入串列
最後輸出：
所有有效成績
人數
總分
平均
最高分
最低分
及格人數
不及格人數
成績由高到低排序

'''
ClassScores = []
num,sum,avg = 0,0,0
MAX,min,Snum,Fnum = 0,100,0,0
#ScoreSort = []
while True:
    x = int(input('輸入成績:'))
    
    if x == -1:
        break
    if x < 0 or x > 100:
        print('請輸入有效數字')
        continue
    
    ClassScores.append(x)
    num += 1
    sum += x
    if num > 1:
        avg = sum/num
        
    if x > MAX:
        MAX = x
    if x < min:
        min = x
    if x < 60:
        Fnum += 1
    if x >= 60:
        Snum += 1

        
#所有成績
print('所有成績:',ClassScores)
print(f'人數:{num},總分:{sum},平均:{avg},最高分:{MAX},最低分:{min},\n\
      及格人數:{Snum},不及格人數:{Fnum},')
ClassScores.sort(reverse=True)

print('成績排序:',ClassScores)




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

#%%0525集合
set1 = set()
print(set1)

#建立集合
set2={1,3,5}
print(set2)
#串列建立集合
set3 = set([x for x in range(1,6)])
print(set3)
#數組建立集合
set4 = set((6,7,8))
print(set4)
set5 = set((1,1,2,2,3,3,4,4))
print(set5)
#集合加入元素
set6 = {1,5,8}
set6.add(15)
print(set6)
#集合元素刪除
set7 = {1,5,8}
set7.remove(8)
print(set7)
#=============================================================
#集合關係
math = {'Kevin','Peter','Eric'}
physics = {'Peter','Nelson','Tom'}
#交集
both = math & physics
print(both)

#聯集------------------
Both = math | physics
#union
math.union(physics)
print(Both)

#差集-----------------
#different
dif = math - physics
print(dif)
Dif = math.difference(physics)
print(Dif)

#互斥
sym = math ^ physics
print(sym)

Sym = math.symmetric_difference(physics)
print(Sym)

#集合to串列
fruits = ['apple', 'banana', 'orange', 'apple','banana']
print('原串列資料：', fruits)
set2 = set(fruits)
print('串列轉換為集合後：', set2)
lst1 = list(set2)
print('新串列資料：', lst1)
for a in set2:
    print(a)

#set.clear():刪除集合元素
lamgs = {'Kevin','Peter','Eric'}
print(lamgs)
result = lamgs.clear()
print(result)

#set.discard(ele)，可以刪除不再串列之元素
lamgs = {'Kevin','Peter','Eric'}
print(lamgs)
lamgs.discard('Kevin')
lamgs.discard('c')
print(lamgs)

#set.copy()
#copy為建立新的串列和原串列為不同位址，產生變化後會與原本不同
#使用 = 為相同位址，則產生變化後會與原本相同
lamgs = {'Kevin','Peter','Eric'}
Lamgs = lamgs.copy()
LLamgs = lamgs
Lamgs.add('Frank')
LLamgs.add('Alex')
print(lamgs)
print(Lamgs)
print(LLamgs)

#set1.update(set2)
a = {'Kevin','Peter','Eric'}
b = {'Peter','Nelson','Tom'}

a.update(b)
print(a)
print(b)


#%%字典

dict1 = {'香蕉':20,'蘋果':50,'橘子':30}
print(dict1)
print(dict1['蘋果'])
print(dict1.get('蘋果'))

#若key重複，後面會覆蓋前面，且沒有報錯
dict2 = {'香蕉':20,'蘋果':50,'橘子':30,'香蕉':25}
print(dict2)
print(dict2['香蕉'])

#使用輸入字串去查字典
bt = {'A':'內向穩重','B':'外向樂觀','O':'自信堅強','OB':'聰明自然'}
bn = input('請輸入查詢的血型:')
blood = bt.get(bn)
if blood == None:
    print('無此血型')
else:
    print(bn+'此血型個性:'+bt[bn])

#-------------------------------------------------------

dict5 = {'香蕉':20,'蘋果':50,'橘子':30}
dict5['橘子'] = 45
print(dict5['橘子'])
dict5['鳳梨'] = 40
print(dict5)
#-------------------------------------------------------

dict6 = {'香蕉':20,'蘋果':50,'橘子':30}
del dict6['蘋果']
print(dict6)
dict6.clear()
print(dict6)
del dict6
#print(dict6)  無法列印不存在的字典
#-------------------------------------------------------

dict7 = {'香蕉':20,'蘋果':50,'橘子':30}
print('香蕉' in dict7)
print('鳳梨' not in dict7)
#-------------------------------------------------------

dict8 = {"李大年":88, "陳美玲":95, "張思涵":62}
name = input("輸入學生姓名：")
if name in dict8:  
    print(name + "的成績為 " + str(dict8[name]))
else:  
    score = int(input("輸入學生分數："))
    dict8[name] = score
    print("字典內容：" + str(dict8))
    
print(dict8)

#---------------------------------------------------
datas = {'A001':['汽水',25],'A005':['公主麵',10],'A006':['口香糖',8],'A003':['冰棒',20]}
num=input('請輸入貨號：')
if num not in datas:
    print(f'貨號：{num} 不存在')
    name=input('請輸入品名：')
    money=int(input('請輸入售價：'))
    datas[num]=[name,money]
d = datas.get(num)
print(f'貨號：{num} 品名：{d[0]} 售價：{d[1]}元')
#------------------------------------
dict9 = {'香蕉':20,'蘋果':50,'橘子':30}
allkeys = dict9.keys()
print(allkeys)
#print(allkeys[1])
#keys()函數回傳為串列，以致傳出來的為dict_keys，以串列顯示而非字典
lst1 = list(allkeys)
print(lst1[1])
type(lst1)
#-------------------------------------------
dict10 = {'金牌':28,'銀牌':36,'銅牌':33}
keys10 = dict10.keys()
lst10 = list(keys10)
for i in lst10:
    print(i + ':' + str(dict10[i]))
#-------------------------------------------------------

dict11 = {'香蕉':20,'蘋果':50,'橘子':30}
total = dict11.items()
print(total)
lst3 = list(total)
print(lst3[1])
print(lst3[1][0])
print(lst3[1][1])
#-------------------------------------------------------

sports = {'Tom':['籃球','美式足球'],
                  'Simon':['棒球'],
                  'James':['籃球','美式足球','棒球']}
for name,fsport in sports.items():
	print('%s 最喜歡的運動是：' % name)
	for a in fsport:
		print('',a)

#-------------------------------------------------------

user_data = {'Amy':{'lname':'陳', 'fname':'美玲', 'city':'台北市'},
             'Simon':{'lname':'李', 'fname':'大年', 'city':'新北市'},
             'Kelly':{'lname':'林', 'fname':'怡君', 'city':'桃園市'}}

for ename, data in user_data.items():
    print('%s 的基本資料為：' % ename)
    cname = data['lname'] + data['fname']
    print('姓名：', cname)
    print('居住城市：', data['city'])
    print()
#-------------------------------------------------------

user_data = {'Amy':{'lname':'陳', 'fname':'美玲', 'city':'台北市'},
             'Simon':{'lname':'李', 'fname':'大年', 'city':'新北市'},
             'Kelly':{'lname':'林', 'fname':'怡君', 'city':'桃園市'}}

for ename, data in user_data.items():
    print('%s 的基本資料為：' % ename)
    cname = data['lname'] + data['fname']
    print('姓名：', cname)
    print('居住城市：', data['city'])
    print()


# %%================================================