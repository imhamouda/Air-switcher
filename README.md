### The AirSwitcher project 

AirSwitcher is a Linux command-line tool for 802.11 (Wi-Fi) frame capture and analysis. It puts a wireless interface into monitor mode and decodes management, control, and data frames in real time 
its on  v0.1-alpha — actively in development.

---
### ATTENTION:

- Air Switcher needs to kill some processes like NetworkManager, wpa_supplicant... in order to make a clear path for the monitor mode changing 
- AirSwitcher is built for **educational purposes and authorized security research only**.
- Capturing wireless traffic on networks you do not own or do not have **explicit permission** to test is illegal in most countries. I dont take any  responsibility for misuse of this tool. Only use it on your own network, in a lab environment, or with the written consent of the network owner.

---

### LIMITATIONS:

- 2.4 GHz only for now — no 5 GHz/6 GHz channel support yet
- Channel 13–14 legality varies by country; verify local regulations before use
- Tested primarily on interfaces using `ath9k`/`rtl` family drivers; other chipsets may behave differently
- No packet injection support 
- You cant write the sniffed packets in a .cap file (ill add that soon)
### GOOD THINGS:
    
- It has a user friendly 802.11 packet visualisation so even when you're a beginner you can understand it
- All the management frames and control frames are defined by name , the data frames are not all defined but the DHCP , 4 ways handshake and some data types are absolutely defined 
- it visualize the source BSSID and the distination BSSID
- The sniffer program is made with c++ so fast sniffing with no delay
- You can return your interface to managed mode with one click

### Installation:
```bash
chmod +x AIO.sh
./AIO.sh
```
Thats it :)

### Some features i may add soon 

- Capture saving in a .cap file
- Packets injection
- More specific and advanced interface detection
- The ready AP feature: turns 2 wireless interfaces to a real and secure access point (good for MITM)
