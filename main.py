from tkinter import * # type: ignore
from gtts import gTTS # type: ignore
import tempfile
import time
import threading
from pathlib import Path
import pygame

# Create window
root = Tk()
root.geometry("350x350")
root.configure(bg='black')
root.title("DataFlair - TEXT TO SPEECH")

# Title and footer
Label(root, text="TEXT_TO_SPEECH", font="arial 20 bold", bg='white').pack()
Label(text="DataFlair", font='arial 15 bold', bg='white', width='20').pack(side='bottom')

# Input field
Msg = StringVar()
Label(root, text="Enter Text", font='arial 15 bold', bg='white').place(x=20, y=60)
entry_field = Entry(root, textvariable=Msg, width='50') # type: ignore
entry_field.place(x=30, y=100)

# Text-to-speech function (runs in background thread)
def Text_to_speech():
    Message = entry_field.get()
    if Message.strip() != "":
        def run_tts():
            try:
                # Create temporary mp3 file
                temp_path = Path(tempfile.gettempdir()) / f"temp_tts_{int(time.time())}.mp3"
                tts = gTTS(text=Message)
                tts.save(temp_path) # type: ignore

                # Initialize pygame mixer
                pygame.mixer.init()
                pygame.mixer.music.load(str(temp_path))
                pygame.mixer.music.play()

                # Wait until playback finishes
                while pygame.mixer.music.get_busy():
                    time.sleep(0.1)

                # Stop mixer and close the file (release lock)
                pygame.mixer.music.stop()
                pygame.mixer.quit()

                # Now safely delete file
                temp_path.unlink(missing_ok=True)

            except Exception as e:
                print("Error:", e)

        threading.Thread(target=run_tts, daemon=True).start()

# Exit app
def Exit():
    root.destroy()

# Clear input
def Reset():
    Msg.set("")

# Buttons
Button(root, text="PLAY", font='arial 15 bold', command=Text_to_speech, width='4').place(x=25, y=140)
Button(root, font='arial 15 bold', text='EXIT', width='4', command=Exit, bg='OrangeRed1').place(x=100, y=140)
Button(root, font='arial 15 bold', text='RESET', width='6', command=Reset).place(x=175, y=140)

# Run GUI
root.mainloop()
