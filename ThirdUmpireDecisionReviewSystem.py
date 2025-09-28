import tkinter
import cv2
import PIL.Image, PIL.ImageTk
from functools import partial
import threading
import time
import imutils

stream = cv2.VideoCapture("WhatsApp Video 2020-11-04 at 18.06.03.mp4")
flag = True
def play(speed):
    global flag
    print(f"You clicked on play. Speed is {speed}")

    frame1 = stream.get(cv2.CAP_PROP_POS_FRAMES)
    stream.set(cv2.CAP_PROP_POS_FRAMES,frame1 + speed)

    grabbed,frame = stream.read()
    if not grabbed:
        exit()
    frame = imutils.resize(frame,width=SET_WIDTH,height=SET_HEIGHT)
    frame = PIL.ImageTk.PhotoImage(image=PIL.Image.fromarray(frame))
    canvas.image = frame
    canvas.create_image(0,0,image=frame,anchor=tkinter.NW)
    if flag:
        canvas.create_text(120,25,fill="red",font="Times 20 italic bold",text="Decision Pending")
    flag = not flag

def pending(decision):

    frame = cv2.cvtColor(cv2.imread("Untitled5.png"),cv2.COLOR_BGR2RGB)
    frame = imutils.resize(frame,width=SET_WIDTH,height=SET_HEIGHT)
    frame = PIL.ImageTk.PhotoImage(image=PIL.Image.fromarray(frame))
    canvas.image = frame
    canvas.create_image(0,0,image=frame,anchor=tkinter.NW)

    time.sleep(1)

    frame = cv2.cvtColor(cv2.imread("Untitled4.png"),cv2.COLOR_BGR2RGB)
    frame = imutils.resize(frame,width=SET_WIDTH,height=SET_HEIGHT)
    frame = PIL.ImageTk.PhotoImage(image=PIL.Image.fromarray(frame))
    canvas.image = frame
    canvas.create_image(0,0,image=frame,anchor=tkinter.NW)

    time.sleep(1.5)
    if decision == 'out':
        Untitled5Img = "Untitled1.png"
    else:
        Untitled5Img = "Untitled2.png"
    frame = cv2.cvtColor(cv2.imread(Untitled5Img),cv2.COLOR_BGR2RGB)
    frame = imutils.resize(frame,width=SET_WIDTH,height=SET_HEIGHT)
    frame = PIL.ImageTk.PhotoImage(image=PIL.Image.fromarray(frame))
    canvas.image = frame
    canvas.create_image(0,0,image=frame,anchor=tkinter.NW)



def out():
    thread = threading.Thread(target=pending,args=("out",))
    thread.daemon = 1
    thread.start()
    print("Player is out")

def not_out():
    print("Player is not out")
    thread = threading.Thread(target=pending,args=("not out",))
    thread.daemon = 1
    thread.start()
    print("Player is not out")


SET_WIDTH = 720
SET_HEIGHT = 418

window = tkinter.Tk()
window.title("Vaidik Third Umpire Decision Review Kit")
cv_img = cv2.cvtColor(cv2.imread("Untitled3.png"),cv2.COLOR_BGR2RGB)
canvas = tkinter.Canvas(window,width=SET_WIDTH,height=SET_HEIGHT)
photo = PIL.ImageTk.PhotoImage(image=PIL.Image.fromarray(cv_img))
image_on_canvas = canvas.create_image(0,0,ancho=tkinter.NW,image=photo)
canvas.pack()


btn = tkinter.Button(window,text="<< Previous (fast)",width=50,command=partial
(play,-25))
btn.pack()

btn = tkinter.Button(window,text="<< Previous (slow)",width=50,command=partial
(play,-2))
btn.pack()

btn = tkinter.Button(window,text="Next (fast)>>",width=50,command=partial
(play,7))
btn.pack()

btn = tkinter.Button(window,text="Next (slow)>>",width=50,command=partial
(play,2))
btn.pack()

btn = tkinter.Button(window,text="<< Give Out",width=50,command=out)
btn.pack()

btn = tkinter.Button(window,text="<< Give Not Out",width=50,command=not_out)
btn.pack()
window.mainloop()