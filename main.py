import sys

enemy = 'gf'
print('left')
print('down')
print('right')
print('your note:  ', 'left')
you = input('key:  ')
if you == 'left':
    print('left')
else:
    print('game over')
    sys.exit()
print('your note', 'down')
you = input('key:  ')
if you == 'down':
    print('down')
else:
    print('game over')
    sys.exit()
print('your note', 'right')
you = input('key:  ')
if you == 'right':
    print('right')
else:
    print('game over')
    sys.exit()
print('you beat', enemy)