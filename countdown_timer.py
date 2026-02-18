
import os
from colorama import Fore, Style, init
import platform 
import threading
import  keyboard 
import time

paused = False
# beep function
def beep():
    system = platform.system()
    if system == 'Windows':
        import winsound
        winsound.Beep(1000, 500)
    elif system == 'Darwin':
        os.system('say "Time is up"')
        os.system('afplay /System/Library/Sounds/Glass.aiff')
    else:
        print("\a")

print("==" * 20)
print(Fore.BLUE + "Welcome to the Countdown Timer" + Style.RESET_ALL)
print("==" * 20)
print(Fore.BLUE + "Press 'p' to pause, 'r' to resume " + Style.RESET_ALL)

# countdown fuction
def countdown(minutes):
    
    global paused
    total = int(minutes * 60)
    end = time.monotonic() + total
    paused_duration = 0.0  
    pause_start = None

    while True:
        if paused:
            if pause_start is None:
                pause_start = time.monotonic()
            print(f"\r⏸️ PAUSED - Press 'r' to resume", end="")
            time.sleep(0.1)
            continue
        else:
            if pause_start is not None:
                paused_duration += time.monotonic() - pause_start
                pause_start = None
        remaining = int(end - time.monotonic() - paused_duration)
        if remaining <= 0:
            break
        mins, secs = divmod(remaining, 60)
        print(f"\r Time remaining: {mins:02d}:{secs:02d} | Press 'p' to pause", end="")
        time.sleep(0.2)
    
    print(Fore.GREEN + "\n⏰ Time's up!" + Style.RESET_ALL)
    for _ in range (3):
        beep()
        time.sleep(0.5)

# check what key is pressed functiion 
def check_key_press():
    
    global paused
    while True:
        if keyboard.is_pressed('p'):
            paused = True
            time.sleep(0.5) 
        elif keyboard.is_pressed('r'):
            paused = False
            time.sleep(0.2)  
        time.sleep(0.05)  

try:
    minutes = int(input("Enter minutes to count down: "))
    if minutes > 0:
        paused = False
        
        key_thread = threading.Thread(target=check_key_press, daemon=True)
        key_thread.start()
        
        countdown(minutes)
    else:
        print(Fore.RED + "Please enter a positive number." + Style.RESET_ALL)
except ValueError:
    print(Fore.RED + "Invalid input. Please enter a number." + Style.RESET_ALL)