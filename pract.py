import random as rm
import time
import string

spesial_symvols =str(""",'"[]{}./""")
list_of_litters = string.ascii_lowercase + string.ascii_uppercase + spesial_symvols
# len_list_of_litters = len(list_of_litters)
# print(len_list_of_litters)

count = int(input('Введите количество символов: '))
print(type(count))

print(f'Нажмите "enter" чтобы начать')
start = input('')
a=0
mistake = 0
starttime=time.time()
list_of_mist=[]


while a != count:

    display_litter = list_of_litters[rm.randint(0,len(list_of_litters)-1)]
    print(display_litter)
    print(' ')
    traning_print_value = input(str('Введите символ: '))
   
    if traning_print_value == display_litter:
        a+=1
       
    else:
        mistake += 1
        list_of_mist.append(display_litter)
        a+=1 
    print(' ')
    
else:
    endtime=time.time()
    time_of_exirsize = endtime-starttime
    unic_list = list(set(list_of_mist))
    print(list_of_mist)
    print(f"Ваше время - {time_of_exirsize}")
    print(f'Кол-во символов - {count}')
    print(f'Кол-во ошибок - {mistake} ({(mistake/count)*100}%)')
    print('Ошибки в следующих символах:')
    for i in unic_list:
        if list_of_mist.count(i) == 1:
            print(f"{i} - {list_of_mist.count(i)} раз")
        else:
            print(f"{i} - {list_of_mist.count(i)} раза")
