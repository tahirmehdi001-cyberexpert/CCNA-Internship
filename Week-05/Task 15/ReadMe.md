# 🚀 Week 5 | Task 15 — Automation and Programmability

\<p align="center">
&#x20; \<img src="[https://img.shields.io/badge/TechBiz%20Academy-Networking%20Internship-0078D4?style=for-the-badge](https://img.shields.io/badge/TechBiz%20Academy-Networking%20Internship-0078D4?style=for-the-badge)" />
&#x20; \<img src="[https://img.shields.io/badge/Week-05-blue?style=for-the-badge](https://img.shields.io/badge/Week-05-blue?style=for-the-badge)" />
&#x20; \<img src="[https://img.shields.io/badge/Task-15-informational?style=for-the-badge](https://img.shields.io/badge/Task-15-informational?style=for-the-badge)" />
&#x20; \<img src="[https://img.shields.io/badge/Score-10%2F10-success?style=for-the-badge](https://img.shields.io/badge/Score-10%2F10-success?style=for-the-badge)" />
\</p>

\<p align="center">
&#x20; \<b>REST APIs | JSON | Python | Ansible | Network Automation\</b>
\</p>

---

## 📌 Project Overview

This project was completed as part of the **TechBiz Academy – CCNA Networking Internship, Week 5, Task 15: Automation and Programmability**.

The task focused on understanding modern network automation technologies and exploring how REST APIs, JSON, Python, and Ansible can simplify network management.

The practical work included designing a three-router network topology in Cisco Packet Tracer, configuring static routing, testing end-to-end connectivity, preparing JSON configuration files, sending HTTP POST requests using Python, and creating a sample Ansible playbook.

## 🎯 Objectives

- Understand Traditional, Controller-Based, and Intent-Based Networking.
- Learn how JSON represents network configuration data.
- Explore REST API communication using HTTP methods.
- Send JSON payloads to a public REST API testing endpoint.
- Develop a Python script to process and submit configurations for three routers.
- Understand Ansible playbooks and inventory files.
- Build and verify a multi-router network in Cisco Packet Tracer.

## 🖥️ Network Topology

The practical network lab was designed in Cisco Packet Tracer using:

- 3 × Cisco 2911 Routers
- 3 × Cisco 2960 Switches
- 3 × PCs
- Serial WAN connections between routers
- Ethernet LAN connections between routers and switches

### Network Addressing

| Device | LAN Interface | IP Address      |
| ------ | ------------- | --------------- |
| R1     | G0/0          | 192.168.10.1/24 |
| R2     | G0/0          | 192.168.20.1/24 |
| R3     | G0/0          | 192.168.30.1/24 |

### WAN Addressing

| Connection | Interface | IP Address   |
| ---------- | --------- | ------------ |
| R1 – R2    | R1 S0/0/0 | 10.0.12.1/30 |
| R1 – R2    | R2 S0/0/0 | 10.0.12.2/30 |
| R2 – R3    | R2 S0/0/1 | 10.0.23.1/30 |
| R2 – R3    | R3 S0/0/1 | 10.0.23.2/30 |

### Topology Screenshot



## ⚙️ Technologies and Tools

| Technology          | Purpose                                           |
| ------------------- | ------------------------------------------------- |
| Cisco Packet Tracer | Network topology design and routing configuration |
| JSON                | Structured router configuration data              |
| REST API            | HTTP-based data exchange                          |
| Postman             | API request and response testing                  |
| Python 3.12.3       | Automation scripting                              |
| Requests Library    | Sending HTTP POST requests                        |
| Ansible             | YAML-based automation concepts                    |
| GitHub              | Project documentation and file storage            |

## 📂 Project Files & Downloads

All practical files and documentation are available below.

### 1. Python Automation Script

**`rest_api_test.py`**

Python script that reads three JSON configuration files and sends HTTP POST requests to the HTTPBin testing endpoint.

[⬇️ Download Python Automation Script](./rest_api_test.py)

### 2. JSON Configuration Files

| File           | Description                     | Download                        |
| -------------- | ------------------------------- | ------------------------------- |
| R1_Config.json | Router R1 configuration payload | [⬇️ Download](./R1_Config.json) |
| R2_Config.json | Router R2 configuration payload | [⬇️ Download](./R2_Config.json) |
| R3_Config.json | Router R3 configuration payload | [⬇️ Download](./R3_Config.json) |

### 3. Ansible Playbook

**`network_automation.yaml`**

A sample YAML playbook demonstrating Ansible task structure and inventory-based host management.

[⬇️ Download Ansible Playbook](./network_automation.yaml)

### 4. Cisco Packet Tracer Project

**`Automation-Topology.pkt`**

Download the Packet Tracer project to explore the three-router topology and its static routing configuration.

[⬇️ Download Packet Tracer Project](./Automation-Topology.pkt)

### 5. Practical Learning Report

**`TechBiz_Week5_Task15_Automation_Report.pdf`**

The complete practical report includes:

- Networking approaches and comparison
- Annotated JSON configuration payload
- REST API request and response
- Python automation script and execution output
- Ansible playbook and explanation
- Packet Tracer topology and CLI verification
- Conclusion and learning outcomes

[⬇️ Download Complete PDF Report](./TechBiz_Week5_Task15_Automation_Report.pdf)

## 🔌 REST API Demonstration

The HTTPBin public testing service was used to demonstrate REST API communication.

**Endpoint:**

```http
POST https://httpbin.org/post
```

**Request Content-Type:**

```http
Content-Type: application/json
```

The script submitted the JSON configurations for R1, R2, and R3. HTTPBin echoed the submitted JSON payloads in its responses.

\<details> \<summary>\<b>Sample JSON Payload — R1\</b>\</summary>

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

The Python script was executed successfully using Python 3.12.3 and the Requests library.

| Router | API Status | Result                   |
| ------ | ---------: | ------------------------ |
| R1     |   HTTP 200 | JSON echoed successfully |
| R2     |   HTTP 200 | JSON echoed successfully |
| R3     |   HTTP 200 | JSON echoed successfully |

**Result:** All three POST requests returned HTTP 200 OK, confirming successful transmission and reception of the submitted JSON data by the HTTPBin testing endpoint.

> **Technical Note:** HTTPBin is an API testing service, not a Cisco router. The Python demonstration verified JSON data transmission; it did not configure the actual Packet Tracer routers.

## 🌐 Packet Tracer Verification

Static routing was configured on all three routers to provide communication between the LAN networks.

End-to-end connectivity was tested using ICMP ping commands.

| Test      | Packets Sent | Received | Packet Loss |
| --------- | -----------: | -------: | ----------: |
| PC0 → PC2 |            4 |        4 |          0% |
| PC1 → PC2 |            4 |        4 |          0% |
| PC1 → PC0 |            4 |        4 |          0% |

\<badge>All tested connectivity checks successful\</badge>

## 🤖 Ansible Automation

A sample Ansible YAML playbook and inventory file were prepared to understand:

- YAML-based automation.
- Inventory groups and host variables.
- Task definitions.
- The role of Ansible in repeatable network operations.

The playbook was saved as a demonstration and was not executed against the Packet Tracer routers. Its debug task displays a message rather than applying device configuration.

## 📚 Key Learning Outcomes

- Understood traditional, controller-based, and intent-based networking.
- Learned JSON structure and configuration payloads.
- Practiced REST API communication using HTTP POST.
- Developed a Python script to process multiple router configuration files.
- Explored Ansible playbooks and inventory structure.
- Configured static routing across a three-router topology.
- Verified end-to-end connectivity through successful ping tests.
- Learned how automation can reduce repetitive administrative tasks.

## 🏆 Task Achievement

\<p align="center">
&#x20; \<img src="[https://img.shields.io/badge/Task%20Result-10%2F10-brightgreen?style=for-the-badge](https://img.shields.io/badge/Task%20Result-10%2F10-brightgreen?style=for-the-badge)" />
\</p>

**Grading Result: 10/10 — Fantastic work mastering REST APIs, JSON payloads, Python scripting, and network automation concepts!**

## 👨‍💻 Internship Details

| Detail       | Information                    |
| ------------ | ------------------------------ |
| Organization | TechBiz Academy                |
| Internship   | CCNA Networking Internship     |
| Intern       | Tahir Mehdi                    |
| Student ID   | TBS-2026-2582                  |
| Week         | Week 5                         |
| Task         | Task 15                        |
| Task Title   | Automation and Programmability |
| Result       | 10/10                          |

---

\<p align="center">   \<b>Learning • Practicing • Building • Automating\</b>   \<br />   \<i>Documenting my journey in Networking and Cybersecurity.\</i> \</p>

\<p align="center">   \<a href="[https://github.com/tahirmehdi001-cyberexpert](https://github.com/tahirmehdi001-cyberexpert)">GitHub Profile\</a> •   \<a href="[https://www.linkedin.com/in/tahirmehdi18/](https://www.linkedin.com/in/tahirmehdi18/)">LinkedIn\</a> •   \<a href="[https://tryhackme.com/p/tahirmehdi001](https://tryhackme.com/p/tahirmehdi001)">TryHackMe\</a> \</p>
