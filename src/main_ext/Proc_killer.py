import subprocess
import os
color_azrag = "\033[34m"
color_akhthar = "\033[92m"
color_idk = "\033[93m"
color_red = "\033[91m"
normal = "\033[0m"

def killing_proc():
    processes = ["NetworkManager" , "wpa_supplicant" , "dhclient" , "avahi-deamon" , "dhcpcd" , "systemd-network"] 
    for proc in processes:
        subprocess.run(["sudo" , "killall" , proc] ,
        stdout = subprocess.DEVNULL , 
        stderr = subprocess.DEVNULL )
    return f"{color_akhthar}[+] Finished killing processes{normal}\n"