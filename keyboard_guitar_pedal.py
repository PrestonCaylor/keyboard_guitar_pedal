import os
import time
import keyboard
import pyautogui as pag

def move_and_click(x, y):
    pag.moveTo(x, y)
    pag.leftClick()

def tone_manage():
    os.system("cls || clear")
    print("TONE MANAGER: Press (d) to change to 'distortion', (h) to change to 'clean', (k) to change to 'wah' and (z) to open tuner")
    print("Press (1) to go back to menu")
    def message():
        os.system("cls || clear")
        print("TONE MANAGER: Press (d) to change to 'distortion', (h) to change to 'clean', (k) to change to 'wah' and (z) to open tuner")
        print("Press (1) to go back to menu")
    while True:
        if keyboard.is_pressed("d"):
            move_and_click(300, 255)
            message()
            print("DISTORTION")
        elif keyboard.is_pressed("h"):
            move_and_click(300, 350)
            message()
            print("CLEAN")
        elif keyboard.is_pressed("k"):
            wahwah()
        elif keyboard.is_pressed("z"):
            move_and_click(425, 100) #tuner
            move_and_click(650, 100) #mute
            message()
            print("TUNING...\nPress (z) to exit tuner")
            keyboard.wait("z")
            move_and_click(425, 100) #turn off tuner
            move_and_click(650, 100) #unmute
            message()
        elif keyboard.is_pressed("1"):
            print("Returning...")
            time.sleep(0.2)
            menu()


def wahwah():
    #wah initializer
    os.system("cls || clear")
    move_and_click(460, 260) #turns on wah
    pag.moveTo(500, 500)
    time.sleep(0.2)
    pag.mouseDown() #mouse is locked

    print("WAHWAH: Press (l) to move pedal forward, release to return to original state.")
    print("NOTE: Left Mouse Button and Mouse are locked, click to release LMB and L to return")
    print("Press (k) to close")
    while True:
        while keyboard.is_pressed("l"):
            pag.moveTo(500, 250)
        
        pag.moveTo(500, 500)

        if keyboard.is_pressed("k"):
            print("Closing Program...")
            pag.mouseUp()
            time.sleep(0.01)
            move_and_click(460, 260)
            tone_manage()

def how_it_works():
    os.system("cls || clear")
    print("Hello! My name is Preston Caylor and I am the creator of Keyboard Guitar Pedal V0.1!")
    print("The way this works is by using the \"Fender Tone LT Desktop\" app for the Tone Manager and Cakewalk Sonar's \"TH3\" guitar plugin for the Wah Pedal")
    print("Since this is only V0.1, there may be a lot of bugs, it does not have a lot of user customization in the program and must be changed in the 'keyboard_guitar_pedal.py' script itself.")
    print("\nIn Cakewalk's TH3 plugin, drag in the \"cry baby\" wah pedal to utilize the WAHWAH pedal")
    print("In the Fender Tone LT app, find your clean and distorted tones (you can add more as you wish), and find the Mouse Cooridinates and change the tone_manage() function as you please")
    print("\nThis program was made on a 1440p monitor so it is not accurate on any other monitor")
    print("\nSounds like a lot (and it is), and I hope to add more user experience and user customization soon, but as of right now, I believe I am the only one who is using this app anyway :)")
    print("Thank you!!!")
    print("-Preston Caylor\n")
    
    print("Press (h) to return to menu...")
    keyboard.wait("h")
    time.sleep(0.2)
    menu()

def menu():
    os.system("cls || clear")
    print("KEYBOARD GUITAR PEDAL V0.2 - By: Preston Caylor")
    print("Press (t) for tone manager\nPress (h) for how it works\nPress (q) to quit\nPress (u) for update log)")
    while True:
        if keyboard.is_pressed("t"):
            tone_manage()
        elif keyboard.is_pressed("h"):
            how_it_works()
        elif keyboard.is_pressed("u"):
            update_log()
        elif keyboard.is_pressed("q"):
            print("THANK YOU FOR TRYING MY PROGRAM!!!")
            print("Closing Program...")
            exit()

def update_log():
    os.system("cls || clear")
    print("UPDATE LOG:\nV0.1: Initial Release" \
    "\nV0.2: Added some extra features like a menu and an update log so you guys can see what I have been working on. Also fixed some bugs in the WAHWAH pedal such as being able to turn it on and off and adding a tuner!")
    print("\nPress (h) to return to menu...")
    keyboard.wait("h")
    time.sleep(0.2)
    menu()


def main():
    menu()
main()