# 🤖 RPA Network Security Automation (Cisco Packet Tracer)

A **Cisco Packet Tracer** project that simulates how a **Robotic Process Automation (RPA)** bot could respond to a network attack: it "detects" an attacker and generates the Cisco IOS **ACL** commands that block it at the gateway router.

> This is an **educational simulation** of the RPA idea. The attacker's IP address is defined in the script, and the bot prints the configuration it would deploy.

## 🌟 Key Features
- **Threat detection (simulated)** – the bot flags an unauthorized host based on simulated failed SSH/Telnet attempts.
- **RPA decision logic** – Python logic decides the mitigation without human input.
- **Automatic policy generation** – produces the Cisco IOS ACL commands to block the attacker on the router.

## 🗺️ Network Topology
| Device | Role |
|---|---|
| **Sec-Router** (Cisco 2911) | Gateway / firewall where the ACL is applied |
| **Bot-PC** | Control server that runs the Python RPA script |
| **Attacker-PC** (`192.168.2.50`) | Source of the malicious traffic |

Open **`RPA-Network-Security-Automation.pkt`** in Cisco Packet Tracer 8.2 or newer to see the full topology.

## 🐍 The Automation Script
Packet Tracer runs Python with the Skulpt engine, which cannot open real connections to the router, so the script demonstrates the **operational logic** of the bot:

```python
from time import sleep

def rpa_security_bot():
    print("--- [RPA NETWORK DEFENDER ACTIVE] ---")
    print("Step 1: Monitoring incoming traffic logs...")
    sleep(2)

    # Detection of the unauthorized host
    attacker_ip = "192.168.2.50"
    print(f"[ALERT] Unauthorized access detected from: {attacker_ip}")

    print("Step 2: Connecting to Sec-Router for mitigation...")
    sleep(1.5)

    # Automated command generation
    print("[RPA ACTION] Sending Security Configuration:")
    print(f">> access-list 100 deny ip host {attacker_ip} any")
    print(">> access-list 100 permit ip any any")
    print(">> interface g0/1")
    print(">> ip access-group 100 in")
    sleep(1)

    print("\n--- [RESULT] ---")
    print(f"SUCCESS: Traffic from {attacker_ip} is now filtered.")
    print("Security Status: SECURE - Attacker Blocked.")

if __name__ == "__main__":
    rpa_security_bot()
```

> **Note:** `access-list 100 permit ip any any` is required after the `deny` line. Every ACL ends with an implicit *deny any*, so without it the router would block **all** traffic on that interface, not only the attacker.

## ⚙️ How It Works
1. **Detection** – the bot identifies `192.168.2.50` as a threat (simulated failed login logs).
2. **Mitigation** – it generates an inbound extended ACL (`100`) for the router's `GigabitEthernet0/1` interface.
3. **Verification** – it confirms the policy; on the router you can check it with:
   ```
   show access-lists
   show ip interface g0/1
   ```

## 🛠️ Tools Used
- Cisco Packet Tracer 8.2+
- Python (Skulpt engine inside Packet Tracer)
- Git / GitHub

## 🚀 Future Work
- Run the bot outside Packet Tracer and push the ACL to a real or virtual router over SSH (e.g. with Netmiko)
- Read real syslog / failed-login events instead of a fixed IP

## 👤 Author
**Abdulrahman Munir Abdulsamad** – Information Technology Specialist

## 📄 License
This project is licensed under the [MIT License](LICENSE).
