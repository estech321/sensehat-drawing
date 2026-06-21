# written by Eric Smith on 2026-06-20
# NO AI WAS USED
from time import sleep
from sense_hat import SenseHat
s = SenseHat()

# COLORS
r = (255, 0, 0)
g  = (0, 255, 0)
b = (0, 0, 255)
w = (255, 255, 255)
k = (0, 0, 0)

colors_list = [r, g, b, w, k]

# POSITION HOLDERS
x = 4
y = 4

# COLOR HOLDER
cc = r
cc_index = 1

# SETUP
s.clear(k)

while True:
    for event in s.stick.get_events():
        if event.action == 'pressed':
            print('PRESSED')
            if event.direction == 'up':
                print("up")
                y -= 1
            elif event.direction == 'down':
                print('down')
                y += 1
            elif event.direction == 'left':
                print('left')
                x -= 1
            elif event.direction == 'right':
                print('right')
                x += 1
            elif event.direction == 'middle':
                print('middle')
                if cc_index+1 < len(colors_list):
                    cc_index += 1
                else:
                    cc_index = 0
                cc = colors_list[cc_index]
        elif event.action == 'held':
            if event.direction == 'middle':
                s.clear(k)

    s.set_pixel(x, y, cc)
