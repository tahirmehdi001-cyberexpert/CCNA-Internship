# Week 4 – Task 10 | DHCP, DNS & NAT/PAT

<p align="center">
  <img src="https://img.shields.io/badge/Cisco-Packet%20Tracer-blue?logo=cisco" />
  <img src="https://img.shields.io/badge/Networking-IP%20Services-teal" />
  <img src="https://img.shields.io/badge/Status-Completed-success" />
  <img src="https://img.shields.io/badge/Score-10%2F10-brightgreen" />
</p>

<p align="center">
  <b>CCNA Networking Internship · TechBiz Academy</b>
</p>

---

## Project Overview

This project demonstrates the configuration and verification of essential IP services in a simulated enterprise network using **Cisco Packet Tracer**.

The practical implementation covers centralized DHCP services, DHCP Relay, DNS configuration, and Network Address Translation (NAT/PAT) to enable communication between multiple network subnets.


- **[View Report (PDF)](docs/Week_4_Task_10_DHCP_DNS_NAT_PAT_Report.pdf)** – Open the complete 10-page practical report.
- **[Download Report (PDF)](docs/Week_4_Task_10_DHCP_DNS_NAT_PAT_Report.pdf)** – Download the documentation.
- **[Download Packet Tracer Lab (.pkt)](Task 10/Task_10.pkt)** – Download the original network simulation file.

## Network Topology

The following topology represents the simulated enterprise network, including the main office, ISP, remote network, centralized DHCP/DNS server, and client LANs.

<!-- Replace the image path below with your actual topology screenshot -->

<p align="center">
  <img src="Screenshots/network_topology.png.jpg" alt="Enterprise Network Topology" width="100%" />
</p>

<p align="center">
  <i>Figure 1: Cisco Packet Tracer – Enterprise Network Topology</i>
</p>

> **Screenshot:** Upload your topology screenshot to the `screenshots` folder using the filename `network-topology.png`.

## Technologies & Services

| Technology | Implementation |
|---|---|
| DHCP | Centralized Server-Based DHCP |
| DHCP Relay | IP Helper Address |
| DNS | DNS Service & A Records |
| NAT | Network Address Translation |
| PAT | NAT Overload |
| Routing | Static Routing |
| Simulation | Cisco Packet Tracer |

## Network Addressing

| Network | Subnet | Default Gateway |
|---|---|---|
| LAN-A | 192.168.10.0/24 | 192.168.10.1 |
| LAN-B | 192.168.20.0/24 | 192.168.20.1 |
| Server Network | 192.168.30.0/24 | 192.168.30.1 |
| Remote LAN | 192.168.40.0/24 | 192.168.40.1 |

**Centralized DHCP/DNS Server:** `192.168.30.10`

## Practical Implementations

### 1. Centralized DHCP Configuration

Configured a centralized DHCP server on Server-PT with three DHCP pools:

- LAN10 – `192.168.10.0/24`
- LAN20 – `192.168.20.0/24`
- LAN30 – `192.168.30.0/24`

Each pool was configured with its respective default gateway, DNS server, starting IP address, and maximum number of users.

### 2. DHCP Relay Configuration

Configured DHCP Relay on router interfaces using:

```cisco
interface gigabitEthernet 0/0
 ip helper-address 192.168.30.10

interface gigabitEthernet 0/1
 ip helper-address 192.168.30.10
```

This enables DHCP requests from different subnets to reach the centralized DHCP server.

### 3. DNS Configuration

Enabled DNS services on Server-PT and configured an A record:

| Hostname | Record Type | IP Address |
|---|---|---|
| web.lab.local | A | 192.168.30.10 |

### 4. NAT/PAT Configuration

Implemented PAT (NAT Overload) on the main router to allow multiple internal devices to share a single WAN interface IP address.

```cisco
access-list 1 permit 192.168.10.0 0.0.0.255
access-list 1 permit 192.168.20.0 0.0.0.255
access-list 1 permit 192.168.30.0 0.0.0.255

interface serial 0/0/0
 ip nat outside

ip nat inside source list 1 interface serial 0/0/0 overload

ip route 0.0.0.0 0.0.0.0 10.0.12.2
```

### 5. NAT Verification

Used Cisco IOS commands to verify NAT/PAT operation:

```cisco
show ip nat translations
show ip nat statistics
show access-lists 1
```

Verified that multiple internal clients shared the WAN IP address `10.0.12.1` using different ICMP identifiers.

## Verification Results

- Successfully configured centralized DHCP services.
- Verified automatic IP address assignment.
- Successfully implemented DHCP Relay.
- Configured DNS service and A records.
- Implemented NAT Overload (PAT).
- Verified connectivity between internal and remote network devices.
- Examined NAT translation entries and statistics.

## Project Resources

<p align="center">
  <a href="docs\Week_4_Task_10_DHCP_DNS_NAT_PAT_Report.pdf">
    <img src="https://img.shields.io/badge/View-Practical%20Report-blue?style=for-the-badge&logo=adobeacrobatreader" />
  </a>
  <a href="Task 10/Task_10.pkt">
    <img src="https://img.shields.io/badge/Download-Packet%20Tracer%20Lab-green?style=for-the-badge&logo=cisco" />
  </a>
</p>


## Repository Structure

```text
Task10
│
├── README.md
├── docs
      └──Week_4_Task_10_DHCP_DNS_NAT_PAT_Report.pdf
├── Task_10.pkt
│
└── screenshots/
    └── network_topology.png
```

## Internship Information

| Detail | Information |
|---|---|
| Organization | TechBiz Academy |
| Program | CCNA Networking Internship |
| Intern | Tahir Mehdi |
| Student ID | TBS-2026-2582 |
| Task | Week 4 – Task 10 |
| Submission Date | 02 December 2026 |
| Quality Points | 10/10 |

---

<p align="center">
  <b>Learn. Configure. Verify. Repeat.</b>
  <br/>
  <i>Practical Networking | Continuous Learning</i>
</p>