import os
import time
import keyboard
import pyautogui as pag

def move_and_click(x, y):
    pag.moveTo(x, y)
    pag.leftClick()

def tone_manage():
    os.system("cls || clear")
    print("TONE MANAGER: Press (/) to change to 'distortion' or (0) to change to 'clean'")
    print("Press (l) to close")
    while True:
        if keyboard.is_pressed("/"):
            move_and_click(330, 375)
            print("DISTORTION\n")
        elif keyboard.is_pressed("0"):
            move_and_click(330, 1050)
            print("clean\n")
        elif keyboard.is_pressed("l"):
            print("Closing Program...")
            mainMenu()
def wahwah():
    #wah initializer
    os.system("cls || clear")
    pag.moveTo(500, 500)
    time.sleep(0.2)
    print("WAHWAH: Press (+) to move pedal forward, release to return to original state.")
    print("NOTE: Left Mouse Button and Mouse are locked, click to release LMB and L to return")
    print("Press (l) to close, may need to press multiple times")
    while True:
        while keyboard.is_pressed("+"):
            pag.mouseDown()
            time.sleep(0.01)
            pag.moveTo(500, 340)
        
        pag.moveTo(500, 500)
        pag.mouseUp()
        
        if keyboard.is_pressed("-"):
            move_and_click(450, 269)
        if keyboard.is_pressed("l"):
            print("Closing Program...")
            mainMenu()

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
    
    print("Press (q) to return to menu...")
    keyboard.wait("q")
    mainMenu()

def mainMenu():
    os.system("cls || clear")

    #Main Menu
    print("KEYBOARD GUITAR PEDAL")
    print("1: Tone Manager")
    print("2: WAHWAH")
    print("3: Exit Program")
    print("4: How this program works")
    print("\nIf this is your first time using this program, PLEASE PRESS 4!\n")
    try:
        option = int(input("Which part of pedal:"))

        #Tone manager
        if option == 1:
            tone_manage()
        
        #Wah pedal
        elif option == 2:
            wahwah()
        
        #exit
        elif option == 3:
            os.system("cls || clear")
            print("Thank you for trying Keyboard Guitar Pedal V0.1!")
            print("-Preston Caylor 2026")
            print("\nExiting in 5 seconds.....")
            time.sleep(5)
            os.system("cls || clear")
            return False
        
        elif option == 4:
            how_it_works()

    except:
        print("Invalid input, please try again!")
        time.sleep(3)
        mainMenu()

def main():
    mainMenu()

main()