# Week 03 — Task 09
## Inter-VLAN Routing & First-Hop Redundancy

## 📌 Overview
This task covers Inter-VLAN Routing and First-Hop Redundancy using Router-on-a-Stick, Layer 3 Switches, and HSRP.

## 🎯 Objectives
- Configure VLANs and trunk links.
- Implement Inter-VLAN Routing.
- Configure Router-on-a-Stick.
- Configure Layer 3 Switch SVIs.
- Implement HSRP First-Hop Redundancy.
- Verify connectivity and redundancy.

## 🗺️ Network Topology

### Topology 1 — Router-on-a-Stick
<!-- Add topology screenshot here -->

![Router-on-a-Stick Topology](Screenshots\Router_on_a_Stick_Topology.jpg)

### Topology 2 — Layer 3 Switching & HSRP
<!-- Add topology screenshot here -->

![Layer 3 Switching and HSRP Topology](Screenshots\HSRP_Topology.jpg)

---

## 🧪 Lab Configurations

### 1. Router-on-a-Stick
- VLAN configuration
- Trunk configuration
- Router subinterfaces
- 802.1Q encapsulation
- Inter-VLAN connectivity

### 2. Layer 3 Switching
- VLAN creation
- SVI configuration
- IP routing
- Inter-VLAN routing

### 3. First-Hop Redundancy — HSRP
- HSRP configuration
- Active and Standby routers/switches
- Virtual Gateway IP
- Priority configuration
- Preemption

---

## 📥 Download Lab Files

| Lab | Download |
|---|---|
| Router-on-a-Stick (.pkt) | [Download Packet Tracer File](Week-03/Task 9/files/Week3_Task9_Router_on_a_Stick.pkt) |
| Layer 3 Switching + HSRP (.pkt) | [Download Packet Tracer File](Week-03/Task 9/files/Week3_Task9_Layer3_SVI_HSRP.pkt) |
| Task 09 Report (.pdf) | [Download PDF Report](Week-03/Task 9/docs/Week_3_Task_9_Report.pdf) |

---

## 🔍 Verification Commands

```bash
show vlan brief
show interfaces trunk
show ip interface brief
show ip route
show standby brief
show standby
```

Connectivity was verified using ping tests between VLANs and gateway redundancy testing.

---

## 📚 Key Learnings

- VLAN segmentation
- 802.1Q trunking
- Inter-VLAN Routing
- Router-on-a-Stick
- Layer 3 Switching
- SVI configuration
- HSRP
- First-Hop Redundancy
- Network troubleshooting

---

## 📂 Repository Structure

```text
Week-03/
│
├── Task-09/
│   ├── README.md
│   ├── files/
│   │   ├── Router-on-a-Stick.pkt
│   │   └── Layer3-HSRP.pkt
│   ├── docs/
│   │   └── Task-09-Report.pdf
│   └── screenshots/
│       ├── router-on-a-stick-topology.png
│       └── hsrp-topology.png
```

---

**Author:** Tahir Mehdi  
**Program:** CCNA Networking Internship  
**Academy:** TechBiz Academy
