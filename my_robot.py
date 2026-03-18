from gpiozero import Servo
import RPi.GPIO as GPIO
from time import sleep
import time
GPIO.setmode(GPIO.BCM)
GPIO.setwarnings(False)

class Robot():
    def __init__(self,EnaA,In1A,In2A,In1B,In2B):
        self.EnaA = EnaA
        self.In1A = In1A
        self.In2A = In2A
        self.In1B = In1B
        self.In2B = In2B
        GPIO.setup(self.EnaA,GPIO.OUT)
        GPIO.setup(self.In1A,GPIO.OUT)
        GPIO.setup(self.In2A,GPIO.OUT)
        GPIO.setup(self.In1B,GPIO.OUT)
        GPIO.setup(self.In2B,GPIO.OUT)
        self.pwmA = GPIO.PWM(self.EnaA, 100)
        self.pwmA.start(0)
    def forword(self,t=0):
        GPIO.output(self.In1A,GPIO.HIGH)
        GPIO.output(self.In2A,GPIO.LOW)
        GPIO.output(self.In1B,GPIO.HIGH)
        GPIO.output(self.In2B,GPIO.LOW)
        self.pwmA.ChangeDutyCycle(50)
        sleep(t)
    def backward(self,t=0):
        GPIO.output(self.In1A,GPIO.LOW)
        GPIO.output(self.In2A,GPIO.HIGH)
        GPIO.output(self.In1B,GPIO.LOW)
        GPIO.output(self.In2B,GPIO.HIGH)
        self.pwmA.ChangeDutyCycle(100)
        sleep(t)
    def turn_left(self,t=0):
        GPIO.output(self.In1A,GPIO.HIGH)
        GPIO.output(self.In2A,GPIO.LOW)
        GPIO.output(self.In1B,GPIO.LOW)
        GPIO.output(self.In2B,GPIO.HIGH)
        self.pwmA.ChangeDutyCycle(60)
        sleep(t)
    def turn_right(self,t=0):
        GPIO.output(self.In1A,GPIO.LOW)
        GPIO.output(self.In2A,GPIO.HIGH)
        GPIO.output(self.In1B,GPIO.HIGH)
        GPIO.output(self.In2B,GPIO.LOW)
        self.pwmA.ChangeDutyCycle(60)
        sleep(t)
    def stop(self,t=0):
        self.pwmA.ChangeDutyCycle(0)
        GPIO.output(self.In1A,GPIO.LOW)
        GPIO.output(self.In2A,GPIO.LOW)
        GPIO.output(self.In1B,GPIO.LOW)
        GPIO.output(self.In2B,GPIO.LOW)
        sleep(t)


#//////////////////////////////////////////////////////////////////////////////////////////
class distance:
    def __init__(self,trigger_pin,echo_pin):
        self.trigger_pin =trigger_pin
        self.echo_pin = echo_pin
        GPIO.setup(self.trigger_pin, GPIO.OUT)
        GPIO.setup(self.echo_pin, GPIO.IN)
    def send_trigger_pulse(self):
        GPIO.output(self.trigger_pin, True)
        time.sleep(0.0001)
        GPIO.output(self.trigger_pin, False)
    def wait_for_echo(self,value, timeout):
        count = timeout
        while GPIO.input(self.echo_pin) != value and count > 0:
            count = count - 1
    def get_distance(self):
        send_trigger_pulse()
        wait_for_echo(True, 10000)
        start = time.time()
        wait_for_echo(False, 10000)
        finish = time.time()
        pulse_len = finish - start
        distance_cm = pulse_len / 0.000058
        return distance_cm
    #while True:
        #print("cm=%f" % get_distance())
        #time.sleep(1)

class servo_robot():
    def __init__(self,bitpwm):
        self.bitpwm=bitpwm
        self.servo = Servo(bitpwm)
    def scan(self):
        servo.min()
        sleep(0.5)
        servo.mid()
        sleep(0.5)
        servo.max()
        sleep(0.5)
        servo.mid()

#initialisation de programme

Robot=robot(18,2,3,17,27)
d=distance(23,24)#23triger/24echo
scaner=servo_robot(12)



#programe au cours d execution

while True:
    Robot.forward(1)
    sleep(0.5)
    if (d.get_distance()<2):
        Robot.stop(0.5)
        scaner.scan()
        sleep(0.3)
        backward(1)
        Robot.turn_left(2)
        Robot.turn_right(1)








