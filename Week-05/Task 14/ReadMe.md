# 📡 Week 5 – Task 14: Wireless Network Implementation

<p align="center">
  <strong>TechBiz Security – CCNA Internship Program</strong><br>
  Wireless Networking | Cisco Packet Tracer
</p>

<p align="center">
  <img src="https://img.shields.io/badge/CCNA-Internship-blue?style=for-the-badge&logo=cisco" alt="CCNA Internship">
  <img src="https://img.shields.io/badge/Week-05-orange?style=for-the-badge" alt="Week 5">
  <img src="https://img.shields.io/badge/Task-14-success?style=for-the-badge" alt="Task 14">
  <img src="https://img.shields.io/badge/Packet%20Tracer-Networking-0078D4?style=for-the-badge" alt="Packet Tracer">
</p>

---

## 📌 Project Overview

This project demonstrates the design, configuration, implementation, and verification of two independent wireless networks using **Cisco Packet Tracer**.

The network consists of separate STAFF and GUEST wireless LANs, each assigned to a dedicated VLAN and protected using WPA2-Personal authentication with AES encryption.

A Cisco 2911 router provides centralized DHCP services and inter-VLAN routing through a Router-on-a-Stick configuration, while a Cisco 2960 switch manages VLAN segmentation and 802.1Q trunking.

The implementation demonstrates practical knowledge of wireless networking, network segmentation, wireless security, and enterprise network infrastructure.

## 🎯 Project Objectives

- Deploy two independent wireless networks with unique SSIDs.
- Configure WPA2-Personal authentication with AES encryption.
- Implement separate VLANs for STAFF and GUEST wireless clients.
- Configure 802.1Q trunking between the switch and router.
- Implement Router-on-a-Stick for inter-VLAN routing.
- Configure centralized DHCP services on the Cisco router.
- Verify wireless connectivity and inter-VLAN communication.
- Document configuration and verification evidence.

## 🖥️ Network Topology

### Devices and Components

| Device | Quantity | Function |
|---|---:|---|
| Cisco 2911 Router | 1 | Inter-VLAN routing and DHCP |
| Cisco 2960 Switch | 1 | VLAN and trunk management |
| WRT300N Wireless Router | 2 | Wireless network access |
| Wireless Laptop | 2 | STAFF and GUEST clients |

### Topology Diagram

![Wireless Network Topology](Screenshots/Wireless-Topology.jpg)

## 🌐 Network Architecture

Two separate wireless networks were configured with dedicated VLANs and IP subnets.

| Parameter | STAFF Network | GUEST Network |
|---|---|---|
| SSID | TB-STAFF | TB-GUEST |
| VLAN ID | 10 | 20 |
| Network | 192.168.10.0/24 | 192.168.20.0/24 |
| Default Gateway | 192.168.10.1 | 192.168.20.1 |
| Wireless Channel | 6 | 11 |
| Authentication | WPA2-Personal | WPA2-Personal |
| Encryption | AES | AES |
| DHCP | Enabled | Enabled |

## 🔐 Wireless Security

Both wireless networks use WPA2-Personal authentication with AES encryption.

| Security Parameter | Configuration |
|---|---|
| Authentication | WPA2-Personal |
| Encryption | AES |
| STAFF SSID | TB-STAFF |
| GUEST SSID | TB-GUEST |
| STAFF Channel | 6 |
| GUEST Channel | 11 |

The built-in DHCP services on both WRT300N devices were disabled to ensure that wireless clients received their IP configurations from the centralized Cisco 2911 router.

## 🧩 IP Addressing and DHCP

The Cisco 2911 router provides centralized DHCP services through two independent DHCP pools.

| Client | Assigned IP Address | Default Gateway |
|---|---|---|
| STAFF-LAPTOP | 192.168.10.23 | 192.168.10.1 |
| GUEST-LAPTOP | 192.168.20.26 | 192.168.20.1 |

### DHCP Configuration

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

## ⚙️ Configuration Highlights

### 1. Router-on-a-Stick Configuration

The Cisco 2911 router uses 802.1Q subinterfaces to provide routing between VLANs.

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

### 2. VLAN and Switch Configuration

The Cisco 2960 switch was configured with dedicated VLANs for STAFF and GUEST wireless networks.

- VLAN 10: STAFF wireless network.
- VLAN 20: GUEST wireless network.
- Fa0/1: 802.1Q trunk connection to R1.
- Fa0/4: STAFF access port.
- Fa0/5: GUEST access port.

### 3. Wireless Access Point Configuration

Two WRT300N devices were configured with independent SSIDs, wireless channels, and WPA2 security settings.

- WRT-STAFF: TB-STAFF, Channel 6.
- WRT-GUEST: TB-GUEST, Channel 11.

## 🧪 Verification and Testing

The following verification procedures were performed to validate the implementation.

| Verification | Command / Test | Result |
|---|---|---|
| STAFF Gateway | `ping 192.168.10.1` | Successful |
| GUEST Gateway | `ping 192.168.20.1` | Successful |
| Inter-VLAN Connectivity | `ping 192.168.20.26` | Successful |
| VLAN Verification | `show vlan brief` | Verified |
| Trunk Verification | `show interfaces trunk` | Verified |
| Router Interfaces | `show ip interface brief` | Verified |
| DHCP Verification | `show ip dhcp pool` | Verified |

### Connectivity Results

- STAFF-LAPTOP successfully obtained its IP address through DHCP.
- GUEST-LAPTOP successfully obtained its IP address through DHCP.
- Both wireless clients successfully communicated with their respective default gateways.
- STAFF-LAPTOP successfully communicated with GUEST-LAPTOP across VLANs.
- All reported ping tests completed with zero packet loss.

## 📸 Screenshots and Evidence

The following screenshots provide visual evidence of the network topology, wireless configurations, VLAN implementation, DHCP services, and connectivity verification.

Click any screenshot to view its full-size version.

| No. | Screenshot & Preview | Description |
|---|---|---|
| 01 | [![Topology](Screenshots\Wireless-Topology.jpg)](screenshots/Wireless-Topology.jpg) | Complete network topology |
| 02 | [![STAFF IP](screenshots/STAFF-Laptop-IP.jpg)](screenshots/STAFF-Laptop-IP.jpg) | STAFF IP configuration |
| 03 | [![GUEST IP](screenshots/GUEST-Laptop-IP.jpg)](screenshots/GUEST-Laptop-IP.jpg) | GUEST IP configuration |
| 04 | [![STAFF Wireless](screenshots/WRT-STAFF-Wireless-Settings.jpg)](screenshots/WRT-STAFF-Wireless-Settings.jpg) | STAFF SSID and channel |
| 05 | [![STAFF Security](screenshots/WRT-STAFF-Wireless-Security.jpg)](screenshots/WRT-STAFF-Wireless-Security.jpg) | STAFF WPA2 security |
| 06 | [![GUEST Wireless](screenshots/WRT-GUEST-Wireless-Settings.jpg)](screenshots/WRT-GUEST-Wireless-Settings.jpg) | GUEST SSID and channel |
| 07 | [![GUEST Security](screenshots/WRT-GUEST-Wireless-Security.jpg)](screenshots/WRT-GUEST-Wireless-Security.jpg) | GUEST WPA2 security |
| 08 | [![VLAN](screenshots/SW1-VLAN-Verification.jpg)](screenshots/SW1-VLAN-Verification.jpg) | VLAN configuration |
| 09 | [![Trunk](screenshots/SW1-Trunk-Verification.jpg)](screenshots/SW1-Trunk-Verification.jpg) | Trunk configuration |
| 10 | [![Router](screenshots/R1-Interface-Verification.jpg)](screenshots/R1-Interface-Verification.jpg) | Router interface status |
| 11 | [![DHCP](screenshots/R1-DHCP-Verification.jpg)](screenshots/R1-DHCP-Verification.jpg) | DHCP pool verification |
| 12 | [![GUEST Ping](screenshots/GUEST-Gateway-Ping.jpg)](screenshots/GUEST-Gateway-Ping.jpg) | GUEST gateway connectivity |
| 13 | [![STAFF Ping](screenshots/STAFF-Gateway-Ping.jpg)](screenshots/STAFF-Gateway-Ping.jpg) | STAFF gateway connectivity |
| 14 | [![Inter-VLAN](screenshots/Inter-VLAN-Client-Ping.jpg)](screenshots/Inter-VLAN-Client-Ping.jpg) | Inter-VLAN connectivity |

**Evidence:** All screenshots are available in the [`screenshots/`](screenshots/) directory.


## 📥 Project Downloads

Download the original Packet Tracer implementation and its accompanying technical documentation below.

### 1. Cisco Packet Tracer Project

**File:** `Week5-Task14.pkt`

Contains the complete wireless network topology, device configurations, VLAN assignments, DHCP implementation, and routing configuration.

**[⬇️ Download Packet Tracer Project](Week5-Task14.pkt)**

### 2. Technical Project Report

**File:** `TechBiz_Week5_Task14_Report.pdf`

Contains the detailed technical documentation, network design, configuration procedures, verification results, and implementation evidence.

**[📄 Download Technical Report (DOCX)](docs/TechBiz_Week5_Task14_Report.pdf)**

### 3. Screenshots and Evidence

**Directory:** `screenshots/`

Contains topology, wireless configuration, IP addressing, VLAN verification, DHCP verification, and connectivity screenshots.

**[📂 Browse Screenshots](screenshots/)**

> Note: The download links work after the corresponding files and screenshots are uploaded to the repository using the specified filenames and folder structure.

## 🚀 Future Improvements

Although both wireless networks are assigned to separate VLANs, inter-VLAN communication is currently permitted.

Potential security and infrastructure improvements include:

- Implementing Access Control Lists (ACLs) to restrict unauthorized communication between STAFF and GUEST VLANs.
- Enforcing guest network isolation.
- Deploying a Wireless LAN Controller (WLC) for centralized access-point management.
- Integrating network monitoring and security logging.
- Implementing additional wireless security policies.

## 📝 Conclusion

The project successfully demonstrated the implementation of two separately named and secured wireless networks using Cisco Packet Tracer.

Both WLANs were integrated into dedicated VLANs with centralized DHCP services and Router-on-a-Stick inter-VLAN routing.

Successful connectivity tests confirmed that both wireless clients obtained their IP configurations, reached their respective gateways, and communicated across VLANs.

This practical exercise strengthened hands-on understanding of wireless networking, WPA2 security, VLAN segmentation, DHCP, 802.1Q trunking, and inter-VLAN routing.

## 👨‍💻 Author

**Tahir Mehdi**

CCNA Certified | ADP Computer Science Student | Networking & Cybersecurity Enthusiast

- **GitHub:** [tahirmehdi001-cyberexpert](https://github.com/tahirmehdi001-cyberexpert)
- **LinkedIn:** [tahirmehdi18](https://www.linkedin.com/in/tahirmehdi18/)
- **TryHackMe:** [tahirmehdi001](https://tryhackme.com/p/tahirmehdi001)

---

<p align="center">
  <strong>TechBiz Security – CCNA Internship Program</strong><br>
  Week 5 | Task 14 – Wireless Networking
  <br><br>
  <em>Wireless Networking • WPA2 Security • VLAN Segmentation • DHCP • Inter-VLAN Routing</em>
</p>