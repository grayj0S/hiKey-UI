"""
IMD3006A Group Project: UI Implementation
Group 2
Gray Joslin, Ariane Norminton, Ojas Mehta
Due December 1 2025
"""
import tkinter as tk
import tkinter.font as tkfont
from pathlib import Path

root = tk.Tk()
root.title = ("hiKey")

#path to asset files
ASSETS_PATH = Path(__file__).resolve().parent / "assets"

"""
fonts, window, and style config
"""
root.geometry("393x852")
root.resizable(False, False)
root.configure(bg="#141020")
canvas = tk.Canvas(
   root, bg="#141020", width=393, height= 852,
   bd=0, highlightthickness=0, relief="ridge")
canvas.place(x=0, y=0)

label = tkfont.Font(family= "Kodchasan-Light", size=24)
profile = tkfont.Font(family= "Kodchasan-Light", size=20)

available_fonts = list(tkfont.families()) #check font availability
if "Kodchasan" in available_fonts:
    print("Kodchasan font is installed and available.")
else:
    print("Kodchasan font not found. Using default font.")

"""
function definitions
"""
isScanSuccess = False #determines which UI sequence is shown when unlock button is pressed

def timer(): #sets timer dependent on isScanSuccess state
    if isScanSuccess:
        root.after(3500, unlockSuccess)
    else:
        root.after(15000, timeout) #scan state times out after 15 seconds

def unlockSuccess(): #shows unlock screen
    hideScan() #hide scan screen
   
    canvas.itemconfigure(unlocked_txt, state=tk.NORMAL) #show "welcome" text
    canvas.itemconfigure(signal_green_img, state=tk.NORMAL) #show success "signal" icon appearance
    canvas.itemconfigure(unlocked_icon_img, state=tk.NORMAL) #show unlocked icon

    root.after(5000, restore) #restore to defaults

def hideScan(): #hide scan screen elements
    canvas.itemconfigure(scan_device_txt, state=tk.HIDDEN) #hides instruction text
    canvas.itemconfigure(signal_multi_img, state=tk.HIDDEN) #hide "signal" ring
    canvas.itemconfigure(reader_icon_img, state=tk.HIDDEN) #hide NFC reader icon
    canvas.itemconfigure(phone_icon_img, state=tk.HIDDEN) #hides smartphone icon

def unlock_clicked(): #hides home screen elements and initiates scan
    hideHome() #hide home screen elements
    back_button.place_forget() #hide back button

    canvas.itemconfigure(scan_device_txt, state=tk.NORMAL) #shows scan instruction text
    canvas.itemconfigure(signal_multi_img, state=tk.NORMAL) #show multicolor "signal" rings
    canvas.itemconfigure(reader_icon_img, state=tk.NORMAL) #shows NFC icon
    canvas.itemconfigure(phone_icon_img, state=tk.NORMAL) #shows smartphone icon

    timer()

def hideError(): #hide all error screen elemen
    canvas.itemconfigure(error_txt, state=tk.HIDDEN) #hide error text
    canvas.itemconfigure(error_icon_img, state=tk.HIDDEN) #hide error icon
    canvas.itemconfigure(signal_red_img, state=tk.HIDDEN) #hide error "signal" icon appearance

def hideHome(): #hide all home screen elements
    profile_icon_button.place_forget() #hides navigation buttons while active to prevent unpredictable UI behaviour
    lock_button.place_forget() #hides lock button

    canvas.itemconfigure(tap_to_unlock_txt, state=tk.HIDDEN) #hides startup text
    canvas.itemconfigure(signal_blue_img, state=tk.HIDDEN) #hides default "signal" icon appearance

def hideProfile(): #hide all profile elements
    canvas.itemconfigure(profile_bg_img, state=tk.HIDDEN) #hide profile background
    canvas.itemconfigure(profile_area_img, state=tk.HIDDEN) #hide profile info
    canvas.itemconfigure(profile_sample_txt1, state=tk.HIDDEN) #hide profile sample text
    canvas.itemconfigure(profile_sample_txt2, state=tk.HIDDEN) #hide profile sample text 2
    canvas.itemconfigure(profile_sample_txt3, state=tk.HIDDEN) #hide profile sample text 3
    canvas.itemconfigure(profile_sample_txt4, state=tk.HIDDEN) #hide profile sample text 4
    
def hideUnlocked(): #hide unlocked (success) screen elements
    canvas.itemconfigure(signal_green_img, state=tk.HIDDEN) #hide success "signal" icon appearance
    canvas.itemconfigure(unlocked_txt, state=tk.HIDDEN) #hide unlocked text
    canvas.itemconfigure(unlocked_icon_img, state=tk.HIDDEN) #hide unlocked icon

def timeout(): #shows error: failed to unlock screen
    hideScan() #hides scan screen elements

    canvas.itemconfigure(error_txt, state=tk.NORMAL) #shows error text
    canvas.itemconfigure(signal_red_img, state=tk.NORMAL) #shows error "signal" icon appearance
    canvas.itemconfigure(error_icon_img, state=tk.NORMAL) #shows error icon

    root.after(5000, restore) #restore to defaults

def restore(): #sets everything back to default idle screen (home)
    back_button.place(x=330, y=20, width=42, height=42) #enables back button
    profile_icon_button.place(x=330, y=20, width=42, height=42) #enables profile button
    lock_button.place(x=132, y=356, width = 130, height= 130) #enables lock button

    hideUnlocked() #hide unlocked screen elements
    hideError() #hide error screen elements
    hideProfile() #hide profile screen elements

    canvas.itemconfigure(tap_to_unlock_txt, state=tk.NORMAL) #show default text
    
    canvas.itemconfigure(signal_blue_img, state=tk.NORMAL) #show default "signal" icon appearance

def profile_clicked(): #shows profile content, hides everything else
    lock_button.place_forget() #hide unlock button
    profile_icon_button.place_forget() #hide profile button

    hideHome() #hide home screen elements

    canvas.itemconfigure(profile_bg_img, state=tk.NORMAL) #show profile background

    canvas.itemconfigure(profile_area_img, state=tk.NORMAL) #show profile box

    canvas.itemconfigure(profile_sample_txt1, state=tk.NORMAL) #show profile sample text

    canvas.itemconfigure(profile_sample_txt2, state=tk.NORMAL) #show profile sample text 2

    canvas.itemconfigure(profile_sample_txt3, state=tk.NORMAL) #show profile sample text 3

    canvas.itemconfigure(profile_sample_txt4, state=tk.NORMAL) #show profile sample text 4
   
"""
GUI content
"""
profile_inactive = tk.PhotoImage(file=ASSETS_PATH / "profile_icon_inactive.png")
profile_inactive_img = canvas.create_image(350, 40, image=profile_inactive) 

back_img = tk.PhotoImage(file=ASSETS_PATH / "back_button.png", width=44, height=44)
back_button = tk.Button(
    image = back_img,
    text = '',
    compound = 'center',
    fg = 'white',
    borderwidth = 0,
    highlightthickness=0,
    relief='flat',
    command=restore)
back_button.place(
    x=330, y=20,
    width = 42, height=42)

profile_icon_img = tk.PhotoImage(file=ASSETS_PATH / "profile_button_B.png", width=44, height=44)
profile_icon_button = tk.Button(
    image = profile_icon_img,
    text = '',
    compound = 'center',
    fg = 'white',
    borderwidth = 0,
    highlightthickness=0,
    relief='flat',
    command=profile_clicked)
profile_icon_button.place(
    x=330, y=20,
    width = 42, height=42)

lock_img = tk.PhotoImage(file=ASSETS_PATH / "lock_icon_B.png", width=138, height=138)
lock_button = tk.Button(
    image=lock_img,
    text = '',
    compound = 'center',
    borderwidth = 0,
    highlightthickness=0,
    activebackground="#141020",
    relief='flat',
    command=unlock_clicked)
lock_button.place(
    x=132, y=356,
    width = 130, height= 130)
lock_button.config(state=tk.ACTIVE)

tap_to_unlock_txt = canvas.create_text(
   86, 648, text="tap icon to unlock.",
   fill="#F2F2F2",
   font=label,
   anchor="w")
canvas.itemconfigure(tap_to_unlock_txt, state=tk.NORMAL)

scan_device_txt = canvas.create_text(
    54, 648, text="scanning...\nhold phone near reader.",
    fill="#F2F2F2",
    font=label,
    anchor="w",
    justify="center")
canvas.itemconfigure(scan_device_txt, state=tk.HIDDEN)

unlocked_txt = canvas.create_text(
    98, 648, text="welcome home.",
    fill="#F2F2F2",
    font=label,
    anchor="w",)
canvas.itemconfigure(unlocked_txt, state=tk.HIDDEN)

error_txt = canvas.create_text(
    70, 648, text="error: failed to unlock.",
    fill="#F2F2F2",
    font=label,
    anchor="w",)
canvas.itemconfigure(error_txt, state=tk.HIDDEN)

logo = tk.PhotoImage(file=ASSETS_PATH / "hiKey_logo.png")
logo_img = canvas.create_image(196.5, 124, image=logo)

reader_icon = tk.PhotoImage(file= ASSETS_PATH / "NFC_icon_W.png")
reader_icon_img = canvas.create_image(196.5, 357, image=reader_icon)
canvas.itemconfigure(reader_icon_img, state=tk.HIDDEN)

signal_blue = tk.PhotoImage(file=ASSETS_PATH / "signal_rings_B.png")
signal_blue_img = canvas.create_image(196.5, 426, image=signal_blue)
canvas.itemconfigure(signal_blue_img, state=tk.NORMAL)

signal_multi = tk.PhotoImage(file=ASSETS_PATH / "signal_rings_M.png")
signal_multi_img = canvas.create_image(196.5, 426, image=signal_multi)
canvas.itemconfigure(signal_multi_img, state=tk.HIDDEN)

signal_green = tk.PhotoImage(file=ASSETS_PATH / "signal_rings_G.png")
signal_green_img = canvas.create_image(196.5, 426, image=signal_green)
canvas.itemconfigure(signal_green_img, state=tk.HIDDEN)

signal_red = tk.PhotoImage(file=ASSETS_PATH / "signal_rings_R.png")
signal_red_img = canvas.create_image(196.5, 426, image=signal_red)
canvas.itemconfigure(signal_red_img, state=tk.HIDDEN)

unlocked_icon = tk.PhotoImage(file=ASSETS_PATH / "unlock_icon.png")
unlocked_icon_img = canvas.create_image(196.5, 426, image=unlocked_icon)
canvas.itemconfigure(unlocked_icon_img, state=tk.HIDDEN)

error_icon = tk.PhotoImage(file=ASSETS_PATH / "error_icon.png")
error_icon_img = canvas.create_image(196.5, 416, image = error_icon)
canvas.itemconfigure(error_icon_img, state=tk.HIDDEN)

phone_icon = tk.PhotoImage(file=ASSETS_PATH / "phone_icon.png")
phone_icon_img = canvas.create_image(196.5, 460, image=phone_icon)
canvas.itemconfigure(phone_icon_img, state=tk.HIDDEN)

profile_bg = tk.PhotoImage(file=ASSETS_PATH / "profile_window_bg.png")
profile_bg_img = canvas.create_image(196.5, 500, image=profile_bg)
canvas.itemconfigure(profile_bg_img, state=tk.HIDDEN)

profile_area = tk.PhotoImage(file=ASSETS_PATH / "profile_info_area.png")
profile_area_img = canvas.create_image(196.5, 420, image=profile_area)
canvas.itemconfigure(profile_area_img, state=tk.HIDDEN)

profile_sample_txt1 = canvas.create_text(
    123, 326, text="Tom Anderson",
    fill="#F2F2F2",
    font=profile,
    anchor="w",)
canvas.itemconfigure(profile_sample_txt1, state=tk.HIDDEN)

profile_sample_txt2 = canvas.create_text(
    123, 396, text="Neo Towers",
    fill="#F2F2F2",
    font=profile,
    anchor="w",)
canvas.itemconfigure(profile_sample_txt2, state=tk.HIDDEN)

profile_sample_txt3 = canvas.create_text(
    123, 466, text="2101",
    fill="#F2F2F2",
    font=profile,
    anchor="w",)
canvas.itemconfigure(profile_sample_txt3, state=tk.HIDDEN)

profile_sample_txt4 = canvas.create_text(
    123, 536, text="80821014167",
    fill="#F2F2F2",
    font=profile,
    anchor="w",)
canvas.itemconfigure(profile_sample_txt4, state=tk.HIDDEN)

# run the application
root.mainloop()