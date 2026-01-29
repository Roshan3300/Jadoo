from tkinter import *
import PIL.Image, PIL.ImageTk
import winsound
import pygame
import time
import cv2
import threading

WIDTH = 720
HEIGHT = 480
global count, video_thread, playing_video, current_videos
count = 0
playing_video = False
video_thread = None
current_videos = {'receive': None, 'send': None, 'circle': None}
pygame.init()


def redraw_videos():
    if current_videos['receive']:
        canvas.create_image(70, 90, anchor=NW, image=current_videos['receive'], tags="video_receive")
    if current_videos['send']:
        canvas.create_image(270, 90, anchor=NW, image=current_videos['send'], tags="video_send")
    if current_videos['circle']:
        canvas.create_image(50, 250, anchor=NW, image=current_videos['circle'], tags="video_circle")

def play_video():
    global playing_video
    playing_video = True
    cap_receive = cv2.VideoCapture("recieve.mp4")
    cap_send = cv2.VideoCapture("recieve.mp4")
    cap_circle = cv2.VideoCapture("circles.mp4")
    
    while playing_video and cap_receive.isOpened() and cap_send.isOpened() and cap_circle.isOpened():
        ret_receive, frame_receive = cap_receive.read()
        ret_send, frame_send = cap_send.read()
        ret_circle, frame_circle = cap_circle.read()
        
        if not ret_receive:
            cap_receive.set(cv2.CAP_PROP_POS_FRAMES, 0)
            continue
        if not ret_send:
            cap_send.set(cv2.CAP_PROP_POS_FRAMES, 0)
            continue
        if not ret_circle:
            cap_circle.set(cv2.CAP_PROP_POS_FRAMES, 0)
            continue
            
        # Process receiving video
        frame_receive = cv2.resize(frame_receive, (150, 100))
        frame_receive = cv2.cvtColor(frame_receive, cv2.COLOR_BGR2RGB)
        pil_receive = PIL.Image.fromarray(frame_receive)
        photo_receive = PIL.ImageTk.PhotoImage(pil_receive)
        
        # Process sending video
        frame_send = cv2.flip(frame_send, 1)
        frame_send = cv2.resize(frame_send, (150, 100))
        frame_send = cv2.cvtColor(frame_send, cv2.COLOR_BGR2RGB)
        pil_send = PIL.Image.fromarray(frame_send)
        photo_send = PIL.ImageTk.PhotoImage(pil_send)
        
        # Process circle video (bottom-left box) - larger size
        frame_circle = cv2.resize(frame_circle, (180, 120))
        frame_circle = cv2.cvtColor(frame_circle, cv2.COLOR_BGR2RGB)
        pil_circle = PIL.Image.fromarray(frame_circle)
        photo_circle = PIL.ImageTk.PhotoImage(pil_circle)
        
        # Position videos in boxes
        canvas.create_image(70, 90, anchor=NW, image=photo_receive, tags="video_receive")
        canvas.create_image(270, 90, anchor=NW, image=photo_send, tags="video_send")
        canvas.create_image(50, 250, anchor=NW, image=photo_circle, tags="video_circle")
        
        # Store current video frames
        current_videos['receive'] = photo_receive
        current_videos['send'] = photo_send
        current_videos['circle'] = photo_circle
        
        canvas.image_receive = photo_receive
        canvas.image_send = photo_send
        canvas.image_circle = photo_circle
        canvas.update()
        
        time.sleep(0.03)
    
    cap_receive.release()
    cap_send.release()
    cap_circle.release()

def start(event):
    global video_thread
    winsound.Beep(4000, 50)
    updateImg()
    time.sleep(0.4)
    img = PIL.Image.open("img1.png")
    img = PIL.ImageTk.PhotoImage(img)
    canvas.image = img
    canvas.create_image(0, 0, anchor=NW, image=img)
    
    # Start video playback in separate thread
    if video_thread is None or not video_thread.is_alive():
        video_thread = threading.Thread(target=play_video, daemon=True)
        video_thread.start()
    
    root.bind('<Key>', press)

def press(event):
    global count
    kp = event.char
    print ("pressed", kp)


    if kp == 'b':
        print("b played")
        img = PIL.Image.open("img2.png")
        img = PIL.ImageTk.PhotoImage(img)
        canvas.image = img
        canvas.create_image(0, 0, anchor=NW, image=img)
        redraw_videos()
        pygame.mixer.music.load("b.mp3")
        pygame.mixer.music.play()
        count+=1


    if kp == 'c':
        print("c played")
        img = PIL.Image.open("img3.png")
        img = PIL.ImageTk.PhotoImage(img)
        canvas.image = img
        canvas.create_image(0, 0, anchor=NW, image=img)
        redraw_videos()
        pygame.mixer.music.load("c.mp3")
        pygame.mixer.music.play()
        count+=1

    if kp == 'f':
        print("f played")
        img = PIL.Image.open("img4.png")
        img = PIL.ImageTk.PhotoImage(img)
        canvas.image = img
        canvas.create_image(0, 0, anchor=NW, image=img)
        redraw_videos()
        pygame.mixer.music.load("f.mp3")
        pygame.mixer.music.play()
        count+=1

    if kp == 'e':
        img = PIL.Image.open("img1.png")
        img = PIL.ImageTk.PhotoImage(img)
        canvas.image = img
        canvas.create_image(0, 0, anchor=NW, image=img)
        redraw_videos()
        print("e played")
        pygame.mixer.music.load("e.mp3")
        pygame.mixer.music.play()
        count+=1

    if kp == 'h':
        pygame.mixer.music.load("bcef.mp3")
        pygame.mixer.music.play()
        count+=1

    if kp == 'd':
        pygame.mixer.music.load("d.mp3")
        pygame.mixer.music.play()
        count+=1

    print(count)
    if count>12:
        contactJadoo()



def contactJadoo():
    print("Contacting Jadoo...")
    return

def cleanup():
    global playing_video
    playing_video = False
    root.destroy()





def updateImg():
    print("Image Change")
    wImg = PIL.Image.open("jadoo.webp")
    welcomeImg = PIL.ImageTk.PhotoImage(wImg)
    canvas.image = welcomeImg
    canvas.create_image(0, 0, image=welcomeImg, anchor=NW)
    canvas.update()

    


root = Tk()
root.title("Jadoo machine")
root.geometry("720x480")
root.resizable(0, 0)
root.protocol("WM_DELETE_WINDOW", cleanup)

canvas = Canvas(root, width=WIDTH, height=HEIGHT)
canvas.pack()
wImg = PIL.Image.open("main_sc.png")
welcomeImg = PIL.ImageTk.PhotoImage(wImg)
canvas.image = welcomeImg
canvas.create_image(0, 0, image=welcomeImg, anchor=NW)


root.bind('<Return>', start)




root.mainloop()
