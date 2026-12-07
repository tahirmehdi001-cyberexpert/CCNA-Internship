# 🔐 Week 4 – Task 12: Access Control Lists (ACLs)

<p align="center">
  <img src="https://img.shields.io/badge/TechBiz%20Academy-CCNA%20Internship-0077B5?style=for-the-badge" />
  <img src="https://img.shields.io/badge/Week-04-blue?style=for-the-badge" />
  <img src="https://img.shields.io/badge/Task-12-orange?style=for-the-badge" />
  <img src="https://img.shields.io/badge/Status-Completed-success?style=for-the-badge" />
</p>

<p align="center">
  <b>Practical Implementation of Cisco Standard and Extended Access Control Lists</b>
</p>

---

## 📌 Project Overview

This project demonstrates the configuration, implementation, and verification of Cisco Access Control Lists (ACLs) using **Cisco Packet Tracer**.

The lab focuses on controlling network traffic through Standard and Named Extended ACLs, restricting unauthorized access, and permitting only selected network services.

**Internship Details**

| Field | Information |
|---|---|
| Organization | TechBiz Academy |
| Program | CCNA Networking Internship |
| Intern Name | Tahir Mehdi |
| Student ID | TBS-2026-2582 |
| Week | Week 4 |
| Task | Task 12 |
| Topic | Access Control Lists (ACLs) |
| Submission Date | December 7, 2026 |
| Evaluation | 10/10 |

## 🖥️ Lab Topology

The topology consists of one Cisco 2911 router, three Cisco 2960 switches, six PCs, and one server distributed across three different network segments.

### Topology Diagram

<!-- Replace the placeholder below with your actual Packet Tracer topology screenshot -->

<p align="center">
  <img src="Screenshots/Topology.jpg" alt="Week 4 Task 12 ACL Network Topology" width="90%" />
</p>

<p align="center">
  <i>Figure 1: Cisco Packet Tracer Network Topology – Standard and Extended ACL Implementation</i>
</p>

## 🌐 Network Addressing Scheme

| Network / Device | IPv4 Address | Purpose |
|---|---|---|
| LAN A | 192.168.10.0/24 | HTTP, HTTPS and DNS permitted |
| LAN B | 192.168.20.0/24 | Restricted network |
| Server LAN C | 192.168.30.0/24 | Server network |
| Main_Router G0/0 | 192.168.10.1 | LAN A Gateway |
| Main_Router G0/1 | 192.168.20.1 | LAN B Gateway |
| Main_Router G0/2 | 192.168.30.1 | Server LAN Gateway |
| Server2 | 192.168.30.10 | HTTP, HTTPS and DNS |

## ⚙️ ACL Configuration

### 1. Standard ACL 10 – Restrict LAN B

**Objective:** Deny traffic originating from LAN B (`192.168.20.0/24`) from reaching the Server LAN.

```cisco
access-list 10 deny 192.168.20.0 0.0.0.255
access-list 10 permit any

interface gigabitEthernet 0/2
 ip access-group 10 out
```

**Implementation:**
- Blocks the LAN B source network.
- Permits traffic from other source networks.
- Applied outbound on GigabitEthernet0/2.

### 2. Named Extended ACL – SERVER-SERVICES

**Objective:** Allow LAN A to access Server2 using only HTTP, HTTPS, and DNS services.

```cisco
ip access-list extended SERVER-SERVICES
 permit tcp 192.168.10.0 0.0.0.255 host 192.168.30.10 eq 80
 permit tcp 192.168.10.0 0.0.0.255 host 192.168.30.10 eq 443
 permit udp 192.168.10.0 0.0.0.255 host 192.168.30.10 eq 53
 permit tcp 192.168.10.0 0.0.0.255 host 192.168.30.10 eq 53
 deny ip any any

interface gigabitEthernet 0/0
 ip access-group SERVER-SERVICES in
```

**Implementation:**
- Permits HTTP – TCP Port 80.
- Permits HTTPS – TCP Port 443.
- Permits DNS – UDP Port 53.
- Permits DNS – TCP Port 53.
- Blocks all other IP traffic through the final deny rule.
- Applied inbound on GigabitEthernet0/0.

## 🧪 Testing & Verification

The following tests were performed to verify ACL functionality:

| Test | Expected / Observed Result |
|---|---|
| LAN B access to Server2 | Blocked by Standard ACL 10 |
| HTTP – TCP/80 | Successfully permitted |
| HTTPS – TCP/443 | Successfully permitted |
| DNS – UDP/53 | Successfully resolved domain |
| ICMP Ping from LAN A | Blocked by Extended ACL |
| ACL Hit Counters | Verified successfully |

### ACL Verification Commands

```cisco
show access-lists 10
show access-lists SERVER-SERVICES
show ip interface gigabitEthernet 0/0
show ip interface gigabitEthernet 0/2
```

### Actual ACL Hit Counters

**Standard ACL 10**

| ACE | Match Count |
|---|---:|
| Deny LAN B | 8 |
| Permit Any | 17 |

**Extended ACL SERVER-SERVICES**

| ACE | Match Count |
|---|---:|
| HTTP – TCP/80 | 10 |
| HTTPS – TCP/443 | 5 |
| DNS – UDP/53 | 2 |
| DNS – TCP/53 | Not recorded |
| Final Deny IP Any Any | 80 |

## 📂 Project Files

### 📥 Cisco Packet Tracer Lab

Download the complete Packet Tracer project file to explore the topology, router configuration, ACL rules, and network devices.

**[⬇️ Download Packet Tracer File (.pkt)](Week-04_Task12.pkt)**

### 📄 Internship Report – PDF

The complete practical report includes:
- Network topology and addressing plan
- Wildcard mask calculations
- Standard and Extended ACL configurations
- Interface placement justification
- Testing plan and actual results
- ACL hit-counter verification
- Practical screenshots
- Key learning outcomes and conclusion

<p align="center">
  <a href="docs\TechBiz_Week4_Task12_ACL_Report.pdf">
    <img src="https://img.shields.io/badge/VIEW-Full%20PDF%20Report-DC3545?style=for-the-badge&logo=adobeacrobatreader&logoColor=white" />
  </a>
  <a href="docs\TechBiz_Week4_Task12_ACL_Report.pdf">
    <img src="https://img.shields.io/badge/DOWNLOAD-Report%20PDF-198754?style=for-the-badge&logo=adobeacrobatreader&logoColor=white" />
  </a>
</p>

## 🎯 Key Learning Outcomes

- Calculating wildcard masks for ACL configurations.
- Understanding Standard and Extended ACLs.
- Applying ACLs in the correct interface direction.
- Controlling traffic based on source, destination, protocol, and port.
- Understanding ACL processing order and implicit deny.
- Verifying ACL rules using Cisco IOS commands.
- Testing permitted and denied network traffic.
- Analyzing ACL hit counters for traffic verification.

## 🏆 Internship Evaluation

<p align="center">
  <img src="https://img.shields.io/badge/Grade-10%2F10-success?style=for-the-badge&logo=academia" />
</p>

**Grading Feedback:**

> Your comprehensive lab report and clear ACL configurations demonstrate exceptional practical networking mastery.

## 👨‍💻 Author

**Tahir Mehdi**

CCNA Certified | Computer Science Student | Networking & Cybersecurity Enthusiast

- GitHub: [@tahirmehdi001-cyberexpert](https://github.com/tahirmehdi001-cyberexpert)
- LinkedIn: [Tahir Mehdi](https://www.linkedin.com/in/tahirmehdi18/)

---

<p align="center">
  <b>TechBiz Academy | CCNA Networking Internship</b>
  <br />
  <i>Learning • Configuring • Testing • Securing Networks</i>
</p>