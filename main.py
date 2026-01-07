import pyautogui as pg
import mss
import time
import os
from webbrowser import open_new_tab

URL = "https://www.girlsgogames.com/game/magic-piano-tiles"
Y_COORD = 550
X_COORD = [390, 460, 540, 615]
END_CHECK_COORD = 610
BLACK = 50
PLAY = "play.png"
START = "second_start.png"
RED = (253, 18, 1)
pg.PAUSE = 0
pg.FAILSAFE = True

def start_bot():
    open_new_tab(URL)
    while True:
        try:
            play = pg.locateOnScreen(PLAY, confidence=0.8)
            if play:
                print("First button found. Clicking...")
                pg.click(507, 430)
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
                pg.click(507, 400)
                return 
        except pg.ImageNotFoundException:
            pass
        time.sleep(0.5)

    
def main():
    max_time = 300

    left = min(X_COORD)
    right = max(X_COORD)
    capture_height = (END_CHECK_COORD - Y_COORD) + 1

    area = {
        "top" : Y_COORD,
        "left" : left,
        "width" : (right - left) + 10,
        "height" : capture_height
    }
    
    if not (os.path.exists(PLAY) or os.path.exists(START)):
        return

    start_bot()
    start = time.time()
    last_check_time = time.time()
    with mss.mss() as ss:
        while True:
            if (time.time() - start) >= max_time:
                print("Failsafe activated!!")
                return

            image = ss.grab(area)
            
            for x in X_COORD:
                new_x = x - left

                pixel_top = image.pixel(new_x, 0)
                if pixel_top[0] < BLACK:
                    pg.click(x, Y_COORD)

                pixel_bottom = image.pixel(new_x, capture_height - 1)
                r, g, b = pixel_bottom[2], pixel_bottom[1], pixel_bottom[0]
                
                if r > 240 and g < 50 and b < 50:
                    print("Game Over detected at bottom check-line!")
                    os._exit(1)

if __name__ == "__main__":
    try:
        main()
    except pg.FailSafeException:
        print("\nFailsafe triggered by mouse movement. Bot stopped.")