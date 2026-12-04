# 🌐 Week 4 | Task 11 — IPv6 Addressing & Dual-Stack Routing

<p align="center">
  <img src="https://img.shields.io/badge/TechBiz%20Academy-CCNA%20Internship-0D9488?style=for-the-badge" />
  <img src="https://img.shields.io/badge/Week-04-2563EB?style=for-the-badge" />
  <img src="https://img.shields.io/badge/Task-11-7C3AED?style=for-the-badge" />
  <img src="https://img.shields.io/badge/Status-Completed-16A34A?style=for-the-badge" />
</p>

<p align="center">
  <b>Implementing IPv6 Addressing, SLAAC & Dual-Stack Routing using Cisco Packet Tracer.</b>
</p>

---

## 📌 Project Overview

This project demonstrates the implementation of **IPv6 Addressing and Dual-Stack Routing** in a multi-router network environment using Cisco Packet Tracer.

As part of my TechBiz Academy CCNA Networking Internship, I configured IPv6 addressing alongside the existing IPv4 infrastructure, implemented IPv6 static routing, enabled SLAAC, and verified end-to-end connectivity across three different LAN networks.

The primary objective was to understand how IPv4 and IPv6 coexist on the same network infrastructure.

## 🗺️ Network Topology

<p align="center">
  <img src="./assets/ipv6-dual-stack-topology.png" alt="IPv6 Dual-Stack Network Topology" width="100%" />
</p>

<p align="center">
  <b>Figure 1 — IPv6 Addressing & Dual-Stack Network Topology</b>
</p>

### Network Components

| Component | Details |
|---|---|
| Routers | 3 × Cisco 2911 |
| Switches | 3 × Cisco 2960 |
| End Devices | 6 × PCs |
| LAN Networks | LAN-A, LAN-B, LAN-C |
| WAN Links | 2 Point-to-Point Links |
| Simulation Tool | Cisco Packet Tracer |

### Router Architecture

- **R1-MAIN:** Gateway for LAN-A
- **R2-TRANSIT:** Gateway for LAN-B and transit router
- **R3-REMOTE:** Gateway for LAN-C

---

## 🔢 IPv6 Addressing Plan

| Network | IPv4 Network | IPv6 Prefix |
|---|---|---|
| LAN-A | `192.168.10.0/24` | `2001:DB8:11:10::/64` |
| LAN-B | `192.168.20.0/24` | `2001:DB8:11:20::/64` |
| LAN-C | `192.168.30.0/24` | `2001:DB8:11:30::/64` |
| R1 ↔ R2 | WAN | `2001:DB8:11:12::/64` |
| R2 ↔ R3 | WAN | `2001:DB8:11:23::/64` |

---

## ⚙️ Key Implementations

### 1. IPv6 Routing Configuration

Enabled IPv6 packet forwarding on all three routers.

```bash
ipv6 unicast-routing
```

### 2. IPv6 Interface Addressing

Configured IPv6 global unicast addresses on LAN and WAN interfaces.

```bash
interface gigabitEthernet0/0
ipv6 address 2001:DB8:11:10::1/64
no shutdown
```

### 3. Modified EUI-64

Calculated a 64-bit Interface Identifier from a 48-bit MAC address by inserting `FFFE` and inverting the Universal/Local bit.

### 4. SLAAC Configuration

Implemented Stateless Address Autoconfiguration (SLAAC), allowing PCs to automatically obtain IPv6 addresses through Router Advertisement messages.

### 5. Dual-Stack Implementation

Maintained the existing IPv4 configuration while introducing IPv6 addressing and routing on the same network infrastructure.

### 6. Static Routing

Configured IPv4 and IPv6 static routes to establish communication between LAN-A, LAN-B, and LAN-C.

---

## 🧪 Connectivity Verification

Connectivity was tested between different LAN networks using both IPv4 and IPv6.

| Test | Source → Destination | Protocol | Result |
|---|---|---|---|
| 01 | LAN-A → LAN-B | IPv4 | ✅ PASS |
| 02 | LAN-A → LAN-B | IPv6 | ✅ PASS |
| 03 | LAN-C → LAN-A | IPv6 | ✅ PASS |
| 04 | LAN-C → LAN-B | IPv6 | ✅ PASS |

### Ping Test Results

| Protocol | Packet Loss |
|---|---:|
| IPv4 | 0% |
| IPv6 | 0% |

**Result:** Successful end-to-end connectivity was verified between the tested networks.

---

## 🔍 Verification Commands

```bash
show ipv6 interface brief
show ipv6 interface
show ipv6 route
show ip interface brief
show running-config | section ipv6
```

Connectivity testing:

```bash
ping <IPv4-address>
ping <IPv6-address>
```

---

## 📂 Project Files & Downloads

All practical documentation and lab files are organized below.

### 📄 Practical Lab Report

Complete 11-page documentation containing the addressing plan, topology, router configurations, EUI-64 calculation, SLAAC verification, connectivity tests, screenshots, and troubleshooting.

<p align="center">
  <a href="./TechBiz_Week4_Task11_IPv6_Report_.pdf">
    <img src="https://img.shields.io/badge/VIEW%20PDF%20REPORT-DC2626?style=for-the-badge&logo=adobeacrobatreader&logoColor=white" />
  </a>
  <a href="./TechBiz_Week4_Task11_IPv6_Report_.pdf" download>
    <img src="https://img.shields.io/badge/DOWNLOAD%20PDF-2563EB?style=for-the-badge&logo=googledrive&logoColor=white" />
  </a>
</p>

### 🖥️ Cisco Packet Tracer Lab

Download the original Packet Tracer project to explore the network topology, router configurations, IPv6 addressing, and connectivity.

<p align="center">
  <a href="./IPv6-Dual-Stack.pkt">
    <img src="https://img.shields.io/badge/DOWNLOAD%20PACKET%20TRACER%20FILE-0D9488?style=for-the-badge&logo=cisco&logoColor=white" />
  </a>
</p>

---

## 🧠 Skills & Knowledge Gained

- IPv6 Addressing and Subnetting
- Modified EUI-64 Calculation
- SLAAC Implementation
- IPv4 and IPv6 Dual-Stack Networking
- IPv6 Static Routing
- Cisco IOS Router Configuration
- ICMPv4 and ICMPv6 Testing
- Network Troubleshooting
- Cisco Packet Tracer Simulation

---

## 👨‍💻 Author

**Tahir Mehdi**

CCNA Certified | ADP Computer Science Student | Networking & Cybersecurity Enthusiast

| Profile | Link |
|---|---|
| GitHub | [tahirmehdi001-cyberexpert](https://github.com/tahirmehdi001-cyberexpert) |
| LinkedIn | [Tahir Mehdi](https://www.linkedin.com/in/tahirmehdi18/) |
| TryHackMe | [tahirmehdi001](https://tryhackme.com/p/tahirmehdi001) |

**Organization:** TechBiz Academy  
**Program:** CCNA Networking Internship  
**Student ID:** TBS-2026-2582  
**Submission:** December 5, 2026

---

<p align="center">
  <b>TECHBIZ ACADEMY | CCNA NETWORKING INTERNSHIP</b>
  <br/>
  <i>Learning • Configuring • Testing • Building Real-World Networking Skills</i>
</p>

<p align="center">
  ⭐ If you find this project useful, consider giving this repository a star!
</p>