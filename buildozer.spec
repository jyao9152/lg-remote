[app]
title = LG Remote
package.name = lgremote
package.domain = com.example
source.dir = .
source.include_exts = py
version = 1.0
requirements = python3,kivy,pyjnius
orientation = portrait
fullscreen = 0
android.permissions = TRANSMIT_IR
android.minapi = 23
android.accept_sdk_license = True
android.archs = arm64-v8a, armeabi-v7a

[buildozer]
log_level = 2
