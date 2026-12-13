#!/bin/bash
set -e
cd "$(dirname "$0")"

if command -v apt >/dev/null 2>&1; then
    sudo apt update
    sudo apt install -y git cmake build-essential libpcap-dev libssl-dev python3 iw rfkill psmisc
elif command -v pacman >/dev/null 2>&1; then
    sudo pacman -S --needed --noconfirm git cmake base-devel libpcap openssl python iw rfkill psmisc
elif command -v dnf >/dev/null 2>&1; then
    sudo dnf install -y git cmake gcc-c++ make libpcap-devel openssl-devel python3 iw rfkill psmisc
else
    echo "[-] Unsupported distro, install dependencies manually. See my README.md file for the exact dependencies"
    exit 1
fi

if [ ! -f /usr/local/include/tins/tins.h ] && [ ! -f /usr/include/tins/tins.h ]; then
    rm -rf /tmp/libtins
    git clone https://github.com/mfontanini/libtins.git /tmp/libtins
    mkdir -p /tmp/libtins/build
    ( cd /tmp/libtins/build && cmake .. -DLIBTINS_ENABLE_CXX11=1 && make -j"$(nproc)" )
    sudo make -C /tmp/libtins/build install
    sudo ldconfig
fi

 chmod +x build.sh
./build.sh

mkdir -p build
g++ -std=c++14 -shared -fPIC -o build/libsniffer-test.so src/sniffer.cpp \
    -I/usr/local/include -L/usr/local/lib -ltins -lpcap
echo "[+] Build complete: The sniffer is ready :)"

chmod +x src/main.py
sudo ln -sf "$(pwd)/src/main.py" /usr/local/bin/airswitcher
echo "[+] airswitcher is installed :) , to run it type 'sudo airswitcher'"