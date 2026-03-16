import os

print('Input Ip Address and Port')
device = input('Example: 192.168.1.2:64893 \n')
#print('192.168.1.' + device)
os.system(f'adb connect {device}')
os.system(f'scrcpy --video-bit-rate=1M --max-size=1080')
os.system(f'adb kill-server')