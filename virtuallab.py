#!/usr/bin/env python3
import argparse,json,sys
ROUTES={
 ("windows-pc","android"):("Yes","Official Android Emulator / Android Studio","virtual-mobile-studio"),
 ("windows-pc","ios"):("No","Apple does not allow iOS virtualization on Windows. Use a real iPhone, a Mac with Xcode Simulator, or a legal remote real-device service (BrowserStack/Sauce Labs type).",""),
 ("windows-pc","macos"):("No","macOS licence allows virtualization only on Apple hardware. Use a real Mac or a legal Mac cloud/remote Mac service.",""),
 ("android-phone","pc"):("Limited","QEMU in Termux with lightweight Linux; Windows will be very slow and needs licence.","virtual-pc-on-mobile"),
 ("iphone","android"):("No","iOS cannot run a virtual Android phone. Use Android Studio on PC, a real Android device, or a remote real-device service.",""),
 ("mac","windows"):("Yes","Parallels Desktop, VMware Fusion or UTM with a licensed Windows image.",""),
 ("mac","ios"):("Simulator","Xcode Simulator (not a full virtual iPhone).",""),
 ("mac","macos"):("Yes","UTM/Parallels on Apple hardware under Apple licence.",""),
 ("any","browser"):("Yes","Isolated Chrome/Chromium profiles with device emulation.","virtual-browser-studio"),
}
def route(host,guest):
    key=(host,guest)
    if key not in ROUTES and guest=="browser":key=("any","browser")
    if key not in ROUTES:return {"host":host,"guest":guest,"possible":"Unknown","route":"Check vendor licence and hardware virtualization support."}
    possible,how,tool=ROUTES[key];return {"host":host,"guest":guest,"possible":possible,"route":how,"recommended_tool":tool}
def main():
    a=argparse.ArgumentParser();a.add_argument("--host",required=True,choices=["windows-pc","android-phone","iphone","mac","any"]);a.add_argument("--guest",required=True,choices=["android","ios","macos","windows","pc","browser"]);x=a.parse_args()
    print(json.dumps(route(x.host,x.guest),indent=2));return 0
if __name__=="__main__":sys.exit(main())
