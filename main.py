import pyautogui as pg
import mss
import time

URL = "https://www.girlsgogames.com/game/magic-piano-tiles"
Y_COORD = 524
X_COORD = [390, 460, 540, 615]
END_CHECK_COORD = 600
COLOR = 50
pg.PAUSE = 0
pg.FAILSAFE = True

def main():
    start = time.time()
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

    print("Starting......")
    print("Switch to game window")
    time.sleep(5)
    print("Press SPACE to quit!!")

    # click on start
    pg.click(507, 401)

    with mss.mss() as ss:
        while True:
            if (time.time() - start) >= max_time:
                print("Failsafe activated!!")
                break

            image = ss.grab(area)
            
            for x in X_COORD:
                new_x = x - left

                if image.pixel(new_x, 0)[0] < COLOR:
                    pg.click(x, Y_COORD)
                    time.sleep(0.005)

if __name__ == "__main__":
    try:
        main()
    except pg.FailSafeException:
        print("\nFailsafe triggered by mouse movement. Bot stopped.")