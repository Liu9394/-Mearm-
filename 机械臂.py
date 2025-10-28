from machine import Pin, PWM
from time import sleep

class Arm:
    
    def __init__(self, Larm, Rarm, Marm, Carm, speed = 0.03):        
        self.L = PWM(Pin(Larm), freq = 50)
        self.R = PWM(Pin(Rarm), freq = 50)
        self.M = PWM(Pin(Marm), freq = 50)
        self.C = PWM(Pin(Carm), freq = 50)
        self.speed = speed
        self.L_current = 180   # 小臂(180~100)
        self.R_current = 0     # 大臂(0~80)
        self.M_current = 90    # 底座(0~180)
        self.C_current = 90    # 夹爪(80~120)
        
    def beautify(func):
        def inner(*args, **kwargs):
            print('*******************************')
            result = func(*args, **kwargs)
            print('*******************************')
            return result
        return inner
    
    @staticmethod    
    def angle(direction):        
        duty = int(1023 * ((direction / 180) * 2 + 0.5) / 20)
        return duty
    
    def move(self, arm, tar):
        if tar > 180 or tar < 0 :
            print('无效角度')
            return
        
        arm_name = {self.R: 'R', self.L: 'L', self.M: 'M', self.C: 'C'}.get(arm)
        current = getattr(self, f'{arm_name}_current')
        step = 1 if current < tar else -1
        for i in range(current, tar, step):
            arm.duty(self.angle(i))
            sleep(self.speed)
        arm.duty(self.angle(tar))
        setattr(self, f'{arm_name}_current',tar)
        sleep(0.2)
        
    def homing(self):
        self.move(self.L, 180)
        sleep(0.3)
        self.move(self.R, 0)
        sleep(0.3)
        self.move(self.M, 90)
        sleep(0.3)
        self.move(self.C, 90)
        sleep(0.3)
        
    @beautify
    def display_position(self):
        print(f'小臂角度:{self.L_current}')
        print(f'大臂角度:{self.R_current}')
        print(f'底座角度:{self.M_current}')
        print(f'夹爪角度:{self.C_current}')

    
    @beautify
    def angle_control(self):
        self.homing()
        print('---欢迎来到Liu arm机械臂控制程序---\n')
        while True:
            cmd = input(f'请输入指令：')
            if cmd == 'pos':
                self.display_position()

            elif cmd == 'quit':
                print('机械臂退出')
                self.homing()
                break
            else :
                try:
                    angle = int(cmd[1: ])
                    servo = cmd[0]
                    if servo == 'm':
                        self.move(self.M, angle)
                    elif servo == 'r':
                        self.move(self.R, angle)
                    elif servo == 'l':
                        self.move(self.L, angle)
                    elif servo == 'c':
                        self.move(self.C, angle)
                    else:
                        print('无效舵机')
                except ValueError:
                    print('错误输入')
            
            

if __name__ == '__main__':
    arm = Arm(0, 4, 5, 14)
    arm.angle_control()                      
#     arm.move(arm.M, 180)
#     arm.display_position()
#     arm.move(arm.M, 90)
#     arm.move(arm.M, 0)
#     arm.move(arm.M, 150)
#     arm.move(arm.M, 30)
#     arm.move(arm.M, 120)
#     arm.move(arm.M, 60)
#     arm.move(arm.M, 90)
#     arm.display_position()
    
    
    
        
        
