"""
Return Def Multiple Times And If Arg Didn't Happen It Returns Text "it doesn't accept refusals"
"""
count = 0
def Get_name():
    global count

    count += 1
    if count >= 5:
        print("JUST ENTER YOUR NAME !")
    name = input('Enter your name:')
    return name if name else Get_name() 

myname = Get_name()

if myname == ('no'):
   while True:
    print("AAAAAAAAAAAAAAAAAAAAAAAAAAAAAA")
else:
 print(f'Hello, {myname}!')
