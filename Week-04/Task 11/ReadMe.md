# Week 4 – Task 11: IPv6 Addressing & Dual-Stack Routing

## 📌 Overview

This task was completed as part of the **TechBiz Academy – CCNA Networking Internship**.

The objective was to implement IPv6 addressing and dual-stack routing in an existing IPv4 network using Cisco Packet Tracer.

The lab demonstrates how IPv4 and IPv6 can operate simultaneously across multiple LANs and routers.

## 🎯 Learning Objectives

- Understand IPv6 address types (Global Unicast, Link-Local, Unique Local, and Multicast).
- Calculate Modified EUI-64 Interface Identifiers.
- Configure IPv6 addressing on router interfaces.
- Enable IPv6 routing using `ipv6 unicast-routing`.
- Implement SLAAC for automatic IPv6 address configuration.
- Configure IPv4 and IPv6 static routing.
- Verify end-to-end connectivity using IPv4 and IPv6.

## 🌐 Lab Topology

The practical lab consists of:

- 3 Cisco 2911 Routers:
  - R1-MAIN
  - R2-TRANSIT
  - R3-REMOTE
- 3 LAN Networks:
  - LAN-A – 192.168.10.0/24
  - LAN-B – 192.168.20.0/24
  - LAN-C – 192.168.30.0/24
- 3 Switches
- 6 End Devices (PCs)

## 🗺️ IPv6 Addressing Plan

| Network / Link | IPv6 Prefix |
|---|---|
| LAN-A | `2001:DB8:11:10::/64` |
| LAN-B | `2001:DB8:11:20::/64` |
| LAN-C | `2001:DB8:11:30::/64` |
| R1 ↔ R2 | `2001:DB8:11:12::/64` |
| R2 ↔ R3 | `2001:DB8:11:23::/64` |

## 🛠️ Technologies & Concepts

- Cisco Packet Tracer
- IPv6 Addressing
- Dual-Stack Networking
- Modified EUI-64
- SLAAC (Stateless Address Autoconfiguration)
- IPv4 & IPv6 Static Routing
- Router Advertisement (RA)
- ICMPv4 & ICMPv6 Connectivity Testing

## ⚙️ Configuration Highlights

**1. Enable IPv6 Routing**

```bash
ipv6 unicast-routing
```

**2. Configure IPv6 Interface Address**

```bash
interface gigabitEthernet0/0
ipv6 address 2001:DB8:11:10::1/64
no shutdown
```

**3. Configure IPv6 Static Routing**

```bash
ipv6 route 2001:DB8:11:20::/64 2001:DB8:11:12::2
```

**4. Configure SLAAC**

End devices were configured using:

`Desktop → IP Configuration → IPv6 Auto Config`

## 🧪 Verification & Testing

The following tests were successfully completed:

| Connectivity Test | Protocol | Result |
|---|---|---|
| LAN-A → LAN-B | IPv4 | ✅ PASS |
| LAN-A → LAN-B | IPv6 | ✅ PASS |
| LAN-C → LAN-A | IPv6 | ✅ PASS |
| LAN-C → LAN-B | IPv6 | ✅ PASS |

**Ping Verification:**
- IPv4 connectivity: 0% packet loss.
- IPv6 connectivity: 0% packet loss.

## 🔍 Verification Commands

```bash
show ipv6 interface brief
show ipv6 interface
show ipv6 route
show ip interface brief
show running-config | section ipv6
ping <IPv6-address>
ping <IPv4-address>
```

## 📚 Skills Gained

- Practical IPv6 network implementation.
- IPv4 and IPv6 coexistence.
- Router interface configuration.
- IPv6 static route configuration.
- Automatic IPv6 host configuration using SLAAC.
- Network troubleshooting and connectivity verification.

## 📄 Lab Report

The complete practical documentation includes:

- Network topology and addressing plan.
- Modified EUI-64 calculation.
- Router configurations (R1, R2, R3).
- SLAAC address verification.
- Dual-stack implementation.
- IPv4 and IPv6 connectivity screenshots.
- Troubleshooting and final results.

📎 **Report:** `TechBiz_Week4_Task11_IPv6_Report_.pdf`

---

## 👨‍💻 Author

**Tahir Mehdi**

CCNA Certified | Computer Science Student | Networking & Cybersecurity Enthusiast

- GitHub: [@tahirmehdi001-cyberexpert](https://github.com/tahirmehdi001-cyberexpert)
- Internship: TechBiz Academy – CCNA Networking Internship
- Student ID: TBS-2026-2582

---

⭐ *Part of my hands-on CCNA Networking Internship journey at TechBiz Academy.*