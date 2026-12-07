---
layout: post
title: "Building a Kali Linux Development Laboratory!"
date: 2026-12-07
category: "everyday"
tags: [kali-linux, linux, xfce, cybersecurity, plebmachine, development, ventoy, wd-blue-ssd, computer-maintenance]
mode: "everyday"
author: "Otto Brinkmeier"
description: "Repurposing an older dual-core Celeron computer into a Kali Linux XFCE cybersecurity learning and PlebMachine development laboratory."
---

<!-- PLEBVOX:START -->

# 🐉 A New Kali Linux Laboratory for Learning and Development!

Sometimes an interesting computer project begins not with buying new equipment, but with looking at what we already have and finding another useful purpose for it.

On 7 December 2026, I began a new project involving an older dual-core Celeron computer, a spare Western Digital Blue 500GB SATA SSD and Kali Linux.

The objective was not simply to install another operating system. I wanted to create a dedicated environment for learning cybersecurity, exploring Linux, conducting research, developing software and testing PlebMachine on another Linux distribution.

This project also continues our efforts to make better use of existing computer hardware rather than replacing equipment unnecessarily.

<!-- PLEBVOX:END -->

<!-- PLEBVOX:START -->

## 💾 Preparing a Reusable Ventoy Drive!

The first part of the exercise involved preparing a spare Western Digital Blue 500GB SATA SSD.

I successfully installed Ventoy onto the SSD and copied our collection of ISO installation images onto it.

Ventoy provides a convenient way of keeping multiple operating-system installation images on one bootable device. Instead of repeatedly formatting a USB drive and writing a different installation image whenever we want to test another operating system, Ventoy allows us to select the required ISO from its boot menu.

This gives us a reusable installation and recovery resource for future Linux experiments.

The SSD provides considerably more storage capacity than a conventional small USB flash drive, making it practical to keep several installation images together.

This work follows our earlier preparation of WD Blue drives for data handling. The related article, [Preparing Two WD Blue SSDs for Data Transfer!](https://plebware.github.io/everyday/housekeeping/2026/11/11/preparing-two-wd-blue-ssds.html), documents that earlier stage.

With Ventoy installed and the ISO collection copied, we were ready to begin the Kali installation.

<!-- PLEBVOX:END -->

<!-- PLEBVOX:START -->

## 🐉 Installing Kali Linux with XFCE!

The next objective was to install Kali Linux on an older dual-core Celeron computer.

I selected the AMD64 installation image and chose the XFCE desktop environment.

There were three principal reasons for this decision.

First, I wanted to learn more about cybersecurity and become familiar with the tools provided by Kali Linux.

Second, I wanted to investigate how Kali works as a Debian-based Linux distribution and understand its differences from our primary MX Linux environment.

Third, I wanted another platform on which to test PlebMachine.

XFCE was an important choice because it provides a relatively lightweight desktop environment, making it a sensible option to investigate on older hardware.

The installation proceeded through the usual package installation and configuration stages. During bootloader configuration, the installer displayed two Western Digital Blue SSDs of the same model. We took care not to make an unverified drive selection because choosing the wrong destination could affect the existing Ventoy installation.

Kali Linux eventually installed successfully and booted.

We now have a second Linux environment available for development and experimentation.

<!-- PLEBVOX:END -->

<!-- PLEBVOX:START -->

## 🔬 Understanding the Kali Linux Applications Menu!

One of the first things I noticed after logging into Kali was that its applications menu looked rather different from the conventional desktop environments I was accustomed to using.

Instead of simply displaying familiar application categories such as Office, Accessories and Internet, Kali presents a substantial collection of cybersecurity-related categories.

These include Reconnaissance, Resource Development, Initial Access, Execution, Persistence, Privilege Escalation, Defense Evasion, Credential Access, Discovery, Lateral Movement, Collection, Command and Control, Exfiltration, Impact and Forensics.

There are also service-related categories and additional tools.

These classifications reflect cybersecurity activities and techniques that security professionals study. Kali is therefore quite different from an ordinary desktop Linux distribution. It is designed to provide a specialised environment for security testing, research and education.

I intend to explore these tools progressively, beginning with Linux fundamentals, networking, network analysis and responsible security testing.

The objective is to understand how systems work, how vulnerabilities are identified and, importantly, how computers and networks can be protected.

<!-- PLEBVOX:END -->

<!-- PLEBVOX:START -->

## 🧰 Establishing a Development Environment!

Although cybersecurity is one of the primary reasons for installing Kali, this computer has another important responsibility.

It will also serve as a development and research machine.

I want to use it for coding, software development, experimentation and testing PlebMachine.

We will establish the development environment progressively, using the package manager and the software available through Kali's repositories.

Some of the applications and utilities we intend to work with include Git for version control, Python 3 for scripting and automation, Bash for Linux administration, build tools for software compilation, and lightweight text editors and development utilities.

LibreOffice is also on the list of desktop applications we want to install. At the time of writing, its installation is still pending.

One advantage of Kali being Debian-based is its use of the familiar APT package management system.

For example, refreshing the available software package information is done with:

`sudo apt update`

Installing an application is generally as straightforward as:

`sudo apt install application-name`

This provides a consistent way of managing software from the terminal.

<!-- PLEBVOX:END -->

<!-- PLEBVOX:START -->

## 🌐 A Small Network Problem and a Useful Lesson!

Our first attempt to update the Kali software repositories produced a series of failed-to-fetch messages.

Initially, this appeared to be a software repository or network configuration problem.

However, the actual problem was much simpler: the Ethernet cable was not properly connected.

After checking and reseating the LAN cable, Kali successfully contacted its software repositories.

The package update information then reported that 1,345 installed packages could be upgraded.

This was a useful reminder that not every Linux problem is necessarily a Linux software problem.

Sometimes the solution is sitting at the back of the computer!

At the time of documenting this project, the available upgrades had been identified and a full system upgrade was being prepared. The upgrade itself had not yet been confirmed as complete.

<!-- PLEBVOX:END -->

<!-- PLEBVOX:START -->

## 💽 Checking Available Storage Before Updating!

Before proceeding with a large system upgrade, we checked the available space on the Kali root filesystem.

The reported filesystem was approximately 454GB in size, with around 1.7GB used and approximately 414GB available. The reported usage was about four percent.

That provided substantial storage capacity for the planned development environment.

The next maintenance step was to review the changes proposed by Kali's full-upgrade process before accepting them. This is particularly important on a rolling-release distribution, where upgrades can involve dependency changes and package replacements.

The intention is to keep the installation maintained without blindly approving changes that might remove important desktop or networking components.

<!-- PLEBVOX:END -->

<!-- PLEBVOX:START -->

## 🛡️ Learning Cybersecurity Responsibly!

One of the most interesting opportunities offered by Kali is the ability to learn about computer security through practical experimentation.

I want to approach this as an educational exercise rather than simply collecting security applications.

Our learning programme will gradually cover:

**Linux administration.**

Understanding users, permissions, processes, services and system configuration.

**Networking fundamentals.**

Understanding IP addresses, DNS, TCP/IP, network ports and communication between computers.

**Network discovery.**

Learning how tools such as Nmap can identify devices and services on networks we own or are authorised to test.

**Network analysis.**

Using Wireshark to examine network traffic and understand how information moves between devices.

**Web application security.**

Learning how websites and applications can become vulnerable and how developers can protect them.

**Digital forensics.**

Understanding how computer incidents are investigated and how digital evidence can be examined.

All practical security testing will be conducted on equipment and systems we own or have explicit permission to test.

The aim is to develop knowledge that makes us better-informed computer users and more responsible software developers.

<!-- PLEBVOX:END -->

<!-- PLEBVOX:START -->

## 💻 Testing PlebMachine on Another Linux Distribution!

This is arguably the most important software-development objective of the project.

PlebMachine has been developed and tested primarily in an MX Linux XFCE environment. However, our longer-term objective is to make PlebMachine more portable and less dependent on the assumptions of one particular Linux distribution.

Kali provides an additional testing environment.

Although MX Linux and Kali are both Debian-based, they have different purposes, package selections and system configurations.

This gives us an opportunity to investigate how well PlebMachine adapts to another environment.

Our planned compatibility checks include:

- Operating-system identification.
- Desktop environment detection.
- Python and Bash compatibility.
- Dependency management.
- Application launching.
- Wallpaper management.
- Desktop integration.
- PlebMachine mode management.
- PlebBreaks integration.
- Installation and configuration scripts.

We want to establish which components work independently of the Linux distribution and which components need distribution-specific handling.

This is an important distinction. PlebMachine should operate above the underlying operating system and desktop environment wherever practical. It should recognise its environment rather than assume every Linux installation is identical.

Our existing [MX Linux Infinity article](https://plebware.github.io/developer/linux/2026/08/31/mx-linux-infinity.html) explains why a lightweight XFCE environment on older hardware is valuable to our development work. Kali now gives us another platform on which to investigate compatibility.

<!-- PLEBVOX:END -->

<!-- PLEBVOX:START -->

## ♻️ Making Better Use of Older Hardware!

There is another reason why I enjoy projects like this.

Not everyone can afford to replace a computer whenever a newer model appears.

Older hardware can still be useful when it is assigned an appropriate purpose.

A dual-core Celeron is not going to compete with a modern workstation, but it can still perform many practical tasks. Linux administration, command-line development, scripting, research and many cybersecurity learning exercises do not necessarily require expensive equipment.

The important thing is to understand the limitations of the hardware and choose software accordingly.

XFCE is a sensible choice for this experiment because it avoids some of the overhead associated with heavier desktop environments.

The Western Digital Blue SSD also provides a useful storage foundation for the installation and development tools.

This project continues the same practical approach described in [The Lenovo SSD Upgrade: Making Better Use of What We Have!](https://plebware.github.io/everyday/housekeeping/2026/11/02/lenovo-ssd-upgrade.html) and [Lenovo Digital Housekeeping: The Great November Rebuild!](https://plebware.github.io/everyday/housekeeping/2026/11/15/lenovo-digital-housekeeping.html).

Both projects demonstrate that extending the useful life of existing equipment can be more sensible than immediately replacing it.

<!-- PLEBVOX:END -->

<!-- PLEBVOX:START -->

## 🚀 What Comes Next?

The Kali installation is complete, but the laboratory is only beginning to take shape.

Our next objectives are:

1. Review and complete the system upgrade.
2. Establish the development tools and programming environment.
3. Install and configure the required office and productivity applications.
4. Record the Kali Linux version, kernel, XFCE version and hardware specifications.
5. Begin learning basic networking and cybersecurity tools.
6. Introduce PlebMachine and test its individual components.
7. Record compatibility problems and possible improvements.
8. Document the results for future PlebWare and PlebMachine development.

We will approach this progressively.

There is no need to install every available security tool or make unnecessary changes to the operating system.

A properly maintained, understood and documented development environment is more valuable than a computer filled with applications we do not yet know how to use.

<!-- PLEBVOX:END -->

<!-- PLEBVOX:START -->

## 💙 Technology Must Serve Humanity!

This project brings together several things that matter to me: learning, practical experimentation, software development, education and making better use of the resources already available.

It also demonstrates the relationship between PlebWare and PlebMachine.

PlebWare provides a place to document and share knowledge.

PlebMachine provides the software development challenge.

And this little Kali Linux installation gives us another environment in which to learn, experiment and improve.

An older computer does not necessarily have to become obsolete simply because it cannot run the latest demanding software.

Sometimes all it needs is a different operating system, a suitable purpose and someone willing to experiment.

**Technology must serve humanity.**

And sometimes that begins with giving an old computer another opportunity to be useful.

<!-- PLEBVOX:END -->

---

## 🔗 Related PlebWare Reading!

- [Preparing Two WD Blue SSDs for Data Transfer!](https://plebware.github.io/everyday/housekeeping/2026/11/11/preparing-two-wd-blue-ssds.html)
- [The Lenovo SSD Upgrade: Making Better Use of What We Have!](https://plebware.github.io/everyday/housekeeping/2026/11/02/lenovo-ssd-upgrade.html)
- [Lenovo Digital Housekeeping: The Great November Rebuild!](https://plebware.github.io/everyday/housekeeping/2026/11/15/lenovo-digital-housekeeping.html)
- [MX Linux Infinity.](https://plebware.github.io/developer/linux/2026/08/31/mx-linux-infinity.html)

---

✍️ **Otto Brinkmeier**  
*PlebWare Contributor*

*The Keyboard Is Mightier Than The Pen.*

*Sanguine et Igne Veritas Revelata.*
