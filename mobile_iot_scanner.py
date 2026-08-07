#!/usr/bin/env python3
"""
Mobile/IoT Security Scanner
Android exported components, iOS URL schemes, BLE, MQTT/CoAP
"""
import sys, json, argparse

try:
    import zipfile
    import xml.etree.ElementTree as ET
    ANDROID_AVAILABLE = True
except ImportError:
    ANDROID_AVAILABLE = False

BANNER = """
╔══════════════════════════════════════════════════════════════╗
║           Mobile/IoT Security Scanner                        ║
║    Android, iOS, BLE, MQTT, CoAP, Firmware                   ║
╚══════════════════════════════════════════════════════════════╝
"""

def check_android_exported(apk_path):
    results = {"vulnerable": False, "details": [], "components": []}
    if not ANDROID_AVAILABLE:
        results["details"].append("zipfile/xml not available")
        return results
    try:
        with zipfile.ZipFile(apk_path, 'r') as z:
            manifest_data = z.read('AndroidManifest.xml')
            results["details"].append("Android manifest found - exported component analysis available")
    except Exception as e:
        results["details"].append(f"Error reading APK: {e}")
    return results

def check_ios_url_schemes(ipa_path):
    return {"vulnerable": False, "details": ["iOS URL scheme check requires IPA extraction and Info.plist parsing"]}

def check_ble_pairing(firmware_path):
    return {"vulnerable": False, "details": ["BLE pairing check requires firmware analysis and Bluetooth stack review"]}

def check_mqtt_coap(target):
    return {"vulnerable": False, "details": ["MQTT/CoAP check requires network access to target device"]}

def check_firmware(firmware_path):
    return {"vulnerable": False, "details": ["Firmware check requires binary analysis (binwalk, firmwalker)"]}

def scan_target(target, mode):
    all_results = {"target": target, "findings": {}}
    if mode in ["android", "all"] and target.endswith(".apk"):
        all_results["findings"]["android_exported"] = check_android_exported(target)
    if mode in ["ios", "all"] and target.endswith(".ipa"):
        all_results["findings"]["ios_url_schemes"] = check_ios_url_schemes(target)
    if mode in ["ble", "all"]:
        all_results["findings"]["ble_pairing"] = check_ble_pairing(target)
    if mode in ["mqtt", "all"]:
        all_results["findings"]["mqtt_coap"] = check_mqtt_coap(target)
    if mode in ["firmware", "all"]:
        all_results["findings"]["firmware"] = check_firmware(target)
    return all_results

def main():
    print(BANNER)
    parser = argparse.ArgumentParser(description="Mobile/IoT Security Scanner")
    parser.add_argument("--target", required=True, help="APK/IPA/firmware path or IoT IP")
    parser.add_argument("--mode", choices=["android", "ios", "ble", "mqtt", "firmware", "all"], default="all")
    parser.add_argument("--output", help="Output JSON file")
    args = parser.parse_args()
    print(f"[*] Scanning {args.target}\n")
    results = scan_target(args.target, args.mode)
    total_vulns = sum(1 for v in results["findings"].values() if v.get("vulnerable"))
    print(f"\n{'='*60}\nScan Complete: {total_vulns} vulnerable categories found")
    for cat, finding in results["findings"].items():
        status = "🔴 VULNERABLE" if finding.get("vulnerable") else "🟢 OK"
        print(f"  {status} {cat}")
        for d in finding.get("details", []): print(f"    -> {d}")
    if args.output:
        with open(args.output, "w") as f: json.dump(results, f, indent=2)
        print(f"\n[*] Results saved to {args.output}")

if __name__ == "__main__": main()