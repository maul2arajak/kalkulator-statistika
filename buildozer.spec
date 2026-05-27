[app]

# Informasi aplikasi
title           = Kalkulator Statistik
package.name    = kalkulator_statistik
package.domain  = org.statistika

# Entry point
source.dir      = .
source.include_exts = py,png,jpg,kv,atlas
source.include_patterns = logo_kalkulator_statistika.png

version         = 1.0

# Requirements
requirements    = python3,kivy

# Orientasi layar
orientation     = portrait

# Icon & presplash (gunakan logo kita)
icon.filename   = %(source.dir)s/logo_kalkulator_statistika.png

# Android config
android.permissions     = INTERNET
android.api             = 33
android.minapi          = 21
android.ndk             = 25b
android.archs           = arm64-v8a, armeabi-v7a
android.allow_backup    = True

# Fullscreen
fullscreen      = 0

[buildozer]

# Level log: 2 = verbose
log_level       = 2

# Folder output APK
bin_dir         = ./bin
