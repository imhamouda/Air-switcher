import subprocess
import os 
color_azrag = "\033[34m"
color_akhthar = "\033[92m"
color_idk = "\033[93m"
color_red = "\033[91m"
normal = "\033[0m"

def managed_mode(interface):
    processes = ["NetworkManager" , "wpa_supplicant" , "avahi-daemon" , "systemd-networkd"]
    subprocess.run(["sudo" , "ip" , "link" , "set" , interface , "down"] , check=True)
    subprocess.run(["sudo" , "iw" , "dev" , interface , "set" , "type" , "managed"] , check=True)
    subprocess.run(["sudo", "ip", "link", "set", interface, "up"], check=True)
    for proc in processes:
        subprocess.run(["sudo" , "systemctl" , "start" , proc])
    return f"{color_akhthar}[+] {interface} set to managed mode{normal}"