# RPA Network Security Bot
# Runs inside Cisco Packet Tracer (Bot-PC > Programming, Python / Skulpt engine).
# Simulates detecting an attacker and generating the ACL that blocks it on Sec-Router.

from time import sleep


def rpa_security_bot():
    print("--- [RPA NETWORK DEFENDER ACTIVE] ---")
    print("Step 1: Monitoring incoming traffic logs...")
    sleep(2)

    # Detection of the unauthorized host
    attacker_ip = "192.168.2.50"
    print("[ALERT] Unauthorized access detected from: " + attacker_ip)

    print("Step 2: Connecting to Sec-Router for mitigation...")
    sleep(1.5)

    # Automated command generation
    # 'permit ip any any' is required: every ACL ends with an implicit deny,
    # so without it ALL traffic on the interface would be blocked.
    print("[RPA ACTION] Sending Security Configuration:")
    print(">> access-list 100 deny ip host " + attacker_ip + " any")
    print(">> access-list 100 permit ip any any")
    print(">> interface g0/1")
    print(">> ip access-group 100 in")
    sleep(1)

    print("\n--- [RESULT] ---")
    print("SUCCESS: Traffic from " + attacker_ip + " is now filtered.")
    print("Security Status: SECURE - Attacker Blocked.")


if __name__ == "__main__":
    rpa_security_bot()
