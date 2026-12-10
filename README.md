# //\ESHT/\ST/C Local Flasher v1.0.0

*Created by **vimcma***

This program was created to make it easier for beginners to flash controllers for **Meshtastic**. 

After setting up the environment and running the program, you simply need to follow the interactive wizard by selecting the options and answering the prompts. Once all options are selected, the program will handle the entire flashing process automatically and exit upon success.

> **⚠️ IMPORTANT NOTE:**  
> Prior to running the flasher, make sure that your controller is in **DFU/Boot mode**. Please refer to your controller's datasheet for instructions on how to switch it into DFU/Boot mode.

---

## 📋 Requirements

* **Python:** `>= 3.10`
* **esptool:** `>= 4.7`
* **pyserial:** `>= 3.5`
* **requests:** `>= 2.31`
* **termcolor:** `>= 3.3.0`

---

## ⚙️ Installation & Setup

> **Please Note:** Prior to using this tool, you need to create a Python virtual environment (`venv`) in your project folder and install all required dependencies.

### Windows Setup
Assuming your project folder is `C:\my_python_projects\meshtastic\flasher`, run the following commands in **CMD**:

```cmd
C:\Users\user>cd C:\my_python_projects\meshtastic\flasher
C:\my_python_projects\meshtastic\flasher>python -m venv .
C:\my_python_projects\meshtastic\flasher>Scripts\activate
```

### Ubuntu / Linux Setup
Assuming your project folder is `/home/user/my_python_projects/meshtastic/flasher`, run the following commands in your **terminal**:

```bash
cd ~/my_python_projects/meshtastic/flasher
python3 -m venv .
. bin/activate
```

### Installing Dependencies
Once your virtual environment is activated, install the necessary libraries:

```bash
pip install requests pyserial esptool termcolor
```

---

## 💻 Usage Examples

### Windows Console Example

```text
(flasher) C:\ALL.PYTHON.PROJECTS\Meshtastic\flasher>py meshtastic_flasher_v1.0.0.py
  [1] COM6 — USB Serial Device (COM6)

Select serial port (1-2): 1
Fetching supported Meshtastic hardware...
Filter device by name (e.g. 'heltec', 'rak4631', 'tbeam', 'xiao', or Enter for all): XIAO
  [1] Seeed Xiao ESP32-S3 (seeed-xiao-s3 | esp32-s3)
  [2] Seeed Xiao NRF52840 Kit (seeed_xiao_nrf52840_kit | nrf52840)

Select target device (1-2): 1
Fetching latest Meshtastic firmware releases...
  [1] v2.8.3.65961e2 (pre-release)
  [2] v2.8.2.d5f1619 (pre-release)
  [3] v2.8.2.4c89b69 (pre-release)
  [4] v2.8.1.8e6a88d (pre-release)
  [5] v2.8.0.47db0e3 (pre-release)
  [6] v2.8.0.7239fe8 (pre-release)
  [7] v2.7.26.54e0d8d (stable)
  [8] v2.7.25.104df5f (pre-release)
  [9] v2.7.24.472b14c (pre-release)
  [10] v2.7.23.b246bcd (pre-release)

Select firmware release (1-10): 1
Downloading firmware-esp32s3-2.8.3.65961e2.zip...
Extracting firmware-seeed-xiao-s3-2.8.3.65961e2.factory.bin...
Perform full flash erase before writing? [Y/n]: y
Erasing flash on COM6...
esptool v5.7.0
Connected to ESP32-S3 on COM6:
Chip type:          ESP32-S3 (QFN56) (revision v0.2)
Features:           Wi-Fi, BT 5 (LE), Dual Core + LP Core, 240MHz, Embedded PSRAM 8MB (AP_3v3)
Crystal frequency:  40MHz
USB mode:           USB-Serial/JTAG
MAC:                84:c7:bb:70:2c:8c

Stub flasher running.

Flash memory erased successfully in 5.1 seconds.

Hard resetting via RTS pin...
Flashing firmware-seeed-xiao-s3-2.8.3.65961e2.factory.bin to COM6 at 0x0...
esptool v5.7.0
Connected to ESP32-S3 on COM6:
Chip type:          ESP32-S3 (QFN56) (revision v0.2)
Features:           Wi-Fi, BT 5 (LE), Dual Core + LP Core, 240MHz, Embedded PSRAM 8MB (AP_3v3)
Crystal frequency:  40MHz
USB mode:           USB-Serial/JTAG
MAC:                84:c7:bb:70:2c:8c

Stub flasher running.
Changing baud rate to 921600...
Changed.

Configuring flash size...
Flash will be erased from 0x00000000 to 0x00245fff...
Wrote 2379920 bytes (1464450 compressed) at 0x00000000 in 9.2 seconds (2061.0 kbit/s).
Hash of data verified.

Hard resetting via RTS pin...
ESP32 flash complete!
```

### Ubuntu Console Example

```text
(flasher) vimcma@micro:~/Desktop/ALL.MY/my.projects/meshtastic/flasher/project$ py meshtastic_flasher_v1.0.0.py
  [1] /dev/ttyS4 — n/a
  [2] /dev/ttyS31 — n/a
  [3] /dev/ttyS30 — n/a
  [4] /dev/ttyS29 — n/a
  [5] /dev/ttyS28 — n/a
  [6] /dev/ttyS27 — n/a
  [7] /dev/ttyS26 — n/a
  [8] /dev/ttyS25 — n/a
  [9] /dev/ttyS24 — n/a
  [10] /dev/ttyS23 — n/a
  [11] /dev/ttyS22 — n/a
  [12] /dev/ttyS21 — n/a
  [13] /dev/ttyS20 — n/a
  [14] /dev/ttyS19 — n/a
  [15] /dev/ttyS18 — n/a
  [16] /dev/ttyS17 — n/a
  [17] /dev/ttyS16 — n/a
  [18] /dev/ttyS15 — n/a
  [19] /dev/ttyS14 — n/a
  [20] /dev/ttyS13 — n/a
  [21] /dev/ttyS12 — n/a
  [22] /dev/ttyS11 — n/a
  [23] /dev/ttyS10 — n/a
  [24] /dev/ttyS9 — n/a
  [25] /dev/ttyS8 — n/a
  [26] /dev/ttyS7 — n/a
  [27] /dev/ttyS6 — n/a
  [28] /dev/ttyS5 — n/a
  [29] /dev/ttyS3 — n/a
  [30] /dev/ttyS2 — n/a
  [31] /dev/ttyS1 — n/a
  [32] /dev/ttyS0 — n/a
  [33] /dev/ttyACM0 — USB JTAG/serial debug unit

Select serial port (1-33): 33
Fetching supported Meshtastic hardware...
Filter device by name (e.g. 'heltec', 'rak4631', 'tbeam', 'xiao', or Enter for all): xiao
  [1] Seeed Xiao ESP32-S3 (seeed-xiao-s3 | esp32-s3)
  [2] Seeed Xiao NRF52840 Kit (seeed_xiao_nrf52840_kit | nrf52840)

Select target device (1-2): 1
Fetching latest Meshtastic firmware releases...
  [1] v2.8.3.65961e2 (pre-release)
  [2] v2.8.2.d5f1619 (pre-release)
  [3] v2.8.2.4c89b69 (pre-release)
  [4] v2.8.1.8e6a88d (pre-release)
  [5] v2.8.0.47db0e3 (pre-release)
  [6] v2.8.0.7239fe8 (pre-release)
  [7] v2.7.26.54e0d8d (stable)
  [8] v2.7.25.104df5f (pre-release)
  [9] v2.7.24.472b14c (pre-release)
  [10] v2.7.23.b246bcd (pre-release)

Select firmware release (1-10): 1
Downloading firmware-esp32s3-2.8.3.65961e2.zip...
Extracting firmware-seeed-xiao-s3-2.8.3.65961e2.factory.bin...
Perform full flash erase before writing? [Y/n]: y
Erasing flash on /dev/ttyACM0...
esptool v5.7.0
Connected to ESP32-S3 on /dev/ttyACM0:
Chip type:          ESP32-S3 (QFN56) (revision v0.2)
Features:           Wi-Fi, BT 5 (LE), Dual Core + LP Core, 240MHz, Embedded PSRAM 8MB (AP_3v3)
Crystal frequency:  40MHz
USB mode:           USB-Serial/JTAG
MAC:                84:c7:bb:70:2c:8c

Stub flasher running.

Flash memory erased successfully in 4.6 seconds.

Hard resetting via RTS pin...
Flashing firmware-seeed-xiao-s3-2.8.3.65961e2.factory.bin to /dev/ttyACM0 at 0x0...
esptool v5.7.0
Connected to ESP32-S3 on /dev/ttyACM0:
Chip type:          ESP32-S3 (QFN56) (revision v0.2)
Features:           Wi-Fi, BT 5 (LE), Dual Core + LP Core, 240MHz, Embedded PSRAM 8MB (AP_3v3)
Crystal frequency:  40MHz
USB mode:           USB-Serial/JTAG
MAC:                84:c7:bb:70:2c:8c

Stub flasher running.
Changing baud rate to 921600...
Changed.

Configuring flash size...
Flash will be erased from 0x00000000 to 0x00245fff...
Wrote 2379920 bytes (1464450 compressed) at 0x00000000 in 9.5 seconds (2000.4 kbit/s).
Hash of data verified.

Hard resetting via RTS pin...
ESP32 flash complete!
```
