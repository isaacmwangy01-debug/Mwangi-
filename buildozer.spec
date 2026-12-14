[app]
# --- Your App ---
title = My App
package.name = myapp
package.domain = com.myname.myapp
version = 0.1

# --- Source ---
source.dir = .
source.include_exts = py,png,jpg,kv,atlas
source.exclude_exts = spec,txt,md

# --- Requirements ---
requirements = python3,kivy

# --- Orientation / Display ---
orientation = portrait
fullscreen = 0

# --- Android - THIS IS THE FIX ---
android.permissions = INTERNET
android.api = 33
android.minapi = 24
android.sdk = 33
android.ndk = 25b
android.accept_sdk_license = True
android.archs = arm64-v8a, armeabi-v7a
android.allow_backup = True

# --- p4a ---
p4a.branch = master
p4a.fork = kivy
p4a.bootstrap = sdl2

[buildozer]
log_level = 2
warn_on_root = 1
