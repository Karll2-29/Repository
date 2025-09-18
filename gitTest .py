from gpizero import CPUTemperature
import time

print('Programmende mit Ctrl+C')

try:
    while True:
        cpu=CPUTemperature()
        temp=cpu.temperature
        print(temp)
        time.(5)
sleep
except KeyboardInterrupt:
    print('Ende')
