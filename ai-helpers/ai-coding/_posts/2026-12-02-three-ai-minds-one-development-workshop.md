---
layout: post
title: "Three AI Minds, One Development Workshop."
date: 2026-12-02
category: "AI Coding"
tags: [artificial-intelligence, AI-coding, ChatGPT, Gemini, DeepSeek, Linux, software-development, PlebMachine, PlebWare]
---

<!-- PLEBVOX:START -->

# 🤖 Three AI Collaborators in My Software Workshop!

*How I use different artificial intelligence systems to design, build, test, and improve software.*

Artificial intelligence has become part of my software-development workshop. I do not expect one AI system to be the best at everything. Instead, I have found it useful to give different systems different responsibilities, according to the work in front of me.

My current combination includes **Gemini**, **ChatGPT**, and **DeepSeek**. Each brings a different way of approaching a problem, and each can contribute to the development of the PlebMachine tools and the wider PlebWare ecosystem.

This is not a universal ranking of AI systems. Models change, capabilities improve, and results depend on the task, the instructions, and the context provided. What follows is my own practical experience.

<!-- PLEBVOX:END -->

<!-- PLEBVOX:START -->

## 🛠️ The Workshop: What Are We Building?

My software work is not one isolated application. It is a collection of tools and components that support the PlebMachine environment.

Some of the projects include:

- **Pleb Control** — part of the control and management side of the PlebMachine environment.
- **Pleb Gizmo** — a companion tool within the PlebMachine collection.
- **Pleb Network Monitor** — a tool concerned with monitoring network activity and status.
- **Pleb Chatbot AI** — an AI-related component in the wider collection.

These projects have different responsibilities, but they need to work together consistently. A change to a shared configuration, a directory convention, or a state-handling method can affect more than one component.

That is where using several AI systems becomes particularly useful. I can approach the same development challenge from different angles rather than expecting one assistant to carry the entire workload.

<!-- PLEBVOX:END -->

<!-- PLEBVOX:START -->

## 🧠 Gemini: The Systems Thinker!

I often turn to **Gemini** when I want to explore architecture, system design, and the wider implications of a technical decision.

For example, when considering how software should behave across Linux distributions, there is more to investigate than simply changing a package command.

Debian-based and Fedora-based systems can differ in areas such as:

- Package management — APT and DEB packages compared with DNF and RPM packages.
- Security — including differences in default security policies and SELinux configurations.
- Service management — systemd versions, service configuration, and distribution-specific conventions.
- Desktop configuration — including XFCE and the use of xfconf.
- Networking — NetworkManager behaviour, available tools, and interface naming.
- Hardware and kernel support — which can influence what a system exposes to an application.

Gemini is useful when I want to map these considerations, compare possible approaches, and think through the user experience before implementation begins.

One important distinction: a network interface name in VirtualBox is not automatically a Debian-versus-Fedora difference. It can depend on the virtual hardware presented to the guest, the kernel, udev, and NetworkManager configuration. The answer needs to be checked against the actual environment.

I use Gemini to help me ask the bigger questions:

- Is the proposed design sensible?
- What happens when the environment changes?
- Have we considered the less obvious edge cases?
- Can the user understand what the software is doing?
- Is there a simpler way to achieve the same result?

It is a valuable design partner, but its proposals still need to be tested.

<!-- PLEBVOX:END -->

<!-- PLEBVOX:START -->

## 🧭 ChatGPT: The Project Coordinator!

I find **ChatGPT** particularly useful when a development task reaches beyond one script or one file.

A software project has relationships between files, configuration, documentation, and the behaviour of other components. A change that looks harmless in isolation can create inconsistency elsewhere.

This is where I use ChatGPT to help coordinate multi-file work.

For example, if a shared configuration convention needs to be adjusted across Pleb Control, Pleb Gizmo, and another PlebMachine component, I can work through the implications and the required changes together.

The GitHub connection is also useful for repository-based work. It allows me to inspect relevant files and work with the project as it exists, rather than relying entirely on copied snippets. However, connecting to a repository does not mean an AI permanently knows every file or every later change. The relevant files and current repository state still need to be inspected.

I use ChatGPT for tasks such as:

- Breaking a larger feature into manageable steps.
- Reviewing how several files fit together.
- Coordinating changes across related components.
- Maintaining consistency in naming and configuration.
- Preparing documentation and development instructions.
- Checking that an implementation still matches the intended architecture.

For me, ChatGPT often acts as the coordinator that helps keep the workshop organised.

<!-- PLEBVOX:END -->

<!-- PLEBVOX:START -->

## ⚙️ DeepSeek: The Implementation Specialist!

When the design is understood and the task is clearly defined, I often turn to **DeepSeek** for focused implementation work.

This can include Bash and Python scripting, refactoring, debugging, and the repetitive work involved in preparing software for different packaging systems.

One example is translating a Debian package workflow into the requirements of an RPM package. An RPM build requires an appropriate `.spec` file, correct dependencies, build instructions, file lists, and package metadata. It is not simply a matter of changing a file extension.

Another example is working through a loop or function in a wallpaper-switching script. A focused coding task can be easier to review when the problem is kept small and the expected behaviour is clearly stated.

I use DeepSeek for work such as:

- Writing or refining individual Bash and Python scripts.
- Refactoring code without changing its intended behaviour.
- Investigating errors and proposing fixes.
- Preparing packaging files and build instructions.
- Handling clearly defined implementation tasks.

I do not treat generated code as finished software. I inspect it, test it, and check that it behaves correctly in the target environment.

<!-- PLEBVOX:END -->

<!-- PLEBVOX:START -->

## 🔄 How the Three Work Together!

The useful part is not simply having three AI systems. It is giving each one a suitable role and allowing the work to move between them.

A typical workflow might look like this:

1. **Explore the design with Gemini.** Discuss the objective, architecture, alternatives, and possible edge cases.
2. **Plan the project work with ChatGPT.** Identify affected files, dependencies, shared conventions, and an implementation sequence.
3. **Implement focused tasks with DeepSeek.** Work on scripts, functions, refactoring, debugging, or packaging details.
4. **Bring the changes back into the wider project.** Review how the implementation fits with the other components.
5. **Ask for an independent review.** A different AI system may notice an overlooked assumption or suggest another approach.
6. **Test the actual software.** Run it in the intended environment and verify the results.
7. **Make the final decision as the developer.** Accept, change, or reject the proposed work.

The process is not always linear. A test may reveal a design problem, which sends us back to the drawing board. A design discussion may uncover a small implementation task. That is normal software development.

<!-- PLEBVOX:END -->

<!-- PLEBVOX:START -->

## 📚 One Workshop Needs Shared Documentation!

There is one limitation worth remembering: AI systems do not automatically share everything they have learned in separate conversations.

Gemini does not automatically know what DeepSeek discussed with me. ChatGPT does not automatically know about a change made in another assistant's session.

The solution is to keep the project's important knowledge in documentation that can be inspected and supplied to whichever assistant is doing the work.

Depending on the project, useful documents may include:

- `AI-INSTRUCTIONS.md` — working rules and guidance for AI collaborators.
- `ARCHITECTURE.md` — the overall design and relationships between components.
- `CONFIGURATION.md` — shared settings, paths, and configuration conventions.
- `CHANGELOG.md` — a record of meaningful changes.
- `TESTING.md` — test procedures and expected results.

These are examples of useful documentation, not a claim that every project already contains all these files. The important principle is to maintain one reliable source of project knowledge.

Git also helps by recording what changed, when it changed, and which version is being reviewed.

<!-- PLEBVOX:END -->

<!-- PLEBVOX:START -->

## 🔍 Independent Reviews Are Helpful — But Tests Decide!

There is a danger in asking several AI systems the same question and assuming that agreement proves the answer is correct.

It does not.

AI systems can repeat the same mistaken assumption, overlook the same edge case, or confidently recommend code that does not work. A second opinion is useful, but it is not a substitute for verification.

My development toolbox therefore includes ordinary tools and checks wherever they are appropriate:

- **Git** for version control and reviewing changes.
- **ShellCheck** for finding common problems in shell scripts.
- **Python checks and tests** for validating Python code.
- **Linters and formatters** for enforcing useful conventions.
- **Compilers and build tools** for checking whether software builds.
- **Package validation tools** for checking generated packages.
- **Real testing** on the Linux distributions and hardware the software is intended to support.

A successful explanation is not a successful build. A successful build is not necessarily a reliable application. The software must be exercised in the conditions in which people will use it.

<!-- PLEBVOX:END -->

<!-- PLEBVOX:START -->

## 👨‍🔧 The Human Still Sits at the Workshop Table!

For all the assistance AI can provide, the human developer remains responsible for the project.

I decide what problem needs solving. I explain the purpose, provide the context, judge the suggestions, test the result, and decide whether a change is acceptable.

An AI can produce a convincing answer without understanding the practical consequences of deploying it on a particular machine. It can also misunderstand an instruction or overlook a detail that matters to the user.

That is why I do not hand over responsibility.

The relationship works best when the AI contributes knowledge and labour while the human retains judgement, direction, and accountability.

<!-- PLEBVOX:END -->

<!-- PLEBVOX:START -->

## 🧱 Three Layers of a Practical AI Development Workshop!

I think of the process as three connected layers:

### 1. 🤖 Artificial Intelligence — Ideas and Assistance!

AI helps with research, architecture, explanations, code suggestions, debugging, documentation, and alternative approaches.

### 2. 🔧 Development Tools — Evidence and Verification!

Git, shells, interpreters, compilers, linters, package builders, and test suites provide practical ways to inspect and verify the work.

### 3. 🧑 Human Oversight — Purpose and Responsibility!

The developer sets the objectives, makes the decisions, evaluates the evidence, and accepts responsibility for the result.

None of these layers replaces the others. Together, they form a more useful development process.

<!-- PLEBVOX:END -->

<!-- PLEBVOX:START -->

## 🚀 An Evolving Workshop!

AI tools will continue to change. Their strengths, limitations, pricing, and available features will evolve. My own preferred division of work may change as well.

I am also interested in the relationship between cloud-based AI and local AI. A local model may offer advantages for privacy, availability, and experimentation, while a cloud service may provide access to different capabilities and larger models. The right choice depends on the task and the resources available.

I do not see this as a competition in which one system must defeat the others. I see it as an expanding toolbox.

The important question is not which AI wins a popularity contest. It is whether the tools help us build something useful, dependable, understandable, and accessible.

<!-- PLEBVOX:END -->

<!-- PLEBVOX:START -->

## ❤️ The PlebWare Philosophy!

This approach fits the principle behind PlebWare:

**Technology must serve humanity.**

Artificial intelligence should help people learn, create, solve problems, and make better use of their abilities. It should not remove human responsibility or turn technology into something people cannot question or understand.

In my workshop, Gemini, ChatGPT, and DeepSeek are three different collaborators. The tools may contribute in different ways, but the purpose remains human.

That is how I want to build: with curiosity, practical testing, shared knowledge, and the freedom to choose the tool that best serves the job.

<!-- PLEBVOX:END -->

<!-- PLEBVOX:START -->

## 📖 Related PlebWare Reading!

- [AI Coding — Programming with Artificial Intelligence.](https://plebware.github.io/ai-helpers/ai-coding/2026/06/21/ai-coding.html)
- [PlebMachine: AI Local Workstation Proposition.](https://plebware.github.io/developer/plebmachine/2026/11/15/plebmachine-ai-local-workstation-proposition.html)

---

✍️ **Otto Brinkmeier**  
**PlebWare — Technology Must Serve Humanity.**

<!-- PLEBVOX:END -->
