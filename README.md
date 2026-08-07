# Mobile/IoT Security Scanner

<p align="center">
  ![Stars](https://img.shields.io/github/stars/ridhinva/mobile-iot-scanner?style=for-the-badge)
  ![Forks](https://img.shields.io/github/forks/ridhinva/mobile-iot-scanner?style=for-the-badge)
  ![Issues](https://img.shields.io/github/issues/ridhinva/mobile-iot-scanner?style=for-the-badge)
  ![License](https://img.shields.io/github/license/ridhinva/mobile-iot-scanner?style=for-the-badge)
  ![Last Commit](https://img.shields.io/github/last-commit/ridhinva/mobile-iot-scanner?style=for-the-badge)
  ![Build Status](https://img.shields.io/github/actions/workflow/status/ridhinva/mobile-iot-scanner/ci.yml?style=for-the-badge)
  ![Mobile](https://img.shields.io/badge/Mobile%2FIoT-Security%20Scanner-critical?style=for-the-badge)
  ![Python](https://img.shields.io/badge/Python-3.10%2B-blue?style=for-the-badge&logo=python)
</p>

---

## 🎯 Overview

**Mobile/IoT security scanner** for Android exported components, iOS URL schemes, BLE pairing, MQTT/CoAP exposure, and firmware update flaws.

| Check | Severity | Description |
|-------|----------|-------------|
| Android Exported Components | 🔴 CRITICAL | Activity, Service, Receiver, Provider |
| iOS URL Scheme Hijacking | 🟠 HIGH | Universal Links, custom schemes |
| Certificate Pinning Bypass | 🟠 HIGH | Frida, Objection detection |
| Insecure Data Storage | 🟠 HIGH | SharedPreferences, Keychain, SQLite |
| BLE Pairing/Key Exchange | 🟡 MEDIUM | Just Works, numeric comparison |
| MQTT/CoAP Exposure | 🔴 CRITICAL | Unencrypted, no auth |
| Firmware Update Flaws | 🔴 CRITICAL | No signing/verification |
| Hardware Debug Interfaces | 🟡 MEDIUM | JTAG, UART, SWD exposure |


---

## 🚀 Quick Start

```bash
git clone https://github.com/ridhinva/mobile-iot-scanner.git
cd mobile-iot-scanner
pip install requests frida-tools
python3 mobile_iot_scanner.py --target app.apk --mode android
```

---

## ⚖️ Disclaimer

For authorized security testing only.
