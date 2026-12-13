import os
import shutil
import subprocess
color_azrag = "\033[34m"
color_akhthar = "\033[92m"
color_idk = "\033[93m"
color_red = "\033[91m"
normal = "\033[0m"
peak = r"""
   _____  .__        _________       .__  __         .__                  
  /  _  \ |__|______/   _____/_  _  _|__|/  |_  ____ |  |__   ___________ 
 /  /_\  \|  \_  __ \_____  \\ \/ \/ /  \   __\/ ___\|  |  \_/ __ \_  __ \
/    |    \  ||  | \/        \\     /|  ||  | \  \___|   Y  \  ___/|  | \/
\____|__  /__||__| /_______  / \/\_/ |__||__|  \___  >___|  /\___  >__|   
        \/                 \/                      \/     \/     \/       
        """

def print_banner():
    terminal_width = shutil.get_terminal_size().columns
    print(color_azrag, end="")
    for line in peak.splitlines():
        print(line.center(terminal_width))
    print(normal, end="")