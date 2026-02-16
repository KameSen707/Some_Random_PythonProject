"""
Return Def Multiple Times And If Arg Didn't Happen It Returns Text "It Detects Fake Snakes 2 :D"
"""
count = 0
def Get_name():
    global count

    count += 1
    if count >= 5:
        print("BRO JUST ENTER UR NAME !")
    name = input('Enter ur name:')
    return name if name else Get_name() 

myname = Get_name()

if myname == ('Solid Snake'):
   while True:
    print("NO, THAT IS NOT SOLID SNAKE !")
else:
 print(f'Hello, {myname}!')
