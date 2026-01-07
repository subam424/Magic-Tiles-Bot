import pyautogui as pg
import mss
import time
import os
from webbrowser import open_new_tab

# Edit these according to your device. Use coords.py
Y_COORD = 550
X_COORD = [390, 460, 540, 615]
END_CHECK_COORD = 610
PLAY_COORD = (507, 430)
START_COORD = (507, 400)

URL = "https://www.girlsgogames.com/game/magic-piano-tiles"
BLACK = 50
PLAY = "play.png"
START = "second_start.png"
pg.PAUSE = 0
pg.FAILSAFE = True
pg.MINIMUM_DURATION = 0 

def start_bot():
    open_new_tab(URL)
    while True:
        try:
            play = pg.locateOnScreen(PLAY, confidence=0.8)
            if play:
                print("First button found. Clicking...")
                pg.click(PLAY_COORD)
                time.sleep(0.5) 
                break 
        except pg.ImageNotFoundException:
            pass 
        time.sleep(0.5)

    while True:
        try:
            second_play = pg.locateOnScreen(START, confidence=0.8)
            if second_play:
                print("Second button found. Game starting!")
                pg.click(START_COORD)
                return 
        except pg.ImageNotFoundException:
            pass
        time.sleep(0.5)

def main():
    left = min(X_COORD)
    right = max(X_COORD)
    capture_height = (END_CHECK_COORD - Y_COORD) + 1

    area = {
        "top" : Y_COORD,
        "left" : left,
        "width" : (right - left) + 10,
        "height" : capture_height
    }

    local_x_list = [x - left for x in X_COORD]
    lane_info = list(zip(X_COORD, local_x_list))
    mid = (right - left) // 2
    
    if not (os.path.exists(PLAY) and os.path.exists(START)):
        print("Missing image files!")
        return

    start_bot()
    
    with mss.mss() as ss:
        while True:
            image = ss.grab(area)

            # Red check bgra[2] = red
            if image.pixel(mid, capture_height - 1)[2] > 240:
                print("Game Over detected at bottom check-line!")
                os._exit(1)
            
            for screen_x, local_x in lane_info:
            #bgra[0] = blue and black in game is very deep blue
                if image.pixel(local_x, 0)[0] < BLACK:
                    pg.click(screen_x, Y_COORD)
                    time.sleep(0.005)

if __name__ == "__main__":
    try:
        main()
    except pg.FailSafeException:
        print("\nFailsafe triggered by mouse movement. Bot stopped.")