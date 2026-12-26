import math


class Robot:
    def __init__(self, x, y, a, c) -> None:
        self.x = x
        self.y = y
        self.a = a
        self.c = c

def move(r:Robot, v: int):
    r = math.radians(r.a)
    r.x += v * math.cos(r)
    r.y += v * math.sin(r)
    print(f'POS {r.x:.2f},{r.y:.2f}')

def turn(r:Robot, a: int):
    r.a += a
    print(f'ANGLE {r.a}')

def set(r:Robot, c: str):
    r.c = c
    print(f'STATE {r.c}')

def start(r:Robot):
    print(f'START WITH {r.c}')

def stop(r:Robot):
    print('STOP')


if __name__ == '__main__':
    r = Robot(0, 0, 0, 'water')
    while True:
        try:
            s = input().split()
        except EOFError:
            break
        if not s:
            continue
        if s[0] == 'move':
            move(r, int(s[1]))
        elif s[0] == 'turn':
            turn(r, int(s[1]))
        elif s[0] == 'set':
            set(r, s[1])
        elif s[0] == 'start':
            start(r)
        elif s[0] == 'stop':
            stop(r)
