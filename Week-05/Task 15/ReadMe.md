# 🚀 Week 5 | Task 15 — Automation and Programmability

\<p align="center">
&#x20; \<img src="[https://img.shields.io/badge/TechBiz%20Academy-Networking%20Internship-0078D4?style=for-the-badge](https://img.shields.io/badge/TechBiz%20Academy-Networking%20Internship-0078D4?style=for-the-badge)" alt="TechBiz Academy" />
&#x20; \<img src="[https://img.shields.io/badge/Week-05-blue?style=for-the-badge](https://img.shields.io/badge/Week-05-blue?style=for-the-badge)" alt="Week 05" />
&#x20; \<img src="[https://img.shields.io/badge/Task-15-informational?style=for-the-badge](https://img.shields.io/badge/Task-15-informational?style=for-the-badge)" alt="Task 15" />
&#x20; \<img src="[https://img.shields.io/badge/Score-10%2F10-success?style=for-the-badge](https://img.shields.io/badge/Score-10%2F10-success?style=for-the-badge)" alt="Score 10/10" />
\</p>

\<p align="center">
&#x20; \<b>REST APIs • JSON • Python • Ansible • Network Automation\</b>
\</p>

---

## 📌 Project Overview

This project was completed as part of the **TechBiz Academy – CCNA Networking Internship (Week 5, Task 15)**.

The objective was to explore modern network automation and programmability concepts by working with REST APIs, JSON configuration data, Python scripting, and Ansible.

The practical implementation included:

- Designing a three-router network topology in Cisco Packet Tracer.
- Configuring static routing between three LAN networks.
- Verifying end-to-end connectivity using ICMP.
- Creating structured JSON configuration payloads for three routers.
- Developing a Python script using the Requests library to submit JSON data through HTTP POST requests.
- Preparing an Ansible playbook and inventory to demonstrate automation concepts.

**Task Result: 10/10**

## 🎯 Project Objectives

- Understand Traditional, Controller-Based, and Intent-Based Networking.
- Explore JSON as a structured configuration data format.
- Understand REST API communication and HTTP methods.
- Submit JSON payloads to a REST API testing endpoint.
- Develop a Python automation script to process multiple router configuration files.
- Understand Ansible playbooks, inventory files, and YAML syntax.
- Build and verify a multi-router network using Cisco Packet Tracer.

## 🖥️ Network Topology & Lab Architecture

The network lab was designed in **Cisco Packet Tracer** using three interconnected routers to establish communication between separate LAN networks.

### Network Components

| Component                | Quantity |
| ------------------------ | -------: |
| Cisco 2911 Routers       |        3 |
| Cisco 2960 Switches      |        3 |
| End Devices (PCs)        |        3 |
| Serial WAN Connections   |        2 |
| Ethernet LAN Connections |        3 |

### Network Topology Screenshot

**Screenshot:** `Automation-Topology.jpg`

\<p align="center">   \<img src="./Screenshots/Automation-Topology.jpg" alt="Week 5 Task 15 - Three Router Network Automation Topology" width="100%" /> \</p>

\<p align="center">   \<i>Figure 1: Three-router network topology implemented in Cisco Packet Tracer, illustrating interconnected LAN networks and serial WAN links.\</i> \</p>

> **Screenshot placement:** Upload your Packet Tracer topology screenshot to the `Screenshots` folder using the exact filename `Automation-Topology.jpg`.

### LAN Addressing Scheme

| Device | Interface | IP Address   | Subnet |
| ------ | --------- | ------------ | ------ |
| R1     | G0/0      | 192.168.10.1 | /24    |
| R2     | G0/0      | 192.168.20.1 | /24    |
| R3     | G0/0      | 192.168.30.1 | /24    |

### WAN Addressing Scheme

| Connection | Interface | IP Address   |
| ---------- | --------- | ------------ |
| R1 – R2    | R1 S0/0/0 | 10.0.12.1/30 |
| R1 – R2    | R2 S0/0/0 | 10.0.12.2/30 |
| R2 – R3    | R2 S0/0/1 | 10.0.23.1/30 |
| R2 – R3    | R3 S0/0/1 | 10.0.23.2/30 |

## ⚙️ Technologies & Tools

| Technology          | Purpose                                   |
| ------------------- | ----------------------------------------- |
| Cisco Packet Tracer | Network topology design and routing       |
| REST API            | HTTP-based communication                  |
| JSON                | Structured configuration data             |
| Python 3.12.3       | Automation scripting                      |
| Requests Library    | HTTP POST requests                        |
| Postman             | API request and response testing          |
| Ansible             | YAML-based automation concepts            |
| Git & GitHub        | Version control and project documentation |

## 📂 Project Files & Downloads

All source files, configurations, and practical documentation are organized within this repository.

### 1. Python Automation Script

**`rest_api_test.py`**

A Python script that reads three JSON configuration files and submits their contents to the HTTPBin REST API testing endpoint using HTTP POST requests.

[⬇️ Download Python Automation Script](./rest_api_test.py)

### 2. JSON Router Configuration Files

| Configuration File | Description                     | Download                        |
| ------------------ | ------------------------------- | ------------------------------- |
| R1_Config.json     | Router R1 configuration payload | [⬇️ Download](./R1_Config.json) |
| R2_Config.json     | Router R2 configuration payload | [⬇️ Download](./R2_Config.json) |
| R3_Config.json     | Router R3 configuration payload | [⬇️ Download](./R3_Config.json) |

### 3. Ansible Playbook

**`network_automation.yaml`**

A sample YAML playbook demonstrating inventory-based host management and Ansible task structure.

[⬇️ Download Ansible Playbook](./network_automation.yaml)

### 4. Cisco Packet Tracer Project

**`Automation-Topology.pkt`**

The original Cisco Packet Tracer project containing the three-router topology and static routing configuration.

[⬇️ Download Packet Tracer Project](./Automation-Topology.pkt)

### 5. Practical Documentation

**`TechBiz_Week5_Task15_Automation_Report.pdf`**

The complete practical report documents the implementation, configuration, testing, and learning outcomes.

**Report Contents:**

- Networking approaches and comparison.
- JSON configuration payloads.
- REST API request and response demonstration.
- Python automation script and execution output.
- Ansible playbook and inventory explanation.
- Packet Tracer topology and CLI verification.
- Conclusion and learning outcomes.

[⬇️ Download Complete PDF Report](./TechBiz_Week5_Task15_Automation_Report.pdf)

## 🔌 REST API Implementation

The public **HTTPBin** testing service was used to demonstrate REST API communication.

**API Endpoint**

```http
POST https://httpbin.org/post
```

**Request Header**

```http
Content-Type: application/json
```

The Python script processed three router configuration files and submitted their JSON payloads through HTTP POST requests.

HTTPBin echoed the submitted JSON data in its responses, allowing the request and response process to be verified.

\<details>
\<summary>\<b>View Sample JSON Configuration — Router R1\</b>\</summary>

```json
{
  "hostname": "R1",
  "interface": "GigabitEthernet0/0",
  "ip_address": "192.168.10.1",
  "subnet_mask": "255.255.255.0",
  "description": "LAN 1"
}
```

\</details>

## 🐍 Python Automation Results

The automation script was successfully executed using **Python 3.12.3** and the Requests library.

### API Execution Summary

| Router | HTTP Status | Result                   |
| ------ | ----------: | ------------------------ |
| R1     |      200 OK | JSON echoed successfully |
| R2     |      200 OK | JSON echoed successfully |
| R3     |      200 OK | JSON echoed successfully |

**Execution Outcome:** All three HTTP POST requests returned `HTTP 200 OK`, confirming successful transmission and reception of the submitted JSON payloads.

> **Technical Note:** HTTPBin is a public API testing service, not a Cisco network device. This demonstration verified JSON data transmission through REST APIs; it did not directly configure the Packet Tracer routers.

## 🌐 Packet Tracer Network Verification

Static routing was configured across all three routers to enable communication between the separate LAN networks.

End-to-end connectivity was verified using ICMP ping tests between PCs.

### Connectivity Test Results

| Connectivity Test | Packets Sent | Received | Packet Loss |
| ----------------- | -----------: | -------: | ----------: |
| PC0 → PC2         |            4 |        4 |          0% |
| PC1 → PC2         |            4 |        4 |          0% |
| PC1 → PC0         |            4 |        4 |          0% |

\<p align="center">
&#x20; \<img src="[https://img.shields.io/badge/Connectivity-Verified-success?style=for-the-badge](https://img.shields.io/badge/Connectivity-Verified-success?style=for-the-badge)" alt="Connectivity Verified" />
&#x20; \<img src="[https://img.shields.io/badge/Packet%20Loss-0%25-brightgreen?style=for-the-badge](https://img.shields.io/badge/Packet%20Loss-0%25-brightgreen?style=for-the-badge)" alt="Zero Packet Loss" />
\</p>

**Verification Result:** All three connectivity tests completed successfully with zero packet loss.

## 🤖 Ansible Automation

A sample Ansible YAML playbook and inventory file were created to explore infrastructure automation concepts.

The implementation demonstrated:

- YAML-based playbook structure.
- Inventory groups and host variables.
- Ansible task definitions.
- Repeatable automation workflow concepts.

**Execution Note:** The playbook was prepared as a demonstration and was not executed against the Packet Tracer routers. Its debug task displays an informational message rather than applying actual network device configurations.

## 📚 Key Learning Outcomes

Through this practical assignment, I gained experience in:

- Understanding Traditional, Controller-Based, and Intent-Based Networking.
- Creating structured JSON configuration files.
- Exploring REST API communication using HTTP POST.
- Developing Python scripts to process multiple configuration files.
- Using the Requests library for API communication.
- Understanding Ansible inventory and YAML playbook structure.
- Configuring static routing across multiple routers.
- Verifying end-to-end network connectivity.
- Understanding how programmability and automation simplify repetitive network administration tasks.

## 🏆 Task Achievement

\<p align="center">
&#x20; \<img src="[https://img.shields.io/badge/Task%20Result-10%2F10-brightgreen?style=for-the-badge](https://img.shields.io/badge/Task%20Result-10%2F10-brightgreen?style=for-the-badge)" alt="Task Result 10/10" />
\</p>

\<p align="center">
&#x20; \<b>10/10 — Fantastic Work!\</b>
\</p>

Successfully completed Week 5, Task 15, demonstrating practical understanding of REST APIs, JSON, Python scripting, Ansible fundamentals, and network automation concepts.

## 👨‍💻 Internship Information

| Detail         | Information                    |
| -------------- | ------------------------------ |
| Organization   | TechBiz Academy                |
| Internship     | CCNA Networking Internship     |
| Intern         | Tahir Mehdi                    |
| Student ID     | TBS-2026-2582                  |
| Week           | Week 5                         |
| Task           | Task 15                        |
| Task Title     | Automation and Programmability |
| Grading Result | 10/10                          |

---

\<p align="center">
&#x20; \<b>Learning • Practicing • Building • Automating\</b>
&#x20; \<br/>
&#x20; \<i>Documenting my journey in Networking and Cybersecurity.\</i>
\</p>

\<p align="center">
&#x20; \<a href="[https://github.com/tahirmehdi001-cyberexpert](https://github.com/tahirmehdi001-cyberexpert)">GitHub Profile\</a> •
&#x20; \<a href="[https://www.linkedin.com/in/tahirmehdi18/](https://www.linkedin.com/in/tahirmehdi18/)">LinkedIn\</a> •
&#x20; \<a href="[https://tryhackme.com/p/tahirmehdi001](https://tryhackme.com/p/tahirmehdi001)">TryHackMe\</a>
\</p>
