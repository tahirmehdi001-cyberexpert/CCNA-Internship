# Week 5 – Task 14: Wireless Networking

<p align="center">
  <strong>TechBiz Security – CCNA Internship Program</strong><br>
  <strong>Wireless Network Implementation | Cisco Packet Tracer</strong>
</p>

---

## Project Overview

This project demonstrates the design, configuration, and verification of two separate wireless networks using Cisco Packet Tracer.

The implementation includes two secured WLANs, dedicated VLANs, centralized DHCP services, and inter-VLAN routing using a Cisco 2911 router. Both wireless networks were configured with WPA2-Personal authentication and AES encryption.

The objective was to understand practical wireless networking concepts and integrate wireless clients into a VLAN-based network infrastructure.

## Objectives

- Configure two independent wireless networks with unique SSIDs.
- Implement WPA2-Personal security with AES encryption.
- Assign separate VLANs to STAFF and GUEST networks.
- Configure 802.1Q trunking between the switch and router.
- Implement router-on-a-stick for inter-VLAN routing.
- Configure centralized DHCP services on the router.
- Verify wireless client connectivity and inter-VLAN communication.

## Network Topology

**Devices Used:**

| Device | Quantity | Purpose |
|---|---:|---|
| Cisco 2911 Router | 1 | Inter-VLAN routing and DHCP |
| Cisco 2960 Switch | 1 | VLAN and trunk management |
| WRT300N Wireless Router | 2 | Wireless network access |
| Wireless Laptop | 2 | STAFF and GUEST clients |

### Topology Diagram

<!-- Replace with your actual Packet Tracer topology screenshot -->

![Wireless Network Topology](screenshots/Wireless-Topology.png)

## Network Architecture

Two wireless networks were deployed with separate VLAN assignments.

| Parameter | STAFF Network | GUEST Network |
|---|---|---|
| SSID | TB-STAFF | TB-GUEST |
| VLAN | 10 | 20 |
| Subnet | 192.168.10.0/24 | 192.168.20.0/24 |
| Default Gateway | 192.168.10.1 | 192.168.20.1 |
| Wireless Channel | 6 | 11 |
| Security | WPA2-Personal | WPA2-Personal |
| Encryption | AES | AES |
| DHCP | Enabled | Enabled |

## IP Addressing and DHCP

The Cisco 2911 router provides centralized DHCP services through two separate DHCP pools.

| Client | Assigned IP Address | Default Gateway |
|---|---|---|
| STAFF-LAPTOP | 192.168.10.23 | 192.168.10.1 |
| GUEST-LAPTOP | 192.168.20.26 | 192.168.20.1 |

The WRT300N built-in DHCP servers were disabled to ensure that wireless clients received their IP configurations directly from the Cisco router.

## Configuration Highlights

### 1. Router-on-a-Stick

The router was configured with 802.1Q subinterfaces for VLANs 1, 10, and 20.

```cisco
interface GigabitEthernet0/0
 no ip address
 no shutdown

interface GigabitEthernet0/0.1
 encapsulation dot1Q 1 native
 ip address 192.168.1.1 255.255.255.0

interface GigabitEthernet0/0.10
 encapsulation dot1Q 10
 ip address 192.168.10.1 255.255.255.0

interface GigabitEthernet0/0.20
 encapsulation dot1Q 20
 ip address 192.168.20.1 255.255.255.0
```

### 2. DHCP Configuration

```cisco
ip dhcp excluded-address 192.168.10.1 192.168.10.20
ip dhcp excluded-address 192.168.20.1 192.168.20.20

ip dhcp pool STAFF-WIFI
 network 192.168.10.0 255.255.255.0
 default-router 192.168.10.1
 dns-server 8.8.8.8

ip dhcp pool GUEST-WIFI
 network 192.168.20.0 255.255.255.0
 default-router 192.168.20.1
 dns-server 8.8.8.8
```

### 3. Switch VLAN and Trunk Configuration

- VLAN 10 assigned to the STAFF wireless access point/router.
- VLAN 20 assigned to the GUEST wireless access point/router.
- Fa0/1 configured as an 802.1Q trunk to R1.
- Fa0/4 configured as an access port in VLAN 10.
- Fa0/5 configured as an access port in VLAN 20.

## Verification and Testing

The following tests were performed to validate the network implementation.

| Test | Command | Result |
|---|---|---|
| STAFF Gateway | `ping 192.168.10.1` | Successful |
| GUEST Gateway | `ping 192.168.20.1` | Successful |
| Inter-VLAN Connectivity | `ping 192.168.20.26` | Successful |
| VLAN Verification | `show vlan brief` | Verified |
| Trunk Verification | `show interfaces trunk` | Verified |
| Router Interfaces | `show ip interface brief` | Verified |
| DHCP Pools | `show ip dhcp pool` | Verified |

**Connectivity Results:**
- STAFF-LAPTOP successfully reached its default gateway.
- GUEST-LAPTOP successfully reached its default gateway.
- STAFF-LAPTOP successfully communicated with GUEST-LAPTOP across VLANs.
- All reported ping tests completed with zero packet loss.

## Screenshots and Evidence

The following screenshots document the configuration and verification process.

| No. | Screenshot | Description |
|---|---|---|
| 01 | `Wireless-Topology.png` | Complete network topology |
| 02 | `STAFF-Laptop-IP.png` | STAFF client IP configuration |
| 03 | `GUEST-Laptop-IP.png` | GUEST client IP configuration |
| 04 | `WRT-STAFF-Wireless-Settings.png` | STAFF SSID and channel |
| 05 | `WRT-STAFF-Wireless-Security.png` | STAFF WPA2 and AES security |
| 06 | `WRT-GUEST-Wireless-Settings.png` | GUEST SSID and channel |
| 07 | `WRT-GUEST-Wireless-Security.png` | GUEST WPA2 and AES security |
| 08 | `SW1-VLAN-Verification.png` | VLAN configuration |
| 09 | `SW1-Trunk-Verification.png` | Trunk configuration |
| 10 | `R1-Interface-Verification.png` | Router interface status |
| 11 | `R1-DHCP-Verification.png` | DHCP pool verification |
| 12 | `GUEST-Gateway-Ping.png` | GUEST gateway connectivity |
| 13 | `STAFF-Gateway-Ping.png` | STAFF gateway connectivity |
| 14 | `Inter-VLAN-Client-Ping.png` | Inter-VLAN connectivity |

## Project Files

- **Packet Tracer File:** `Task14-Wireless-Networking.pkt`
- **Technical Report:** `TechBiz_Week5_Task14_Wireless_Networking_Report_Updated.docx`
- **Screenshots:** `screenshots/`

## Limitations and Future Improvements

The STAFF and GUEST networks are assigned to separate VLANs, but inter-VLAN communication is currently permitted.

Future improvements may include:

- Implementing ACLs to restrict unauthorized communication between STAFF and GUEST VLANs.
- Enforcing guest network isolation.
- Integrating a Wireless LAN Controller (WLC) for centralized access-point management.
- Adding network monitoring and security logging.

## Conclusion

This project provided practical experience in wireless network deployment, WLAN security, VLAN segmentation, DHCP configuration, 802.1Q trunking, and router-on-a-stick implementation.

Successful connectivity tests confirmed that both wireless clients obtained their IP configurations and communicated with their respective gateways. Inter-VLAN communication was also verified successfully.

The implementation strengthened practical networking skills and provided valuable hands-on experience with enterprise-style wireless network infrastructure.

---

## Author

**Tahir Mehdi**  
CCNA Certified | Computer Science Student | Networking & Cybersecurity Enthusiast

- **GitHub:** [tahirmehdi001-cyberexpert](https://github.com/tahirmehdi001-cyberexpert)
- **LinkedIn:** [tahirmehdi18](https://www.linkedin.com/in/tahirmehdi18/)
- **TryHackMe:** [tahirmehdi001](https://tryhackme.com/p/tahirmehdi001)

---

<p align="center">
  <strong>TechBiz Security – CCNA Internship | Week 5 | Task 14</strong><br>
  <em>Hands-on Networking • Wireless Security • VLANs • DHCP • Inter-VLAN Routing</em>
</p>