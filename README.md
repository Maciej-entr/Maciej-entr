<img src="assets/banner.svg" width="100%" alt="Maciej Waszyński. Incident response, cloud security and post-quantum cryptography.">

I am a Computer Engineering student at Wrocław University of Science and Technology. I am building
security tools and testing them in my own labs. They tell attacks from faults, deceive intruders, limit
what a stolen cloud key can do and check post-quantum encryption for leaks.

<a href="https://www.linkedin.com/in/maciej-waszynski/"><img src="assets/linkedin.svg" height="36" alt="LinkedIn"></a> <a href="mailto:m.waszynski2005@wp.pl"><img src="assets/email.svg" height="36" alt="Email"></a>

<img src="assets/strip-inspect.svg" width="100%" alt="">

## Security projects

All four are in progress, and their code is private for now.

### Attack or outage?

<img src="assets/noc-triage.svg" width="100%" alt="Two systems show the same spike: one is a fault, the other an attack">

An attack and an ordinary fault can look the same on a monitoring screen. This Kubernetes lab records
traces, network flows, kernel events and changes together, so that the two can be told apart.

**Status:** the lab is built. Detection comes next.

### Shape-shifting decoys

<img src="assets/decoys.svg" width="100%" alt="Visitors reach the real service, a suspicious one is moved to a decoy">

Learns how a service behaves, then moves a suspicious visitor to an imitation in the middle of their visit.

**Status:** 3 of 6 steps done. In the final tests, an outside attacker timing every request found the
move about as often as by chance.

### Cloud breach simulator

<img src="assets/breach.svg" width="100%" alt="A stolen key spreads through an account until one permission is removed">

Shows how far one stolen AWS key reaches, and finds the smallest fix that breaks no listed everyday job.

**Status:** 4 of 6 steps done. Six scenarios and three live incidents, replayed in a local emulator.
Handles 1,000 identities.

### Post-quantum leak monitor

<img src="assets/post-quantum.svg" width="100%" alt="Decryption time differs with a secret bit">

Finds secret leaks in ML-KEM code and weak post-quantum setups in clusters.

**Status:** 4 of 8 steps done. Finds two known, published leaks and names the line. Tested on 252 builds
and an 18-service lab.

**Also building: MFM**, a machine learning system that forecasts crypto market volatility and regimes.
In development.

<img src="assets/strip-encrypt.svg" width="100%" alt="">

## Earlier projects

| Project | What it is | Built with |
| --- | --- | --- |
| [Email monitoring](https://github.com/Maciej-entr/Practice-Application-Project) | Watches a mailbox, picks out flagged messages, saves their attachments and copies them to their own folder. Comes with its own website | Python, IMAP, React |
| [Car dealership reviews](https://github.com/Maciej-entr/xrwvm-fullstack_developer_capstone) | Dealer search and reviews, with a service that judges the mood of each review (IBM capstone) | Django, Node.js, React, MongoDB, Docker, Kubernetes |
| [C against assembly](https://github.com/Maciej-entr/school) | Times the same arithmetic in C and in assembly, then runs a calculation on 100 million values with SSE, four at a time | C, x86 assembly |
| [ZD537 microcomputer](https://github.com/Maciej-entr/ZD537-Microcomputer) | Keypad, display, clock and memory programs that run straight on the hardware | 8051 assembly |
| [Packing simulator](https://github.com/Maciej-entr/Optimized-package-manager) | Chooses the best container for each parcel and shows how well the space is used | Java |

**Web apps:** [Solvro Cocktails](https://github.com/Maciej-entr/Solvro-Application-Project) · [Little Lemon](https://github.com/Maciej-entr/Portfolio-project-little-lemon) (Meta certificate) · [My portfolio](https://github.com/Maciej-entr/My-Portfolio-React)

**Back end:** [URL shortener](https://github.com/Maciej-entr/url-shortner) · [Book reviews API with login](https://github.com/Maciej-entr/expressBookReviews) · [Online course exams](https://github.com/Maciej-entr/tfjzl-final-cloud-app-with-database) · [Emotion detector](https://github.com/Maciej-entr/oaqjp-final-project-emb-ai)

<details>
<summary><b>Practice and first projects</b></summary>


**Collections:** [Twelve React apps](https://github.com/Maciej-entr/Projects) · [Web projects](https://github.com/Maciej-entr/Projects2) · [Portfolio without a framework](https://github.com/Maciej-entr/Portfolio-html-css-js)

**Interface studies:** [Gemini clone](https://github.com/Maciej-entr/Gemini-Clone) · [ChatGPT clone](https://github.com/Maciej-entr/ChatGPT-clone) · [Live Docs, unfinished](https://github.com/Maciej-entr/Next.js-first-project)

**First steps:** [REST API in Express](https://github.com/Maciej-entr/FIRST-REST-API) · [API in Flask](https://github.com/Maciej-entr/my-first-api-python-flask) · [Plant shop](https://github.com/Maciej-entr/e-plantShopping) · [Interest calculator](https://github.com/Maciej-entr/IBM-Part-one-final-project)

</details>

<img src="assets/strip-monitor.svg" width="100%" alt="">

## Skills

- **Security:** Kubernetes, Cilium and Hubble, Tetragon, Envoy, AWS IAM, Valgrind, ML-KEM
- **Programming:** Python, JavaScript, Java, C, x86 and 8051 assembly
- **Web:** React, Node.js, Express, Django, Flask, MongoDB

<img src="assets/strip-handshake.svg" width="100%" alt="">

## Certificates and languages

- Cisco CCNA
- IBM Full-Stack Software Developer
- Meta Front-End Developer
- Cambridge C1 Advanced (CAE)

Polish (native), English (fluent), German (basic)
