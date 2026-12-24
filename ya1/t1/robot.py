import math


class Robot:
    def __init__(self) -> None:
        self.x = 0
        self.y = 0
        self.a = 0
        self.c = 'water'

    def move(self, v: int):
        r = math.radians(self.a)
        self.x += v * math.cos(r)
        self.y += v * math.sin(r)
        print(f'POS {self.x:.2f},{self.y:.2f}')

    def turn(self, a: int):
        self.a += a
        print(f'ANGLE {self.a}')

    def set(self, c: str):
        self.c = c
        print(f'STATE {self.c}')

    def start(self):
        print(f'START WITH {self.c}')

    def stop(self):
        print('STOP')


if __name__ == '__main__':
    r = Robot()
    while True:
        try:
            s = input().split()
        except EOFError:
            break
        if not s:
            continue
        if s[0] == 'move':
            r.move(int(s[1]))
        elif s[0] == 'turn':
            r.turn(int(s[1]))
        elif s[0] == 'set':
            r.set(s[1])
        elif s[0] == 'start':
            r.start()
        elif s[0] == 'stop':
            r.stop()
