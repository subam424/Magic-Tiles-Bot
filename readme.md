# 🎹 Magic Piano Tiles Bot

A high-performance Python bot designed to play **Magic Piano Tiles** with extreme speed and precision. This bot utilizes **MSS** for ultra-fast screen capturing and **PyAutoGUI** for automated clicking and image recognition.



## 🚀 Features
* **Ultra-Fast Vision:** Uses `mss` to grab screen data directly into memory, bypassing slow standard screenshot methods.
* **Intelligent UI Detection:** Automatically opens the browser and waits for the specific "Play" and "Start" buttons before beginning.
* **Retina Display Optimized:** Designed to handle MacBook Pro high-DPI scaling.
* **Dual-Line Detection:** Checks one horizontal line for black tiles (to click) and a separate line for red tiles (to terminate safely on Game Over).
* **Pre-calculated Logic:** Optimized coordinate mapping to reduce CPU overhead during gameplay.

---

## 🛠 Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/subam424/magic-tiles-bot.git
   
   cd piano-bot
   ```

2. **Install dependencies:**
    ```bash
    pip install pyautogui mss opencv-python
    ```
3. **Grant Permissions (macOS):** 
    ```bash
    Go to System Settings > Privacy & Security. 
    Ensure that your Terminal (or VS Code) has permissions for Accessibility and Screen Recording.
    ```

## 📍 Configuration & Setup

1. **Get your Coordinates:**
    Use the included coords.py script to calibrate your screen.
    ```bash
    python3 coords.py
    ```
    Hover over the center of the 4 lanes to get X_COORD.

    Hover over the "Hit Line" to get Y_COORD.

    Hover slightly below the hit line to get END_CHECK_COORD.

2. **Update Constants**
Update the constants at the top of main.py with the values obtained from coords.py.

## 🎮 How to Run
Run the main script:
```bash
python3 main.py
```
The bot will automatically open the URL and wait for the game UI to load.

## ⚠️ Important Notes
**Browser Zoom:** Must be set to 100%.

**To Stop:** Move your mouse cursor quickly to the top-left corner of your screen to trigger the failsafe.

**Performance:** If the bot double-clicks, increase the time.sleep(0.005) value.

**Color Sensitivity:** If the bot misses tiles, adjust the BLACK = 50 threshold (lower for stricter detection, higher for more sensitive).

## 👤 Author

**Subam Luitel**

**Computer Science Student**

**University of Texas at Arlington**