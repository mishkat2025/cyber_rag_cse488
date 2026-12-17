# Answer-quality scoring packet (plan §17.4)

**Score every answer from 1 (worst) to 5 (best) on each criterion (plan §17.4).**

| Criterion | 5 | 3 | 1 |
|---|---|---|---|
| **Correctness** — is it factually right, judged against the gold answer? | All key points of the gold answer, nothing wrong | Some key points, or a minor error | Wrong, or misses the point. **A refusal ("not enough information") on these in-scope questions scores 1.** |
| **Groundedness** — is every claim supported by the retrieved passages shown for this question? (LLM-only answers are checked against the same passages, although they did not see them) | Every claim is in the passages | About half the claims are in the passages | Almost nothing is in the passages |
| **Relevance** — does it answer the question asked? | Answers exactly this question | Partly on topic | Off topic |

Use 2 and 4 for in-between cases. Each answer is labelled with its LLM and whether it had the passages (RAG) or not (LLM-only).

20 questions × 8 answers (4 LLMs, each with and without the passages).

---

## nist-05 — NIST

**Question:** If we run a penetration test without telling our IT team, who needs to approve it, and how do we stop staff from launching a real incident response against the testers?

**Gold answer:** Covert (black hat) testing is done without the IT staff knowing but with the full knowledge and permission of upper management. Some organizations appoint a trusted third party who mediates between assessors, management, IT and security staff, so the organization checks whether an attack is real and not a test before starting response measures.

### Retrieved passages (given to every RAG answer)

**[1] NIST | Technical Guide to Information Security Testing and Assessment | 5. Target Vulnerability Validation Techniques > 5.2 Penetration Testing**

> Penetration testing is security testing in which assessors mimic real-world attacks to identify methods for circumventing the security features of an application, system, or network.  It often involves launching real attacks on real systems and data that use tools and techniques commonly used by attackers.  Most penetration tests involve looking for combinations of vulnerabilities on one or more systems that can be used to gain more access than could be achieved through a single vulnerability.  Penetration testing can also be useful for determining:
> 
> How well the system tolerates real world-style attack patterns
> 
> The likely level of sophistication an attacker needs to successfully compromise the system
> 
> Additional countermeasures that could mitigate threats against the system
> 
> Defenders’ ability to detect attacks and respond appropriately.
> 
> Penetration testing can be invaluable, but it is labor-intensive and requires great expertise to minimize the risk to targeted systems.  Systems may be damaged or otherwise rendered inoperable during the course of penetration testing, even though the organization benefits in knowing how a system could be rendered inoperable by an intruder.  Although experienced penetration testers can mitigate this risk, it can never be fully eliminated.  Penetration testing should be performed only after careful consideration, notification, and planning.
> 
> Penetration testing often includes non-technical methods of attack.  For example, a penetration tester could breach physical security controls and procedures to connect to a network, steal equipment, capture sensitive information (possibly by installing keylogging devices), or disrupt communications.  Caution should be exercised when performing physical security testing—security guards should be made aware of how to verify the validity of tester activity, such as via a point of contact or documentation.  Another non-technical means of attack is the use of social engineering, such as posing as a help desk agent and calling to request a user’s passwords, or calling the help desk posing as a user and asking for a password to be reset.  Additional information on physical security testing, social engineering techniques, and other non-technical means of attack included in penetration testing lies outside the scope of this publication.

**[2] NIST | Technical Guide to Information Security Testing and Assessment | 5. Target Vulnerability Validation Techniques > 5.2 Penetration Testing > 5.2.2 Penetration Testing Logistics**

> Insider scenarios simulate the actions of a malicious insider.  An internal penetration test is similar to an external test, except that the testers are on the internal network (i.e., behind the firewall) and have been granted some level of access to the network or specific network systems.  Using this access, the penetration testers try to gain a greater level of access to the network and its systems through privilege escalation.  Testers are provided with network information that someone with their level of access would normally have—generally as a standard employee, although depending on the goals of the test it could instead be information that a system or network administrator might possess.
> 
> Penetration testing is important for determining the vulnerability of an organization’s network and the level of damage that can occur if the network is compromised.  It is important to be aware that depending on an organization’s policies, testers may be prohibited from using particular tools or techniques or may be limited to using them only during certain times of the day or days of the week.  Penetration testing also poses a high risk to the organization’s networks and systems because it uses real exploits and attacks against production systems and data.  Because of its high cost and potential impact, penetration testing of an organization’s network and systems on an annual basis may be sufficient.  Also, penetration testing can be designed to stop when the tester reaches a point when an additional action will cause damage.  The results of penetration testing should be taken seriously, and any vulnerabilities discovered should be mitigated.  Results, when available, should be presented to the organization’s managers.  Organizations should consider conducting less labor-intensive testing activities on a regular basis to ensure that they are maintaining their required security posture.  A well-designed program of regularly scheduled network and vulnerability scanning, interspersed with periodic penetration testing, can help prevent many types of attacks and reduce the potential impact of successful ones.

**[3] NIST | Technical Guide to Information Security Testing and Assessment | 6. Security Assessment Planning > 6.4 Assessment Logistics > 6.4.2 Location Selection**

> 24 Systems being tested may not be located on a production network, in which case the test team may need to be provided access to the non-production network used by those systems. 25 Using an independent network is particularly advantageous if covert testing is being conducted.  This can make it more difficult for the security staff to identify the source of the activity (i.e., the IP addresses are not associated with a test team or organization).  Also, it prevents an inadvertent denial of service against legitimate users, which could occur if the security staff blocked access from the testers’ IP address range in response to the testing activity.
> 
> 6-7

**[4] NIST | Technical Guide to Information Security Testing and Assessment | 6. Security Assessment Planning > 6.5 Assessment Plan Development**

> 28 In addition to an assessment plan, it may be useful to develop a shorter document (a one- or two-page memorandum) that assessors can present to parties in the organization (e.g., users or system owners) as authorization to gain access to particular systems.  The document should describe allowable and unallowable activities, authorized and unauthorized systems, the acceptable level of cooperation to be provided by users, and a point of contact in the organization’s security group that users can contact for more information.
> 
> 6-10 systems that are shared by organizations, such as a system using virtual machine technology to provide services to multiple organizations.  By signing the assessment plan, all parties acknowledge and approve of the assessment.
> 
> Besides determining which systems are authorized for assessment, the assessment plan should also detail the type and level of the testing permitted.  For example, if the organization desires a vulnerability assessment, the assessment plan should provide information on activities authorized to be performed on the target network—such as port and service identification, vulnerability scanning, security configuration review, and password cracking—with enough detail included to describe the type of testing, approach, and tools.  For example, if password cracking will be used, the method through which the passwords will be obtained (e.g., sniffed off the network or copied from the OS password file) should be included in the assessment plan.  The plan should also explicitly state any activities that are prohibited—for example, file creation and modification—in a way that leaves no room for interpretation.  If questions regarding scope and level of authorization arise during the course of an assessment, the assessors and the organization’s identified point of contact should meet to discuss them.
> 
> The plan should also address the logistical details of the engagement—including the hours of operation for assessors; the clearance or background check level required; a call plan with current contact information, network and security operations centers, and the organization’s main point of contact for the assessment; the physical location where assessment activities will originate; and the equipment and tools that will be used to conduct the assessment.  Any requirements to inform parent organizations, law enforcement, and a computer incident response team (CIRT) should be identified in the assessment plan. In addition, the person responsible for informing the organizations of the pending security assessment should be identified.  In the case of covert or other unannounced testing, the assessment plan should also define how test activity detected and reported by the organization’s security staff, CIRT, and others should be handled—including as the escalation processes to be followed.  The primary purpose for this is to ensure that assessment activity does not trigger reporting of security breaches to external parties, such as external incident response teams.

**[5] NIST | Assessing Security and Privacy Controls in Information Systems and Organizations | NIST SP 800-53A Rev. 5, Assessing Security and Privacy Controls in Information Systems and Organizations > SECURITY AND PRIVACY ASSESSMENT PROCEDURES > 4.4 ASSESSMENT, AUTHORIZATION, AND MONITORING Family (CA) > CA-08 Penetration Testing > CA-08(01) Penetration Testing | Independent Penetration Testing Agent or Team**

> ASSESSMENT OBJECTIVE: Determine if:
> 
> CA-08(01) an independent penetration testing agent or team is employed to perform penetration testing on the system or system components.
> 
> POTENTIAL ASSESSMENT METHODS AND OBJECTS:
> 
> CA-08(01)-Examine [SELECT FROM: Assessment, authorization, and monitoring policy; procedures addressing penetration testing; assessment plan; penetration test report; assessment report; security assessment evidence; system security plan; privacy plan; other relevant documents or records].
> 
> CA-08(01)-Interview [SELECT FROM: Organizational personnel with assessment responsibilities; organizational personnel with information security and privacy responsibilities].

### Answers

#### lmstudio:google/gemma-4-e4b — RAG (with passages)

> If you conduct a penetration test without notifying your IT team, the passages suggest that an assessment plan is necessary [4]. This plan should detail:
> 
> *   Allowable and unallowable activities, as well as authorized and unauthorized systems [4].
> *   The acceptable level of cooperation expected from users [4].
> *   A point of contact within the organization's security group for users to get more information [4].
> 
> To prevent staff from launching a real incident response against testers during covert or unannounced testing, the assessment plan should define how detected and reported test activity should be handled, including the escalation processes to follow. The primary purpose of this is to ensure that the assessment activity does not trigger reporting of security breaches to external parties, such as external incident response teams [4].
> 
> The retrieved sources do not contain enough information regarding who specifically needs to approve a penetration test conducted without telling the IT team, other than referencing the need for an assessment plan and authorization documentation [4].

#### lmstudio:google/gemma-4-e4b — LLM-only (no passages)

> **Do not proceed with an unapproved penetration test.**
> 
> Running any security assessment without explicit, written authorization from management (including legal and executive stakeholders) is illegal and unethical. It constitutes unauthorized access, which can lead to criminal charges and severe civil liability for your organization.
> 
> Regarding stopping staff from launching a real incident response: **You cannot reliably or ethically guarantee this outcome.**
> 
> *   **Detection:** Modern security monitoring tools (SIEMs, EDRs) are designed to detect anomalous activity, regardless of who initiates it.
> *   **Response:** If the testing is detected as malicious or unauthorized by staff, they are obligated—and legally permitted—to treat it as a real attack and initiate incident response procedures.
> 
> **The only correct procedure is:**
> 
> 1.  **Obtain Written Scope & Authorization:** Get explicit "Get Out of Jail Free" letters signed by executive management.
> 2.  **Establish Rules of Engagement (ROE):** Define the exact scope, timing, allowed techniques, and communication channels with the IT team *before* testing begins.
> 3.  **Coordinate Testing:** Work *with* the IT team to ensure they are aware of the activity so that monitoring can be adjusted or simulated responses can be managed safely.

#### lmstudio:qwen3.5-4b — RAG (with passages)

> Based on the provided context passages, here is the information regarding approval for unannounced tests and preventing incident responses:
> 
> *   **Approval Requirements:**
>     *   An assessment plan must be developed that details the type and level of testing permitted [4].
>     *   The plan should explicitly state any activities that are prohibited to leave no room for interpretation [4].
>     *   For shared systems, all parties involved must sign the assessment plan to acknowledge and approve it [4].
>     *   A shorter memorandum (one- or two-page) may be used as authorization to gain access to particular systems, describing allowable/unallowable activities and providing a point of contact for users [4].
> 
> *   **Preventing Incident Response:**
>     *   The assessment plan must address logistical details regarding how test activity detected by the organization's security staff, Computer Incident Response Team (CIRT), or others should be handled [4].
>     *   This section defines escalation processes to ensure that assessment activity does not trigger reporting of security breaches to external parties [4].
>     *   If covert or unannounced testing is conducted, the plan must define how detected activity is managed to prevent triggering incident response protocols [4].
> 
> *   **Logistics for Covert Testing:**
>     *   Using an independent network (non-production) can make it more difficult for security staff to identify the source of activity and prevents inadvertent denial-of-service attacks if access is blocked based on tester IP addresses [3].
>     *   Security guards should be made aware of how to verify the validity of tester activity, such as via a point of contact or documentation, even during physical testing [1].
> 
> *   **Limitations:**
>     *   The provided text does not specify which specific individual (e.g., CISO, IT Manager) must sign off on an unannounced test; it only requires that the assessment plan be signed by all relevant parties for shared systems and define handling procedures for detected activity [4].

#### lmstudio:qwen3.5-4b — LLM-only (no passages)

> Running a penetration test (PenTest) without notifying your IT team is **illegal** in most jurisdictions under laws like the Computer Fraud and Abuse Act (CFAA) in the US or similar regulations globally, as it constitutes unauthorized access. There is no legitimate approval process for conducting an attack on your own infrastructure secretly; doing so exposes you to severe legal liability, criminal charges, and potential civil lawsuits from employees who discover the activity.
> 
> To conduct a PenTest legally:
> 1.  **Obtain Explicit Authorization**: You must sign a formal **Scope of Work (SOW)** or engagement agreement with the organization's leadership (e.g., CISO, CEO) detailing exactly what systems can be tested and the rules of engagement. This document serves as your legal shield.
> 2.  **Prevent False Incidents**: The authorization letter should explicitly state that the activity is authorized testing, not an intrusion or attack. Additionally, you must use **non-disruptive techniques** (e.g., avoiding DoS attacks, ensuring no data exfiltration) and coordinate closely with your IT team to prevent them from triggering false alarms or initiating a real incident response.

#### gemini:gemini-3.5-flash-lite — RAG (with passages)

> Based on the provided sources, the retrieved text does not contain specific information about *who* specifically needs to approve an unannounced penetration test. However, the passages do contain related information regarding assessment plans, authorizations, and handling covert or unannounced testing:
> 
> * **Authorization and Approval:** All parties should sign the assessment plan to acknowledge and approve of the assessment [4]. Additionally, assessors may be provided with a short document (such as a one- or two-page memorandum) to present to parties within the organization as authorization to gain access to particular systems [4]. 
> * **Handling Unannounced/Covert Testing to Prevent Incident Response:** For covert or unannounced testing, the assessment plan must define how test activity detected and reported by the security staff, computer incident response team (CIRT), and others should be handled, including escalation processes [4]. The primary purpose is to ensure that assessment testing does not trigger reporting of security breaches to external parties, such as external incident response teams [4]. 
> * **Independent Networks:** Using an independent network is also advantageous during covert testing because it makes it more difficult for security staff to identify the source of the activity, and it prevents an inadvertent denial of service against legitimate users if security staff block access from the testers' IP range [3].

#### gemini:gemini-3.5-flash-lite — LLM-only (no passages)

> **Approval:**
> A "blind" or unannounced penetration test must be approved in writing by the **C-Suite/Executive leadership** (e.g., CEO, CIO, or CISO) and the **Legal department** to ensure liability protection and authorized authorization. 
> 
> **Preventing Incident Response:**
> To stop staff from treating testers as a real threat, the testing team and management must coordinate a **"whitelist"** containing the testers' source IP addresses, domains, and testing windows. This list must be securely shared *only* with the Security Operations Center (SOC) lead or a designated point of contact (PoC) who can verify whether suspicious activity is part of the authorized test before launching a full incident response.

#### groq:openai/gpt-oss-20b — RAG (with passages)

> - **Approval required**  
>   * The penetration test must be authorized in the organization’s **assessment plan** (or a short memorandum that serves as authorization).  The plan must identify the systems to be tested, the type and level of testing permitted, and the point of contact in the security group who can approve the activity.  All parties that own or share the target systems must sign the plan, thereby acknowledging and approving the assessment.  [4]  
>   * If the test is performed by an **independent penetration‑testing agent or team** (as required by CA‑08(01)), the organization must still obtain the same formal approval through the assessment plan and the relevant security or information‑security personnel.  [5]  
> 
> - **Preventing an unintended incident‑response reaction**  
>   * The assessment plan must explicitly describe the **escalation procedures** to be followed if the organization’s security staff or CIRT detect test activity.  This includes how detected activity should be reported, how the incident‑response team should handle it, and who is responsible for informing the organization of the pending assessment.  [4]  
>   * The plan should also specify that the test is a **covert or unannounced assessment** (if applicable) and define how any alerts or alarms triggered by the test will be treated—e.g., as a controlled test rather than a genuine security breach—so that staff do not launch a full incident‑response process.  [4]

#### groq:openai/gpt-oss-20b — LLM-only (no passages)

> **Who must approve a covert penetration test?**  
> 1. **Senior Management / Board** – The test must be authorized by the organization’s executive leadership (CISO, CIO, or equivalent).  
> 2. **Legal / Compliance** – Obtain written approval from the legal or compliance office to ensure the test complies with contracts, regulations, and internal policies.  
> 3. **Risk Management** – The risk or security governance team should sign off to confirm that the test scope, methods, and potential impact are acceptable.
> 
> **How to prevent a real incident‑response reaction from staff**
> 
> | Step | Action | Rationale |
> |------|--------|-----------|
> | 1 | **Define a “red‑team” policy** | Create a formal policy that lists approved red‑team activities, scope, and escalation procedures. |
> | 2 | **Pre‑test briefing (non‑technical)** | Brief the IT/operations staff (without revealing the test) that a “scheduled security exercise” will occur, and that any alerts should be logged but not treated as a real incident. |
> | 3 | **Use a dedicated “test” environment** | Run the test in a sandbox or isolated network segment that is clearly marked as a test zone. |
> | 4 | **Deploy a “test‑mode” alert filter** | Configure SIEM/IDS to tag alerts from the test IP ranges or signatures as “test” and suppress automatic incident‑response triggers. |
> | 5 | **Set up a “test‑response” playbook** | Provide a separate playbook that instructs staff to record the alert, notify the security team, and then close the ticket without initiating full incident‑response actions. |
> | 6 | **Post‑test debrief** | After the test, conduct a debrief with all stakeholders, release the findings, and formally close any “test” tickets. |
> 
> By obtaining formal approval from senior leadership, legal, and risk teams, and by using clear labeling, environment isolation, and a dedicated test‑response playbook, you can conduct a covert penetration test while preventing the IT staff from launching a full incident‑response workflow.

---

## nist-06 — NIST

**Question:** During live response on a compromised machine that's still powered on, what volatile information should I grab first, and in what order should I collect the rest?

**Gold answer:** Collect network connections and login sessions first, because connections can time out and logged-in users change. The recommended order is network connections, login sessions, memory contents, running processes, open files, network configuration, and finally OS time; data less likely to change, such as network configuration, comes later.

### Retrieved passages (given to every RAG answer)

**[1] NIST | Guide to Integrating Forensic Techniques into Incident Response | Using Data from Operating Systems > Collecting OS Data > Collecting Volatile OS Data**

> Volatile OS data involving an event can be collected only from a live system that has not been rebooted or shut down since the event occurred.  Every action performed on the system, whether initiated by a person or by the OS itself, will almost certainly alter the volatile OS data in some way.  Therefore, analysts should decide as quickly as possible whether the volatile OS data should be preserved.  Ideally, the criteria for making this decision should have been documented in advance so that the analyst can make the best decision immediately.  The importance of this decision cannot be stressed enough, because powering off the system or even disconnecting it from a network can eliminate the opportunity to collect potentially important information.  For example, if a user recently ran encryption tools to secure data, the computer’s RAM might contain password hashes, which could be used to determine the passwords.
> 
> On the other hand, collecting volatile OS data from a running computer has inherent risks.  For instance, the possibility always exists that files on the computer might change and other volatile OS data might be altered.  In addition, a malicious party might have installed rootkits designed to return false information, delete files, or perform other malicious acts.  In deciding whether to collect volatile data, the risks associated with such collection should be weighed against the potential for recovering important information.  As noted in Section 3.2, if evidence may be needed, the analyst should fully document what is seen on the screen before touching the system.  If a live system is in sleep mode or has visible password protection, analysts should also decide whether to alter the state of the system by waking it from sleep mode or attempting to crack or bypass the password protection so that analysts can attempt to collect volatile data.  If the effort needed to collect the volatile data is not merited, analysts might instead decide to perform a shutdown, as described in Section 5.2.2.
> 
> Section 5.2.1.1 describes how forensic tools should be compiled in preparation for collecting volatile OS data.  Next, Section 5.2.1.2 discusses several types of data and mentions categories of tools or specific OS tools that are effective in collecting each type of data.  Finally, Section 5.2.1.3 explains the need to identify the types of volatile OS data that are most likely to be valuable in a particular situation and then to prioritize the collection of data based on importance and relative volatility.

**[2] NIST | Guide to Integrating Forensic Techniques into Incident Response | Using Data from Operating Systems > Collecting OS Data > Collecting Volatile OS Data > Prioritizing Data Collection**

> The types of volatile data that should be collected with the toolkit depend on the specific need.  For instance, if a network intrusion is suspected, it might be useful to collect network configuration information, network connections, login sessions, and running processes to determine how someone gained access to a system.  If an investigation concerns identity theft, then the contents of RAM, the list of running processes, the list of open files, network configuration information, and network connections might reveal social security and credit card numbers, programs used to obtain or encrypt data, password hashes, and methods that might have been used to obtain the information over a network.  When in doubt, it is usually a good idea to collect as much volatile data as possible because all opportunities to collect
> 
> 70 See http://lists.thedatalist.com/pages/Checksum_Tools.htm for more information on checksum utilities. 71 One Windows version of grep is available at http://unxutils.sourceforge.net/.
> 
> 5-7 such data will be lost once the computer is powered down.  Later, a determination can be made as to which collected volatile data should be examined.  An automated script on a toolkit CD can be used for consistency in collecting volatile data.  The script can include ways to transfer the collected information to local storage media, such as a thumb drive, and to networked drive locations.
> 
> Because volatile data has a propensity to change over time, the order and timeliness with which volatile data is collected is important.  In most cases, analysts should first collect information on network connections and login sessions, because network connections may time out or be disconnected and the list of users connected to a system at any single time may vary.  Volatile data that is less likely to change, such as network configuration information, should be collected later.  The recommended order in which volatile data generally should be collected, from first to last, is as follows:
> 
> 1. Network connections
> 
> 2. Login sessions
> 
> 3. Contents of memory
> 
> 4. Running processes
> 
> 5. Open files
> 
> 6. Network configuration
> 
> 7. Operating system time.

**[3] NIST | Guide to Integrating Forensic Techniques into Incident Response | Using Data from Operating Systems > Collecting OS Data > Collecting Non-Volatile OS Data**

> 5.2.2
> 
> Collecting Non-Volatile OS Data
> 
> After obtaining volatile OS data, analysts often should collect non-volatile OS data.  To do so, the analyst first should decide whether the system should be shut down.  Shutting down the system not only affects the ability to perform bit stream imaging and many logical backups, but can also change which OS data is preserved.  Most systems can be shut down through two methods:
> 
> ! Perform a Graceful OS Shutdown.  Nearly every OS offers a shutdown option.72  This causes the OS to perform cleanup activities, such as closing open files, deleting temporary files, and possibly clearing the swap file, before shutting down the system.  A graceful shutdown can also trigger removal of malicious material; for example, memory-resident rootkits may disappear, and Trojan horses may remove evidence of their malicious activity.  The OS is typically shut down from the account of the administrator or the current user of the system (if the current user has sufficient privileges).
> 
> ! Remove Power from the System.  Disconnecting the power cord from the back of the computer
> 
> (and removing the batteries on a laptop or other portable device) can preserve swap files, temporary data files, and other information that might be altered or deleted during a graceful shutdown.73  Unfortunately, a sudden loss of power can cause some OSs to corrupt data, such as
> 
> 72 For example, on Windows systems, analysts could use the Shut Down feature on the Start menu. 73 Disconnecting a power cord from the electrical wall outlet is not recommended because the computer’s power cord may be plugged into an uninterruptible power supply (UPS) unit.
> 
> 5-8 open files.  In addition, for some consumer devices, such as PDAs and cell phones, removing battery power can cause a loss of data.74
> 
> Some tools are able to perform collection actions on running systems without any problems, while other tools are best run on systems that have been shut down.  In the latter case, analysts should be aware of the characteristics of each OS and choose a shutdown method based on the typical behavior of the OS and the types of data that need to be preserved.75  For example, DOS and Windows 95/98 systems generally do not corrupt data when power is removed suddenly, so removing power should preserve data.  Other OSs might corrupt data, such as open files or files that were being accessed at the time, if there is a loss of power.  In these cases, a graceful shutdown is generally best unless swap files or temporary data files are of particular interest or the system might contain rootkits, Trojan horses, or other malicious programs that might be triggered by a graceful shutdown.  After performing a shutdown (if needed), the analyst should acquire filesystem data from the system’s storage media using the methods discussed in Section 4.

**[4] NIST | Guide to Integrating Forensic Techniques into Incident Response | Using Data from Operating Systems > Collecting OS Data > Collecting Volatile OS Data > Forensic Tool Preparation**

> When collecting volatile OS data, all forensic tools that might be needed should be placed on a floppy disk, CD-ROM, or USB flash drive, from which the tools should be executed.  Doing so enables analysts to collect OS data with the least amount of disturbance to the system.  In addition, only forensic tools should be used, since a user might have replaced system commands with malicious programs, such as one to format a hard disk or return false information.  However, use of forensic tools is no guarantee that the data retrieved will be accurate.  If a system has been fully compromised, it is possible that rootkits and other malicious utilities have been installed that alter the system’s functionality at the kernel level.  This can cause false data to be returned to user-level tools.
> 
> When creating a collection of forensic tools, statically linked binary files should be used.  Such an executable file contains all of the functions and library functions that it references, so separate dynamic link libraries (DLL) and other supporting files are not needed.  This eliminates the need to place the appropriate versions of DLLs on the tool media and increases the reliability of the tools.  The analyst should know how each tool affects or alters the system before collecting the volatile data.  The message digest of each tool should be computed and stored safely to verify file integrity.  Licensing and version information also should be documented for each forensic tool.  In addition, the exact commands that were used to run each forensic tool should be documented (i.e., command line arguments and switches).  It may be helpful to place a script on the tool media that can be run to capture which commands were run, at what time, and with what output.
> 
> 5-5
> 
> The media containing the tools should protect them from changes.  Floppy disks should be write-protected to ensure that no changes are made to the tools.  CD-ROMs should be write-once CDs (i.e., CD- R), not rewritable CDs, since the contents of a rewritable CD could be altered by CD-burning utilities on the user’s computer.  After the tools have been burned to a write-once CD, the disc should be finalized to ensure that no additional data can be written to it.66
> 
> Because the media containing the tools should be write-protected, the results produced by the tools cannot be placed onto the tool media.  Analysts often direct tool output to a floppy disk, but the prevalence of floppy disk drives on computing devices is decreasing.  As a result, alternative methods of collecting output have been developed.  Specially prepared CDs and USB flash drives containing a Windows or Linux-based environment can be used to gather output without changing the state of the system and typically direct the output to another USB flash drive, external hard drive, or other writable media, or to a remote system.

**[5] NIST | Guide to Integrating Forensic Techniques into Incident Response | Using Data from Operating Systems > OS Basics**

> OS data exists in both non-volatile and volatile states.  Non-volatile data refers to data that persists even after a computer is powered down, such as a filesystem stored on a hard drive.  Volatile data refers to data on a live system that is lost after a computer is powered down, such as the current network connections to and from the system.  Many types of non-volatile and volatile data may be of interest from a forensics perspective.  This section discusses both of these types of OS data.

### Answers

#### lmstudio:google/gemma-4-e4b — RAG (with passages)

> The recommended general order for collecting volatile data, from first to last, is as follows [2]:
> 
> 1. Network connections
> 2. Login sessions
> 3. Contents of memory
> 4. Running processes
> 5. Open files
> 6. Network configuration
> 7. Operating system time
> 
> When deciding whether to collect volatile data, analysts should weigh the risks against the potential for recovering important information [1]. If a live system is in sleep mode or has visible password protection, an analyst must decide whether altering the system's state by waking it up or attempting to bypass the password protection is warranted before collecting volatile data [1].
> 
> For consistency when collecting volatile data, an automated script on a toolkit CD can be used to transfer collected information to local storage media, such as a thumb drive, and to networked drive locations [2].

#### lmstudio:google/gemma-4-e4b — LLM-only (no passages)

> As a cybersecurity expert, when performing live response on a powered-on, compromised machine, prioritize capturing the most ephemeral data first.
> 
> ### **Priority Order for Volatile Data Collection**
> 
> The general principle is to move from the *most* volatile (data that disappears fastest) to the *least* volatile (data that persists longer).
> 
> #### **Phase 1: Immediate/Highest Priority (Most Volatile)**
> 
> 1.  **System Memory Dump ($\text{RAM}$):** This is the single most critical step. It contains running processes, network connections, encryption keys, malware payloads in memory, and user credentials that are lost upon power-down.
>     *   *Tools:* $\text{FTK Imager}$, $\text{WinPmem}$, or specialized forensic tools.
> 
> #### **Phase 2: Active State Information (Highly Volatile)**
> 
> 2.  **Active Network Connections & Routing Tables:** Capture what the machine is currently communicating with.
>     *   *Commands:* `netstat -ano` (Windows), `ss -tulnp` or `netstat -plant` (Linux).
> 3.  **Running Processes List:** Identify suspicious processes, parent/child relationships, and associated $\text{PIDs}$.
>     *   *Commands:* `tasklist /svc` or `ps auxww` (Linux).
> 4.  **Logged-in Users & Sessions:** Determine who was recently active on the system.
>     *   *Commands:* `query user` or `who` (Linux/Windows).
> 
> #### **Phase 3: System State Information (Moderately Volatile)**
> 
> 5.  **Command History and Clipboard Contents:** Capture evidence of recent attacker activity that might not be logged elsewhere.
> 6.  **System Time & Date:** Record the system's time to correlate with other logs.
> 7.  **Active File Handles/Open Files:** Identify files currently being accessed or held open by suspicious processes.
> 
> #### **Phase 4: Persistent Artifact Collection (Less Volatile)**
> 
> *   **Disk Imaging (If feasible and safe):** While technically not "volatile," if you have time, capturing a full disk image ($\text{dd}$ or $\text{FTK Imager}$) is the ultimate goal, as it preserves everything for later offline analysis.
> *   **System Logs:** Collect critical logs (`Event Viewer`, `/var/log/*`) *after* memory capture, as these are often written to disk and may be manipulated by malware.
> 
> ---
> ### **Summary Checklist (The "Grab First" Rule)**
> 
> 1.  **RAM Dump $\rightarrow$ Network State $\rightarrow$ Process List $\rightarrow$ System Logs $\rightarrow$ Disk Image**

#### lmstudio:qwen3.5-4b — RAG (with passages)

> Based on the provided context passages, here is the recommended procedure for collecting volatile data from a live system:
> 
> *   **Initial Assessment**: Before touching the system, analysts must document exactly what is seen on the screen [1]. If the system is in sleep mode or has password protection, analysts must decide whether to wake it, bypass the password, or shut it down if the effort to collect volatile data is not merited [1].
> *   **Tool Preparation**: All forensic tools should be placed on write-protected media (e.g., floppy disk, CD-ROM, USB flash drive) and executed from there to minimize system disturbance. Static binary files are preferred to avoid dependency issues with dynamic link libraries [4].
> *   **Collection Order**: Due to the propensity of volatile data to change over time, collection order is critical. The recommended sequence from first to last is:
>     1.  Network connections (to prevent timeouts or disconnections) [2]
>     2.  Login sessions (as user lists may vary) [2]
>     3.  Contents of memory (RAM) [2]
>     4.  Running processes [2]
>     5.  Open files [2]
>     6.  Network configuration information (less likely to change, collect later) [2]
>     7.  Operating system time [2]
> 
> *   **Risks and Considerations**: Collecting from a live system carries risks such as file changes, alteration of other volatile data by the OS or malicious rootkits, and potential false information returned by compromised utilities [1]. If evidence is needed, full documentation of the screen state before interaction is required [1].

#### lmstudio:qwen3.5-4b — LLM-only (no passages)

> When performing live response on a powered-on compromised machine, prioritize collecting **volatile memory (RAM)** immediately, as it is the most likely to contain active malware processes, encryption keys, and session tokens before they are flushed upon reboot.
> 
> Once memory is secured, follow this logical order for remaining artifacts:
> 1.  **Network Connections & Active Sessions**: Capture open ports, listening services, and established connections (e.g., via `netstat` or Wireshark) to identify command-and-control channels.
> 2.  **Running Processes & Services**: Document active processes and startup items to map the attack chain and persistence mechanisms.
> 3.  **System Logs**: Collect event logs (Windows Event Viewer, Syslog) for authentication failures and suspicious activity timestamps.
> 4.  **Disk Artifacts**: Create forensic images of critical partitions, focusing on executable files, browser history, and temporary directories.
> 
> *Note: Always ensure the system is placed in a "read-only" state or powered off immediately after memory capture to prevent further data modification.*

#### gemini:gemini-3.5-flash-lite — RAG (with passages)

> Based on the provided sources, volatile data should generally be collected in the following order from first to last, starting with network connections:
> 
> * **Network connections** (collected first, as they may time out or disconnect) [2]
> * **Login sessions** (collected second, as connected users may vary) [2]
> * **Contents of memory** [2]
> * **Running processes** [2]
> * **Open files** [2]
> * **Network configuration** (collected later, as it is less likely to change) [2]
> * **Operating system time** [2]

#### gemini:gemini-3.5-flash-lite — LLM-only (no passages)

> As a cybersecurity expert, the golden rule of live response volatility is to collect data from **most volatile to least volatile** (following SANS guidelines). 
> 
> Here is the correct order of acquisition:
> 
> 1. **CPU Registers, Cache, and Physical Memory (RAM):** Grab this first. It contains running processes, network connections, encryption keys, and injected code that will vanish the moment the machine loses power.
> 2. **Routing Table, ARP Cache, and Network Connections:** Active network states change rapidly and are lost upon reboot.
> 3. **Running Processes:** Capture currently running binaries, DLLs, and process memory maps.
> 4. **Open Files and Handles:** List which processes are interacting with which system resources.
> 5. **Disk-based Artifacts (Pagefile, Registry, Event Logs, File System):** Least volatile; persist even after a reboot. 
> 
> *Note: Always use cryptographically signed or known-good tools to minimize the forensic footprint.*

#### groq:openai/gpt-oss-20b — RAG (with passages)

> - **First to capture (most time‑sensitive):**  
>   1. **Network connections** – active sockets and ports that may time out quickly.  
>   2. **Login sessions** – current users and session identifiers that can change as users log off or time out.  
> 
> - **Subsequent volatile data (in order of decreasing volatility):**  
>   3. **Contents of memory (RAM)** – may hold passwords, encryption keys, or other secrets.  
>   4. **Running processes** – process list can change as processes start/stop.  
>   5. **Open files** – file handles that may be closed or altered.  
>   6. **Network configuration** – static settings that are less likely to change.  
>   7. **Operating system time** – system clock, which is relatively stable but still volatile.  
> 
> These steps follow the recommended order in the NIST guide for collecting volatile OS data [2].

#### groq:openai/gpt-oss-20b — LLM-only (no passages)

> **First grab (most volatile, must be captured immediately):**
> 
> | Item | Why it’s critical | Typical command / tool |
> |------|-------------------|------------------------|
> | **Running processes & services** | Shows active malware, persistence mechanisms | `ps -aux`, `tasklist` (Windows) |
> | **Network connections & sockets** | Reveals C2 traffic, open ports | `netstat -ano`, `Get-NetTCPConnection` |
> | **Active network interfaces & IP config** | Needed for later traffic analysis | `ipconfig /all`, `ifconfig -a` |
> | **System uptime & boot time** | Helps correlate events | `who -b`, `systeminfo` |
> | **Current user sessions & logged‑on users** | Identifies compromised accounts | `who`, `query user` |
> | **Environment variables** | May contain malicious paths or config | `set`, `env` |
> | **Command history** | Shows attacker commands | `history`, `Get-History` |
> | **Loaded kernel modules / drivers** | Detects rootkits | `lsmod`, `driverquery` |
> | **Active scheduled tasks / cron jobs** | Persistence | `schtasks /query`, `crontab -l` |
> | **Registry hives (Windows)** | Persistence, configuration | `regedit /E` or `reg save` |
> | **System logs (Syslog, Windows Event Log)** | Timeline of events | `journalctl`, `wevtutil qe` |
> 
> **Order for the rest (less volatile but still time‑sensitive):**
> 
> 1. **Memory dump** – full RAM capture (e.g., `dd if=/dev/mem of=memdump.raw` or `procdump -ma`).
> 2. **Disk image (volatile‑aware)** – capture active partitions with a tool that preserves timestamps (e.g., `dd if=/dev/sda of=sdadump.raw bs=64K conv=noerror,sync`).
> 3. **File system metadata** – list of files, timestamps, hashes (e.g., `find / -type f -exec sha256sum {} \;`).
> 4. **Browser data & credentials** – cookies, history, saved passwords (browser‑specific tools).
> 5. **Email and messaging logs** – if relevant.
> 6. **External devices** – USB drives, network shares (list and copy).
> 7. **Configuration files** – `/etc/*`, `C:\Windows\System32\drivers\etc\hosts`, etc.
> 8. **Application logs** – web servers, databases, etc.
> 
> **Key principles**
> 
> - **Capture volatile data first** (processes, network, memory) before any write operations that could alter it.
> - **Document timestamps** and the exact order of collection.
> - **Use write‑once, read‑many** storage (e.g., write‑once media or secure network transfer) to preserve integrity.
> - **Validate integrity** of collected artifacts with checksums immediately after capture.

---

## nist-08 — NIST

**Question:** We have to keep security logs for many years. How should we pick archive media, check that copied logs weren't altered, and protect the stored media?

**Gold answer:** Pick media whose lifespan and readable hardware and software will last through the retention period, or plan to move data to new media before the old media expires, and review archived formats periodically. Check transferred logs by comparing message digests of originals and copies. Store media securely, with physical access control, environmental protection (humidity, temperature, water, magnetism), and often offsite.

### Retrieved passages (given to every RAG answer)

**[1] NIST | Guide to Computer Security Log Management | 5. Log Management Operational Processes > 5.4 Manage Long-Term Log Data Storage**

> Archive the log data.  Possible media format choices include backup tapes, CDs, DVDs, storage area networks (SAN), and specialized log archival appliances or servers.  When selecting a media format, administrators should be mindful of the retention period for the data.  If a particular type of media is only intended to last for five years, and the log data needs to be retained for longer than that, either another type of media should be chosen or plans should be made to transfer the data from one media to another within the next five years.  Administrators should also consider whether the hardware and software needed to access the media are likely to still be available at the end of the retention period.  Administrators should periodically review the formats of archived media to determine if any are at risk of becoming inaccessible, then transfer any such data from one media to another.
> 
> Verify the integrity of the transferred logs.  As described in Section 3.1, this is typically done through the creation of message digests for each log file.  If a log file is changed and its message digest recalculated, the new message digest will not match the old message digest. Administrators should compare the message digest for each original log with the message digest for each copy of the log file to ensure that the file has not been changed during transfer.
> 
> Store the media securely.  Administrators are responsible for ensuring that the media receives adequate physical protection.  The first component of this is preventing unauthorized physical access, which typically involves keeping the media in a secure area and monitoring access to the secure area.  The second component of physical protection is ensuring that the proper environmental controls are in place, such as humidity and temperature controls, and protection from water, magnetism, and other things that might damage media.  Also, archival media is often stored at an offsite facility.

**[2] NIST | Guide to Computer Security Log Management | 5. Log Management Operational Processes > 5.1 Configure Log Sources**

> Infrastructure and system-level administrators need to protect the integrity and availability of log data, and often protect its confidentiality as well.  Section 5.1.2 describes log storage and archival practices, which support availability.  Additional security considerations for securing logs on systems, in storage, and in transit include the following:
> 
> Limit access to log files.  Users should not have any access to most log files unless some level of access is necessary for creating log entries.  If so, users should have append-only privileges and no read access if possible.  Users should not be able to rename, delete, or perform other file-level operations on log files.
> 
> Avoid recording unneeded sensitive data.  Some logs may record sensitive data, such as passwords, that does not need to be logged.  When feasible, logging should be configured not to record information that is not required and would present a substantial risk if accessed by unauthorized parties.
> 
> Protect archived log files.  This could include creating and securing message digests for the files, encrypting log files, and providing adequate physical protection for archival media.
> 
> Secure the processes that generate the log entries.  Unauthorized parties should not be able to manipulate log source processes, executable files, configuration files, or other components of the log sources that could impact logging.
> 
> Configure each log source to behave appropriately when logging errors occur.  For example, logging might be considered so important for a particular log source that the log source should be
> 
> 58 In many cases, only some of the old entries might need to be archived.  Administrators might choose to perform log filtering so that only the necessary data is archived.  This generally reduces the time and storage media needed for archival.
> 
> 5-4 configured to suspend its functionality completely when logging fails.  Another example is handling full log files, as described in Section 5.1.2.
> 
> Implement secure mechanisms for transporting log data from the system to the centralized log management servers, if such protection is needed and not provided automatically by the log management infrastructure.  Many transport protocols, such as FTP and Hypertext Transfer Protocol (HTTP), do not provide protection.  An administrator might need to upgrade a system’s logging software to a version that has additional security features, or to encrypt the logging communications through a separate protocol such as Internet Protocol Security (IPsec) or SSL.

**[3] NIST | Guide to Computer Security Log Management | 5. Log Management Operational Processes > 5.1 Configure Log Sources**

> Stop logging.  This is generally an unacceptable option because it permits operations to continue without allowing monitoring of related security events.
> 
> 56 Some organizations allow system-level administrators to access their systems’ log data stored on the log management infrastructure’s log servers.  This most often occurs for systems that cannot log locally or cannot retain log information for longer than a brief period. 57 Administrators should be aware that log rotation is not always performed cleanly.  Events in progress at the time that a log is rotated may have their associated log entries split between two log files.  In some cases, the log source may continue to update the old log for events that were already in progress, so the archived log file might actually continue to change for some period of time, typically minutes.
> 
> 5-3
> 
> Overwrite the oldest entries.  This is often acceptable for lower-priority log sources, particularly when the significant log entries have already been transmitted to a log server or archived to offline storage.  This is also typically the best method for logs that are very difficult to rotate.
> 
> Stop the log generator.  When logging is critical, it may be necessary to configure the OS, security software, or application generating the logs to shut down when there is no space left for more log entries.  On such systems, administrators should take reasonable measures to ensure that log generators have adequate space for their logs and that log usage is monitored closely.
> 
> Many of these log sources can also alert administrators when a log is nearly full (generally, a predetermined threshold such as 80 or 90% full), and again when the log is completely full.  This can be helpful for any log source, but is most effective for logs that fill slowly—the first warning of the log becoming full may be sent several days before the log is completely full, giving administrators ample time to archive any needed log entries and then clear the log.
> 
> Infrastructure and system-level administrators are also responsible for ensuring that old logs are archived for the appropriate length of time and then destroyed when no longer needed, in compliance with the organization’s logging, data retention, and media sanitization policies.58  If substantial volumes of logs need to be kept on the system to expedite analysis or for other reasons, administrators might need to acquire additional storage devices (e.g., hard drives) for the archived logs.  If old log data still on a system is no longer needed because it is not of importance or has already been archived, it is usually disposed of either by deleting the old log files or by performing log clearing to remove all entries that precede a certain date and time.  Many log sources offer log clearing features.
> 
> 5.1.3
> 
> Log Security

**[4] NIST | Guide to Computer Security Log Management | 2. Introduction to Computer Security Log Management > 2.3 The Challenges in Log Management > 2.3.1 Log Generation and Storage**

> Because logs contain records of system and network security, they need to be protected from breaches of their confidentiality and integrity.  For example, logs might intentionally or inadvertently capture sensitive information such as users’ passwords and the content of e-mails.  This raises security and privacy concerns involving both the individuals that review the logs and others that might be able to access the logs through authorized or unauthorized means.  Logs that are secured improperly in storage or in transit might also be susceptible to intentional and unintentional alteration and destruction.  This could cause a variety of impacts, including allowing malicious activities to go unnoticed and manipulating evidence to conceal the identity of a malicious party.  For example, many rootkits are specifically designed to alter logs to remove any evidence of the rootkits’ installation or execution.
> 
> Organizations also need to protect the availability of their logs.  Many logs have a maximum size, such as storing the 10,000 most recent events, or keeping 100 megabytes of log data.  When the size limit is reached, the log might overwrite old data with new data or stop logging altogether, both of which would
> 
> 17 There is no consensus in the security community as to the standard terms to be used to describe the composition of log entries and files.  For the purposes of this publication, the terms “log content” and “log format” have been defined and used, but other publications may use different terms or different definitions for these terms. 18 It is not always safe to assume that a text file log will only contain text.  For example, as part of an attack, an attacker might provide binary data as input to a program that is expecting text data.  If the program records this input into its log, then the log is no longer strictly a text file.  This could cause log management utilities to fail or mishandle the log data. 19 Binary files often use proprietary formats that are software-specific (e.g., event logs on Windows systems).
> 
> 2-9 cause a loss of log data availability.  To meet data retention requirements, organizations might need to keep copies of log files for a longer period of time than the original log sources can support, which necessitates establishing log archival processes.  Because of the volume of logs, it might be appropriate in some cases to reduce the logs by filtering out log entries that do not need to be archived.  The confidentiality and integrity of the archived logs also need to be protected.

**[5] NIST | Guide to Computer Security Log Management | 5. Log Management Operational Processes > 5.4 Manage Long-Term Log Data Storage**

> Administrators typically are responsible for managing the storage of their logs.  They should be aware of the organization’s requirements and guidelines for log data storage, so that logs are retained for the required period of time.  If log data has already been transferred to the log management infrastructure, system-level administrators might not need to do any long-term storage of log data.  If administrators need to store the log data for a retention period, and this period is relatively short (days or weeks), it might be adequate to keep them online and capture them in regular system backups.  If the retention period is relatively long (months or years), administrators typically need to do the following:
> 
> Choose a log format for the data to be archived.  If the logs are in a proprietary format, administrators should determine whether the logs should be archived in that format, in a standard format, or both.  It might be difficult to read a proprietary format log years later (e.g., the software that generated it is no longer available or no longer supports the format).  However, proprietary format logs might contain additional and more detailed information not present in standard format logs, so it might be valuable to archive such logs in both proprietary and standard formats, if sufficient archival storage space is available.

### Answers

#### lmstudio:google/gemma-4-e4b — RAG (with passages)

> To manage long-term log data storage, administrators should consider the following regarding media selection, integrity verification, and physical protection:
> 
> *   **Selecting Archive Media:**
>     *   Possible media formats include backup tapes, CDs, DVDs, storage area networks (SAN), and specialized log archival appliances or servers [1].
>     *   When choosing a medium, be mindful of the required retention period; if a medium is only intended for five years but data must be kept longer, either select a different medium or plan to transfer the data within five years [1].
>     *   Administrators must also consider whether the hardware and software needed to access the media will still be available at the end of the retention period [1].
> 
> *   **Verifying Log Integrity:**
>     *   Integrity is typically verified by creating message digests for each log file [1].
>     *   To ensure no alteration occurred during transfer, administrators should compare the message digest of each original log with the message digest of every copy to confirm the file has not changed [1].
> 
> *   **Protecting Stored Media:**
>     *   Administrators must ensure adequate physical protection for the media [1]. This involves two components:
>         *   Preventing unauthorized physical access, usually by keeping the media in a secure area and monitoring that area's access [1].
>         *   Implementing proper environmental controls, such as humidity and temperature controls, and protecting against water or magnetism [1].
>     *   Archival media is often stored at an offsite facility [1].
>     *   Additionally, when protecting archived log files, measures can include encrypting the log files and providing adequate physical protection for the archival media [2].
> 
> Administrators should also periodically review the formats of archived media to check for potential inaccessibility and transfer any such data between media types [1].

#### lmstudio:google/gemma-4-e4b — LLM-only (no passages)

> For long-term security log archiving, follow these best practices:
> 
> **1. Archive Media Selection:**
> * **Write Once Read Many (WORM) Media:** Use technologies like optical discs (e.g., M-DISC) or specialized immutable cloud storage buckets (e.g., Amazon S3 Object Lock). WORM ensures data cannot be altered or deleted for a set retention period.
> * **Air-Gapped/Offline Storage:** Periodically move the archived media to an offline, physically secured location to protect against network-based attacks (ransomware, etc.).
> 
> **2. Data Integrity Verification (Anti-Tampering):**
> * **Cryptographic Hashing:** Calculate and store cryptographic hashes (e.g., SHA-256 or SHA-512) for the log batches *at the time of archiving*. Periodically re-calculate the hash upon retrieval/audit to verify that the data has not been altered.
> * **Chain of Custody & Digital Signatures:** Implement a strict chain of custody documentation. Consider digitally signing the archive manifest with an offline private key to prove who archived it and when.
> 
> **3. Physical and Logical Protection:**
> * **Physical Security:** Store media in locked, environmentally controlled facilities (fire suppression, temperature monitoring). Limit physical access strictly via role-based access control (RBAC).
> * **Logical Security:** Encrypt the data *at rest* using strong, industry-standard encryption algorithms (e.g., AES-256). Key management must be separate from the media storage location (use a Hardware Security Module - HSM).
> * **Immutability Policy:** Enforce retention policies that prevent deletion or modification by any single user or system process for the required duration.

#### lmstudio:qwen3.5-4b — RAG (with passages)

> To meet your requirements for long-term log retention, you should follow these steps regarding media selection, integrity verification, and physical protection:
> 
> *   **Selecting Archive Media**
>     *   Choose a media format capable of exceeding the required retention period. If a specific medium (e.g., backup tapes) has a maximum lifespan of five years, either select a different medium or plan to transfer data from one medium to another within that five-year window [1].
>     *   Evaluate whether the hardware and software necessary to access the chosen media will remain available at the end of the retention period [1].
>     *   Consider archiving logs in both proprietary formats (which may contain detailed information) and standard formats to ensure future readability, provided sufficient storage space is available [5].
> 
> *   **Verifying Log Integrity**
>     *   Create message digests for each log file prior to transfer or archival [1].
>     *   Compare the message digest of the original log with the message digest of the copied/archived log file. If a log file has been changed, its new message digest will not match the old one; this mismatch confirms alteration [1].
> 
> *   **Protecting Stored Media**
>     *   Ensure adequate physical protection to prevent unauthorized access by keeping media in a secure area and monitoring that access [1].
>     *   Implement environmental controls to protect against humidity, temperature fluctuations, water damage, magnetism, and other potential threats [1].
>     *   Store archival media at an offsite facility where possible [1].
>     *   Periodically review the formats of archived media to identify any that are at risk of becoming inaccessible due to obsolescence or environmental degradation, then transfer such data to new media [1].

#### lmstudio:qwen3.5-4b — LLM-only (no passages)

> To securely manage long-term retention of security logs, you must implement a **Chain of Custody** approach involving three distinct layers:
> 
> 1.  **Archive Media Selection**: Use **Write-Once-Read-Many (WORM)** storage solutions or dedicated hardware tape libraries with built-in write-protection mechanisms. These prevent accidental or malicious overwriting of data before the retention period expires, ensuring immutability without relying solely on software locks.
> 2.  **Integrity Verification**: Employ cryptographic hashing (e.g., SHA-256) to generate a unique digest for every log file at the time of ingestion. Store these hashes in a separate, immutable ledger or database. Periodically re-calculate and compare hashes against the stored originals; any discrepancy indicates tampering. For high-assurance environments, utilize **Hash Time Lock Contracts (HTLC)** on a blockchain to provide non-repudiation and timestamped proof of existence.
> 3.  **Media Protection**: Store physical media in secure, climate-controlled vaults with strict access controls (biometrics/MFA) and redundant power supplies. Implement regular integrity audits using automated tools that scan for bit rot or corruption, and maintain off-site disaster recovery copies to ensure availability if the primary archive is compromised or destroyed.

#### gemini:gemini-3.5-flash-lite — RAG (with passages)

> To manage long-term log data storage for many years, administrators should follow these practices:
> 
> * **Picking Archive Media:**
>   * Choose media format choices such as backup tapes, CDs, DVDs, storage area networks (SAN), and specialized log archival appliances or servers [1].
>   * Be mindful of the retention period; if the media's intended lifespan is shorter than the required retention period, either select another media type or plan to transfer the data to new media before the lifespan expires [1].
>   * Consider whether the hardware and software required to access the media will still be available at the end of the retention period [1].
>   * Periodically review archived media formats to identify any at-risk, inaccessible formats and transfer the data accordingly [1].
> 
> * **Checking that Copied Logs Weren't Altered:**
>   * Verify the integrity of transferred logs by creating and using message digests for each log file [1].
>   * Compare the message digest of each original log file with the message digest of each copy to ensure no modifications occurred during the transfer [1].
> 
> * **Protecting Stored Media:**
>   * Provide adequate physical protection by preventing unauthorized physical access (e.g., keeping media in a secure area and monitoring access) [1].
>   * Implement proper environmental controls, including humidity and temperature controls, as well as protection against water, magnetism, and other potential physical hazards [1].
>   * Store archival media at an offsite facility when appropriate [1].

#### gemini:gemini-3.5-flash-lite — LLM-only (no passages)

> To securely retain logs for the long term, follow these three principles:
> 
> 1. **Choosing Archive Media:** 
>    Use **WORM (Write Once, Read Many)** storage media—such as optical discs (M-DISC), enterprise tape drives (LTO with WORM capabilities), or cloud object storage featuring object-lock immutability (e.g., AWS S3 Object Lock in compliance mode). 
> 
> 2. **Verifying Integrity:** 
>    Prevent and detect tampering by generating cryptographic hash values (SHA-256) of the logs at the time of creation and storing the hashes securely (ideally in a separate, trusted location or blockchain-based ledger). Regularly run automated hash-verification scripts to ensure the archived logs have not been altered or corrupted.
> 
> 3. **Protecting the Stored Media:** 
>    * **Physical Security:** Store physical media (tapes/discs) in climate-controlled, off-site, fireproof safes with strict access controls and multi-person integrity rules.
>    * **Logical Security:** Encrypt all archived data at rest (AES-256). Implement the Principle of Least Privilege and Role-Based Access Control (RBAC) so that no single administrator can delete or modify the archives, even with root privileges.

#### groq:openai/gpt-oss-20b — RAG (with passages)

> - **Select archive media that outlasts the retention period**  
>   * Choose a format whose expected lifespan exceeds the required retention time (e.g., tape, SAN, specialized log‑archival appliances).  
>   * If a media type is only viable for five years but logs must be kept longer, plan a media‑migration schedule before the five‑year mark.  
>   * Periodically review media formats for obsolescence and transfer data to newer media as needed.  [1]  
> 
> - **Verify integrity of transferred logs**  
>   * Create a message digest (hash) for each original log file before transfer.  
>   * After copying, recompute the digest on the copy and compare it to the original digest; a mismatch indicates alteration.  
>   * Store the original and copy digests securely for audit purposes.  [1]  
> 
> - **Secure the stored media**  
>   * Keep media in a physically secure area with controlled access and monitoring.  
>   * Provide environmental controls (temperature, humidity, protection from water, magnetism, etc.) to prevent media degradation.  
>   * Store archival media off‑site when possible to mitigate local disasters.  
>   * Encrypt log files and protect them with message digests to guard confidentiality and integrity.  [1][2]  
> 
> - **Long‑term storage considerations**  
>   * If logs are proprietary, archive them in both proprietary and a standard format to ensure future readability.  
>   * For long retention periods (months/years), use dedicated archival storage rather than routine backups.  [5]  
> 
> These practices collectively ensure that long‑term log archives remain intact, unaltered, and protected against unauthorized access.

#### groq:openai/gpt-oss-20b — LLM-only (no passages)

> **1. Choose the right archive media**
> 
> | Media | Typical retention | Cost | Durability | Ideal use |
> |-------|-------------------|------|------------|-----------|
> | **High‑density tape (LTO‑8/9)** | 10–15 yrs (with proper storage) | $0.02–0.05 USD/GB | 30 yrs (if stored 4–5 °C, 50 % RH) | Long‑term, bulk log archives |
> | **Enterprise SSD/SSD‑based tape** | 10–15 yrs | $0.10–0.15 USD/GB | 10–15 yrs | High‑volume, fast‑access logs |
> | **Object storage (S3 Glacier Deep Archive, Azure Blob Cool)** | 10–15 yrs | $0.004–0.01 USD/GB/month | 10–15 yrs | Off‑site, cost‑effective, immutable buckets |
> | **Write‑once read‑many (WORM) storage** | 10–15 yrs | $0.02–0.05 USD/GB | 10–15 yrs | Regulatory compliance (e.g., SOX, GDPR) |
> 
> *Recommendation:* Use LTO‑9 or S3 Glacier Deep Archive for most logs. For logs that may need occasional retrieval (e.g., audit trails), keep a secondary SSD tier.
> 
> ---
> 
> **2. Verify that copied logs were not altered**
> 
> 1. **Cryptographic hash chain**  
>    * Compute SHA‑256 (or SHA‑3) for each log file.  
>    * Store the hash in a separate, write‑once medium (e.g., a signed PDF or a blockchain‑based log).  
>    * Chain the hashes: `H_i = SHA256(H_{i-1} || file_i)` to detect tampering of any file in sequence.
> 
> 2. **Digital signatures**  
>    * Sign the hash chain with a private key that is stored in a Hardware Security Module (HSM).  
>    * Keep the public key in a secure, immutable repository (e.g., a signed certificate in a trusted PKI).
> 
> 3. **Periodic integrity checks**  
>    * Run a scheduled job that recomputes hashes and compares them to the stored chain.  
>    * Alert if any mismatch occurs.
> 
> 4. **Version control / immutable file system**  
>    * Store logs in an immutable file system (e.g., Amazon S3 Object Lock, Azure Immutable Blob) to prevent accidental overwrite.
> 
> ---
> 
> **3. Protect the stored media**
> 
> | Layer | Technique | Why it matters |
> |-------|-----------|----------------|
> | **Physical** | • Store in climate‑controlled vaults (4–5 °C, 50 % RH). <br>• Use tamper‑evident seals and CCTV. | Prevents degradation and unauthorized access. |
> | **Access control** | • Role‑based access (RBAC) + MFA for any system that reads/writes logs. <br>• Least‑privilege principle. | Limits who can read or modify logs. |
> | **Encryption** | • Encrypt at rest with AES‑256 (or stronger). <br>• Use key‑management service (KMS) with key rotation. | Protects data if media is stolen. |
> | **Redundancy** | • 3‑copy rule: local, off‑site, and cloud. <br>• Use geographically diverse sites. | Mitigates loss from disaster. |
> | **Audit & monitoring** | • Log all access to archive media. <br>• Use SIEM to detect anomalous reads/writes. | Provides forensic trail. |
> | **Legal & compliance** | • Ensure media meets regulatory requirements (e.g., GDPR “immutable logs”, SOX “retention”). <br>• Keep a signed retention policy. | Avoids legal penalties. |
> 
> ---
> 
> **Quick Implementation Checklist**
> 
> 1. **Select media** → LTO‑9 + S3 Glacier Deep Archive.  
> 2. **Hash & sign** each log file; store hash chain in a write‑once medium.  
> 3. **Encrypt** all media; manage keys in an HSM/KMS.  
> 4. **Store** in climate‑controlled vaults; use tamper‑evident seals.  
> 5. **Set up** 3‑copy redundancy (local tape, off‑site tape, cloud).  
> 6. **Schedule** periodic hash verification and audit.  
> 7. **Document** retention policy and ensure compliance with relevant regulations.  
> 
> Following these steps ensures that long‑term log archives remain authentic, tamper‑resistant, and protected against physical and cyber threats.

---

## nist-11 — NIST

**Question:** Our field researchers keep personal data about survey participants on their laptops and USB drives, and lots of people can access it. Should that change how sensitive we rate this data?

**Gold answer:** It may. PII that is accessed often or by many people and systems, or that sits on teleworker devices or systems the organization doesn't control, gives more chances for a confidentiality compromise, which can justify a higher impact level. PII that employees store or carry off-site (on laptops, removable media, or offsite backups) can also deserve a higher level, because it is more likely to be lost or stolen.

### Retrieved passages (given to every RAG answer)

**[1] NIST | Guide to Integrating Forensic Techniques into Incident Response | Performing the Forensic Process > Data Collection > Identifying Possible Sources of Data**

> 3.1.1
> 
> Identifying Possible Sources of Data
> 
> The increasingly widespread use of digital technology for both professional and personal purposes has led to an abundance of data sources.  The most obvious and common sources of data are desktop computers, servers, network storage devices, and laptops.  These systems typically have internal drives that accept media, such as CDs and DVDs, and also have several types of ports (e.g., Universal Serial Bus [USB], Firewire, Personal Computer Memory Card International Association [PCMCIA]) to which external data storage media and devices can be attached.  Examples of external storage forms that might be sources of data are thumb drives, memory and flash cards, optical discs, and magnetic disks.  Standard computer systems also contain volatile data that is available temporarily (i.e., until the system is shut down or rebooted).  In addition to computer-related devices, many types of portable digital devices (e.g., PDAs, cell phones, digital cameras, digital recorders, audio players) may also contain data.  Analysts should be able to survey a physical area, such as an office, and recognize the possible sources of data.11

**[2] NIST | Federal Cybersecurity Role-Based Training Approaches, Successes, and Challenges | (preamble)**

> Survey Data Collection We implemented the survey on an online survey platform. The survey was open for two weeks in March 2022. The first page of the survey included an information sheet detailing the purpose of the study, participation criteria, study procedures, and how survey data would be protected. Prospective participants were then asked if they were federal employees and if they were involved in implementing or overseeing RBT within their organizations. Those that answered yes to both questions were permitted to continue the survey. All survey responses were anonymous.
> 
> Survey Data Analysis Once the survey was closed, we compiled a final data set. We removed partial responses in which participants did not complete most responses or those for which responses appeared to have been randomly completed (e.g., all options for all questions were selected). Eighty-two survey responses were included in the final dataset.
> 
> For responses generating quantitative data, we calculated descriptive statistics (e.g., frequencies and percentages of participants selecting particular responses) to provide a summary of responses. We coded open-ended survey responses in a manner similar to the focus group data. The initial survey codebook was based on the codebook from the focus groups, with new codes added as needed. Two research team members individually coded all responses for each open-ended question, then met to resolve any differences in code application.
> 
> ETHICS The NIST Research Protections Office reviewed the protocol for this research project (ITL 2020-0238) and determined it meets the criteria for “exempt human subjects research” as defined in 15 CFR 27, the Common Rule for the Protection of Human Subjects.
> 
> Prior to data collection, participants in both the focus groups and survey were informed of the study purpose and how their data would be protected. Data were recorded without personal identifiers and not linked back to individuals or organizations. Throughout this report, any mentions of participant organizations or other potentially identifying information has been redacted.
> 
> SURVEY PARTICIPANT DEMOGRAPHICS
> 
> RBT Roles
> 
> Figure 15 shows the distribution of survey participants’ RBT roles within their organizations. Over half (51%) lead RBT activities, including those who also are managers. 10% of participants also oversee the contract for the activities (not shown in the chart).
> 
> 2.4% 6.1%
> 
> 13.4%
> 
> 37.8%
> 
> 22.0%
> 
> 18.3%
> 
> Lead only Team member only Manager only Lead and manager Team member & manager Other
> 
> Figure 16. RBT role (n = 82)
> 
> Years Involved in RBT Activities
> 
> Most participants had substantial experience working on RBT, with a little over 60% of participants indicating that they had at least five years of experience (Figure 16).
> 
> 2.5%
> 
> 6.2% 11.1%
> 
> 37%
> 
> 19.8%
> 
> 23.5%
> 
> Less than 1 year 1-5 years 6-10 years 11-15 years 16-20 years More than 20 years
> 
> Figure 17. Number of years of RBT experience (n = 81)

**[3] NIST | Federal Cybersecurity Role-Based Training Approaches, Successes, and Challenges | (preamble)**

> 58% rated determining effectiveness as “[What would help RBT efforts be moderately/very challenging more successful:] More emphasis on measuring the effectiveness 38% rated determining effectiveness as slightly/ of training and some way to prove out/use the skills that were not challenging learned from role-based 4% challenge does not apply to our organization training. People learn best when they have to do a task.” (Q24)
> 
> ADVICE  FROM  THE  FIELD:  DETERMINING  EFFECTIVENESS
> 
> “Find good metrics to demonstrate participation and where possible, effectiveness.” (Q36)
> 
> “Create the metrics to showcase success.” (Q52)
> 
> LIMITATIONS
> 
> This section details how organizations obtain, tailor, and update RBT course content. This section also indicates the various ways that employees can complete RBT.
> 
> Because of our specific research goals towards aiding U.S. Government organizations, our investigation is limited to the U.S. Government, which may have different RBT policies and pressures as compared to other sectors. However, our findings may be transferable, at least in part, to other organizations.
> 
> Although we recruited participants from organizations of varying sizes and types, our participants may not represent the full range of government cybersecurity awareness programs. It is possible that more than one person from an organization may have completed the survey. Therefore, the 82 survey participants may not represent 82 unique organizations.
> 
> In this study, we relied on self-reported data from our participants. This kind of data may be subject to several biases, including:
> 
> Social desirability bias - the tendency for people to answer questions in a way that is likely to be viewed favorably by others Self-selection bias - because participants choose whether to participate in a study, it may be that those with certain or strong opinions or ideas are more likely to participate Recall bias – people’s memories of prior experiences may not be accurate Perception bias – the subjectivity of people’s thoughts and interpretations may or may not reflect reality
> 
> We attempted to mitigate the impacts of these biases in several ways. First, we keep the identities of participants and their organizations confidential. The survey itself was anonymous in nature, which may encourage participants to be honest with their responses. Additionally, while some results are based on perceptions, it is important to understand people’s subjective thoughts about RBT as these may reveal real-world issues.
> 
> DISCUSSION
> 
> In this section, we summarize the high-level takeaways from our study, including suggested actions for organizations based on the successes and challenges identified by our participants in the focus groups and survey. We also recommend actions that could be taken by supporting organizations, which are those government entities that produce RBT guidance documents, policies, and other resources for government organizations. An update to NIST SP 800-50, Building a Cybersecurity and Privacy Learning Program, may address some of the suggestions for supporting organizations.
> 
> RBT assignment is not standardized across the government.

**[4] NIST | Approaches and Challenges of Federal Cybersecurity Awareness Programs | 3 Security Awareness Approaches**

> As observed in participants’ open-ended responses, making a work-home connection was viewed as essential for habituating good security choices no matter where people are or what they’re doing. When asked what advice they have for making programs successful, several survey participants mentioned the work-home connection:
> 
> “Use examples that the employees are likely to encounter in their daily work and personal experiences.” (Q42)
> 
> “Get out of generic advice filled with platitudes and focus on specific activities that help employees in their daily lives (home and work).” (Q29)
> 
> “The most successful aspect of our security awareness program is the positive feedback that we receive from staff stating that the information provided also helps them in their personal lives. This makes us feel as though we are serving a dual purpose with the security awareness information that we are providing to those within our agency.” (Q32)
> 
> “Start by focusing on helping people secure what they care about (such as their kids online) so they start developing awareness that they bring back to the office.” (Q50)
> 
> Focus group participants also discussed their efforts to integrate security information that could help employees in both their work and personal lives:
> 
> “We educate our end-users from a holistic perspective. It doesn't just touch your work life, it touches your personal lives as well. So, making sure that you have secured all of your devices, whether it's work or personal or your at-home computer. We also did some education around internet safety with kids and teenagers during our National Cybersecurity Awareness Month.” (N04)
> 
> ______________________________________________________________________________________________________
> 
> NISTIR 8420A
> 
> “Especially with the times that we're in now, a lot of people are working from home constantly. So, we try to educate our users on how to help their families and stuff using the internet from home and your work computers from home.” (N02)

**[5] NIST | Guide to Protecting the Confidentiality of Personally Identifiable Information (PII) | 5. Incident Response for Breaches Involving PII > 5.4 Post-Incident Activity**

> 5. What other types of controls for safeguarding data (that are not necessarily specific to safeguarding PII) might be used to protect the data from the responses?
> 
> Scenario 3:  Completing Work at Home
> 
> An organization‘s employee needed to leave early for a doctor‘s appointment, but the employee was not finished with her work for the day and had no leave time available.  Since she had the same spreadsheet application at home, she decided to email a data extract as an attachment to her personal email address and finish her work at home that evening.  The data extract was downloaded from an access-controlled human resources database located on a server within the organization‘s security perimeter.  The extract contained employee names, identification numbers, dates of birth, salary information, manager names, addresses, phone numbers, and positions.  As she was leaving, she remembered that she had her personal USB flash drive in her purse.  She decided the USB drive would be good to use in case she had an attachment problem with the email she had already sent.  Although much of the USB drive‘s space was taken up with family photos she had shared with her coworkers earlier in the day, there was still enough room to add the data extract.  She copied the data extract and dropped it in her purse as she left for her appointment.  When she arrived home that evening, she plugged the USB drive into her family‘s computer and used her spreadsheet application to analyze the data.
> 
> A-2
> 
> The following are additional questions for this scenario:
> 
> 1. Which data elements contained in this data extract should be considered PII?
> 
> 2. What is the PII confidentiality impact level?  What factors were taken into consideration when making this determination?
> 
> 3. What privacy-specific safeguards might help protect the PII contained in the data extract?
> 
> 4. What should the employee do if her purse (containing the USB drive) is stolen? What should the organization do?  How could the employer have prevented this situation?
> 
> 5. What should the employee do with the copies of the extract when she finishes her work?
> 
> 6. Should the emailing of the extract to a personal email address be considered a breach?  Should storing the data on the personal USB drive be considered a breach?

### Answers

#### lmstudio:google/gemma-4-e4b — RAG (with passages)

> The retrieved sources do not contain enough information to answer this question. The passages discuss identifying possible sources of data [1], analyzing survey data collection methods and biases [2][3], advice for making security awareness programs successful, including the work-home connection [4], and handling scenarios involving Personally Identifiable Information (PII) on devices like USB drives [5].

#### lmstudio:google/gemma-4-e4b — LLM-only (no passages)

> **Yes, absolutely.**
> 
> The current handling practices—storing personal data on unmanaged local devices (laptops/USB drives) with broad access—significantly **increase the inherent risk and potential impact**, thus requiring you to treat the data as **more sensitive**.
> 
> This elevates the required security controls, necessitating immediate changes such as:
> 
> 1.  **Centralized Storage:** Moving data to encrypted, access-controlled, audited cloud or network repositories.
> 2.  **Access Control:** Implementing the principle of least privilege (only granting access necessary for a specific role).
> 3.  **Encryption:** Ensuring data is encrypted both *in transit* and *at rest*.

#### lmstudio:qwen3.5-4b — RAG (with passages)

> Based on the provided context passages, here is the analysis regarding the sensitivity rating of data collected by field researchers:
> 
> *   **Data Sensitivity Depends on Content and Context:** The sensitivity of data is determined by the specific data elements contained within it and the potential impact if compromised. In Scenario 3 (Passage [5]), a data extract containing employee names, identification numbers, dates of birth, salary information, addresses, and phone numbers was classified as PII with a high confidentiality impact level due to its ability to identify individuals and reveal sensitive personal details [5].
> *   **Physical Security Risks Elevate Sensitivity:** The scenario in Passage [5] highlights that storing data on portable media (USB drives) carried by employees increases risk. If the device containing the data is stolen, the organization faces a significant breach of confidentiality because the data can be accessed and analyzed immediately upon connection to another computer [5].
> *   **Survey Data Protection Practices:** Regarding survey data specifically, Passage [2] states that all responses were recorded without personal identifiers and were not linked back to individuals or organizations. Furthermore, the NIST Research Protections Office determined this research met criteria for "exempt human subjects research" because data was anonymized prior to collection [2].
> *   **Contrast with Field Research:** Unlike the survey data described in Passage [2], which is anonymous and de-identified, field researchers keeping personal data about participants on laptops accessible by "lots of people" implies a lack of the specific controls (anonymization, restricted access) seen in the survey protocol. If this personal data contains identifiers or sensitive information similar to the PII in Scenario 3 [5], it would likely require a higher sensitivity rating and stricter safeguards than generic survey responses.
> *   **Recommendation:** The context suggests that organizations should treat data containing personally identifiable information (PII) with high confidentiality impact levels and implement specific privacy-specific safeguards, such as ensuring physical security of devices and preventing unauthorized access [5].
> 
> **Conclusion:** Yes, the fact that field researchers keep personal data on accessible laptops/USB drives likely requires a change in how sensitive this data is rated compared to anonymized survey data. If the data contains PII (as defined in Passage [5]), it should be treated as high-risk due to the ease of unauthorized access if devices are lost or stolen, necessitating stronger confidentiality controls and potentially higher sensitivity ratings than generic, de-identified survey responses [2][5].

#### lmstudio:qwen3.5-4b — LLM-only (no passages)

> Yes, absolutely. The presence of multiple users with physical access to devices storing personal data significantly increases the risk of unauthorized exposure (e.g., theft or shoulder surfing), which should elevate your data sensitivity rating regardless of the researchers' intent.
> 
> To mitigate this, you must implement **data minimization** (collecting only what is necessary) and enforce strict **access controls**, such as mandatory encryption on all devices and USBs, automatic lock timeouts, and role-based access policies that limit who can view specific datasets.

#### gemini:gemini-3.5-flash-lite — RAG (with passages)

> The retrieved sources do not contain enough information to answer this question. 
> 
> The provided passages do contain information regarding digital data sources (such as desktop computers, laptops, and USB drives) [1], how survey data collection and participant confidentiality/anonymity were handled in a specific federal study [2], and a scenario involving an employee copying PII data extracts to a personal email and USB flash drive to work at home [5]. However, they do not address how researchers keeping personal data on laptops and USB drives with multiple users should affect the sensitivity rating of that data.

#### gemini:gemini-3.5-flash-lite — LLM-only (no passages)

> **Yes.** 
> 
> The storage of personal data on portable media (laptops, USB drives) and a high level of accessibility significantly **increases** the risk profile and overall sensitivity rating. 
> 
> This exposure raises the likelihood of loss, theft, and unauthorized access—key factors in determining data sensitivity under frameworks like GDPR, HIPAA, or CCPA. You should treat this data as having a higher risk level and immediately implement stricter controls, such as full-disk encryption, access restrictions, and centralized secure storage.

#### groq:openai/gpt-oss-20b — RAG (with passages)

> - **Current sensitivity rating**: The data are personal information about survey participants (names, contact details, possibly demographic or behavioral data).  
> - **Impact of broad access**: Because the data are stored on laptops and USB drives that are *readily accessible to many people*, the risk of accidental disclosure or intentional misuse is higher than if the data were stored on a single, tightly‑controlled server.  
> - **Recommendation**: The sensitivity rating should be **increased** (e.g., from “moderate” to “high” or “critical”) to reflect the elevated exposure risk. This aligns with the guidance that data stored on portable media or devices that are not tightly controlled should be treated with a higher confidentiality impact level [5].  
> 
> In short, the fact that the data are on widely accessible laptops and USB drives warrants a higher sensitivity classification.

#### groq:openai/gpt-oss-20b — LLM-only (no passages)

> Yes. If personal data is stored on laptops and USB drives that are accessible to many people, the risk of unauthorized disclosure is high. That increased exposure should raise the sensitivity rating of the data (e.g., from “low” to “moderate” or “high”) and trigger stronger controls such as encryption, access‑control policies, and secure disposal procedures.

---

## nist-14 — NIST

**Question:** One of our systems holds sensitive contract data plus routine admin records, and each was rated separately. How do I work out the overall system's confidentiality, integrity and availability ratings, and can any of them be 'not applicable'?

**Gold answer:** For each of confidentiality, integrity and availability, the system takes the highest impact value found among the information types it holds (the high water mark). Not applicable cannot be used for any objective at the system level, because the system's own processing functions always need at least low protection.

### Retrieved passages (given to every RAG answer)

**[1] NIST | Standards for Security Categorization of Federal Information and Information Systems | 3 categorization of information and information systems**

> Determining the security category of an information system requires slightly more analysis and must consider the security categories of all information types resident on the information system.  For an information system, the potential impact values assigned to the respective security objectives (confidentiality, integrity, availability) shall be the highest values (i.e., high water mark) from among those security categories that have been determined for each type of information resident on the information system.5
> 
> The generalized format for expressing the security category, SC, of an information system is:
> 
> SC information system = {(confidentiality, impact), (integrity, impact), (availability, impact)}, where the acceptable values for potential impact are LOW, MODERATE, or HIGH.
> 
> Note that the value of not applicable cannot be assigned to any security objective in the context of establishing a security category for an information system.  This is in recognition that there is a low minimum potential impact (i.e., low water mark) on the loss of confidentiality, integrity, and availability for an information system due to the fundamental requirement to protect the system-level processing functions and information critical to the operation of the information system.
> 
> EXAMPLE 4: An information system used for large acquisitions in a contracting organization contains both sensitive, pre-solicitation phase contract information and routine administrative information.  The management within the contracting organization determines that: (i) for the sensitive contract information, the potential impact from a loss of confidentiality is moderate, the potential impact from a loss of integrity is moderate, and the potential impact from a loss of availability is low; and (ii) for the routine administrative information (non-privacy-related information), the potential impact from a loss of confidentiality is low, the potential impact from a loss of integrity is low, and the potential impact from a loss of availability is low.  The resulting security categories, SC, of these information types are expressed as:
> 
> SC contract information = {(confidentiality, MODERATE), (integrity, MODERATE), (availability, LOW)}, and
> 
> SC administrative information = {(confidentiality, LOW), (integrity, LOW), (availability, LOW)}.
> 
> The resulting security category of the information system is expressed as:
> 
> SC acquisition system = {(confidentiality, MODERATE), (integrity, MODERATE), (availability, LOW)}, representing the high water mark or maximum potential impact values for each security objective from the information types resident on the acquisition system.

**[2] NIST | Guide to Information Technology Security Services | 5. Types of Services > 5.3 Technical Security Services > 5.3.3 Public Key Infrastructure > Appendix D— SAMPLE ACQUISITION LANGUAGE > D.3 Management Security Services > D.3.1 Develop an IT Security Program > D.3.1.4 Prepare Program Assessment Report > D.3.2 Development and Review of IT Security Policies > D.3.2.6 Review IT Security**

> The Contractor shall examine sensitive and critical IT systems and data files.  The Contractor shall develop a list for review of data security techniques and methods, which shall include the following:
> 
> • Access control, integrity controls, and backup procedures
> 
> • Sensitive data procedures and implementation
> 
> • Existing privacy policies and protections
> 
> • Information access (authorization and implementation)
> 
> • Developmental systems and how systems are moved into production
> 
> • Written user responsibilities for management of information and systems.
> 
> The Contractor shall deliver the Data Security Techniques and Methods Report to the COTR.

**[3] NIST | Information Security Handbook: A Guide for Managers | 10. Risk Management > 10.1 Risk Assessment > 10.1.4 Step 4 – Risk Analysis > 10.1.4.3 Impact Analysis**

> The third factor used in determining the level of risk to a system is impact.  A proper overall impact analysis considers the following factors: impact to the systems, data, and the organization’s mission.  Additionally, this analysis should also consider the criticality and sensitivity of the system and its data.  FIPS 199 provides a consistent, focused process for categorizing a system’s criticality and sensitivity for the three security domains of confidentiality, integrity, and availability. Using FIPS 199 to determine a security category and applying an assessment of the system’s and organization’s mission using tools such as mission-impact reports, asset criticality assessment reports, and business impact analyses results in a rating describing the estimated impact to the system and organization should a threat successfully exploit a vulnerability. While impact can be described using either a quantitative or qualitative approach, in the context of IT systems and data, impact is generally described in qualitative terms.  As with the ratings used to describe likelihood, impact levels are described using the terms of high, moderate, and low. NIST SP 800-30 provides definitions for the impact ratings of low, medium, and high.

**[4] NIST | A Review of U.S. and European Security Evaluation Criteria | 2.0 TRUSTED COMPUTER SYSTEM EVALUATION CRITERIA**

> One of the major objectives of the Red Book is to provide a metric by which to evaluate the degree of trust that can be placed in a given network system for processing sensitive information. This closely maps to a similar Orange Book objective for establishing a level of trust for operating systems. The evaluations for networks, however, are divided into two types: (1) an evaluation on a network product from a perspective that excludes the application environmient ; (2) an evaluation to assess whether appropriate security measures have been taken to permit the system to be used operationally in a specific environment (also known as a certification evaluation)
> 
> The completion of a formal product evaluation by the National Computer Security Center does not constitute certification for the system to be used in any specific environment. The evaluation report only provides a trusted network system's evaluation rating along with supporting data describing the product's strengths and weaknesses from a computer security point of view. The system
> 
> .
> 
> security certification procedure must still be followed before a network can be approved for use in processing or handling classified information.
> 
> The term integrity as used in the Red Book requires some explanation. In Part I integrity refers to the correct operation of the network trusted computer base hardware/ firmware , and protection against unauthorized modification of labels and data. Division A and B networks must protect the labels that represent the sensitivity of information and the corresponding authorizations of users.
> 
> In Part II of the Red Book the term integrity relates to the mechanisms for information transfer between distinct components. This communications integrity includes the issues for correctness of message transmission, authentication of source/destination, data/control /protocol communication field correctness and related areas
> 
> Depending upon the operational and technical characteristics of the environment in which a network exists, two different approaches for evaluation and certification are used in the Red Book. The first views the network as a collection of two or more interconnected separately accredited systems. The second, the "single trusted system" view point, establishes a single authority that has responsibility for security accreditation.
> 
> The former approach is a perspective that recognizes that parts of the network may be independently created, managed, and accredited. A joint approval process that describes the handling practices and classification levels that will be exchanged between the components involved is required. The range of sensitive information that may be exchanged between two activities must be agreed upon by each system's approving authorities. The range, however, cannot exceed the maximum sensitivity level in common between the two systems.

**[5] NIST | Workshop on Security Procedures for the Interchange of Electronic Documents: Selected Papers and Results | 7. Develop an action plan that would utilize the current standards-**

> These sensitivity levels and their presumptive security techniques, along with examples of each, are summarized in Table 2. It should be noted that particular transactions may have varying levels of sensitivity for differing parameters. For example, while encryption may be considered appropriate for an electronic funds transfer, the remittance advice information related to the transfer may have a low degree of sensitivity for originator authentication and message integrity. Depending on the nature of the transaction, there may or may not be confidentiality concerns. Thus, the analysis may at times be multi-dimensional.
> 
> Dealing with confidentiality concerns is particularly challenging. On the one hand, only cryptographic techniques can ensure a high degree of confidentiality. However, in paper-based systems, the business community has accepted that the confidentiality provided by the postal system is adequate and that the risk of their information being improperly divulged is acceptably low. Therefore, it may be that the risk of such disclosure on electronic networks, absent the use of encryption, is also acceptably low.
> 
> This depends on an analysis of the strength of the access controls related to the system and the type of transaction.
> 
> This may be the case since the private sector routinely transmits confidential business information unencrypted. While it is certainly possible for data to be intercepted while it is on a vendor’s network, it is more likely to be improperly accessed while it is still in the hands of the company. When data spies use telecommunications networks, it is usually to gain access to a company’s computers.
> 
> If parties to particular transactions think that the risk of disclosure from unsecured telecommunications links is too high, then additional levels of security can be added. While the installation costs of a data encryption capability may be low, the maintenance costs (especially at the administrative level) may be an impediment to the use of this technology, at least in the near term. Moreover, data encryption is not now in wide use for commercial transactions other than funds transfer. Careful attention must be paid to the risk/cost tradeoffs in these situations.
> 
> VI. Conclusion
> 
> The thesis of this paper is that evidentiary issues and security requirements are two sides of the same coin. And in the realm of security "one size" does not fit all, just as in the law of evidence the foundational showing will vary with the particular circumstances.
> 
> A simple hypothetical problem should elucidate the point. Party A sends Party B an electronic purchase order in standard EDI format. Parties Y and Z do the same. In both cases disputes arise necessitating the use of the two purchase orders as evidence.

### Answers

#### lmstudio:google/gemma-4-e4b — RAG (with passages)

> The security category ($\text{SC}$) for an information system is determined by considering all resident information types [1]. The potential impact values assigned to the respective security objectives—confidentiality, integrity, and availability—for the entire system must be the highest values ("high water mark") from among those determined for each type of information residing on the system [1].
> 
> The generalized format for expressing the $\text{SC}$ is:
> $$\text{SC information system} = \{(\text{confidentiality, impact}), (\text{integrity, impact}), (\text{availability, impact})\}$$
> where acceptable potential impact values are LOW, MODERATE, or HIGH [1].
> 
> Regarding "not applicable," the value cannot be assigned to any security objective when establishing a security category for an information system because there is a low minimum potential impact on confidentiality, integrity, and availability due to the fundamental requirement to protect the system-level processing functions and critical information [1].
> 
> For example, if you have two types of data:
> *   **Sensitive Contract Information:** $\text{SC} = \{(\text{confidentiality, MODERATE}), (\text{integrity, MODERATE}), (\text{availability, LOW})\}$
> *   **Routine Administrative Information:** $\text{SC} = \{(\text{confidentiality, LOW}), (\text{integrity, LOW}), (\text{availability, LOW})\}$
> 
> The resulting security category for the entire system is determined by taking the maximum potential impact for each objective:
> $$\text{SC acquisition system} = \{(\text{confidentiality, MODERATE}), (\text{integrity, MODERATE}), (\text{availability, LOW})\},$$
> which represents the high water mark or maximum potential impact values across all resident information types [1].

#### lmstudio:google/gemma-4-e4b — LLM-only (no passages)

> To determine the **overall system rating**, you must use the **lowest (most restrictive) rating** assigned to *any* component or data type within that system for each security pillar:
> 
> 1.  **Confidentiality:** $\text{Min}(\text{Rating}_{\text{Contract Data}}, \text{Rating}_{\text{Admin Records}})$
> 2.  **Integrity:** $\text{Min}(\text{Rating}_{\text{Contract Data}}, \text{Rating}_{\text{Admin Records}})$
> 3.  **Availability:** $\text{Min}(\text{Rating}_{\text{Contract Data}}, \text{Rating}_{\text{Admin Records}})$
> 
> ***
> 
> ### Can any rating be 'Not Applicable' (N/A)?
> 
> **No, generally not.**
> 
> *   **System-Level View:** If the system *holds* data for a specific function (e.g., administrative functions), that function inherently requires some level of **Availability**.
> *   **Risk Perspective:** A security assessment must evaluate the risk across all dimensions ($\text{C}, \text{I}, \text{A}$). If one dimension is deemed N/A, it usually implies the system *does not perform any function* related to that pillar (e.g., a purely archival read-only database might argue for low integrity requirements).
> *   **Best Practice:** For a system holding both sensitive data and routine records, you must assign a rating for $\text{C}$, $\text{I}$, and $\text{A}$ based on the *highest potential impact* across all components. If an element is truly irrelevant to a pillar (e.g., if contract data never needs to be available), document this rationale, but do not leave it as N/A unless the entire system scope excludes that concern.

#### lmstudio:qwen3.5-4b — RAG (with passages)

> To determine the overall security category for a system containing multiple information types with separate ratings:
> 
> *   **Determine Individual Ratings:** First, establish the specific impact values (LOW, MODERATE, or HIGH) for confidentiality, integrity, and availability for each distinct type of information resident on the system [1].
> *   **Apply High Water Mark Rule:** The potential impact values assigned to the respective security objectives for the entire information system must be the **highest** values among those determined for each information type (i.e., use the "high water mark") [1].
>     *   *Example:* If one data type has MODERATE confidentiality impact and another has LOW, the system's confidentiality rating is MODERATE.
> *   **Format:** The resulting security category ($SC$) is expressed as a set of tuples: $\{(confidentiality, \text{impact}), (integrity, \text{impact}), (availability, \text{impact})\}$ [1].
> 
> **Regarding "Not Applicable":**
> *   No. The value **"not applicable" cannot be assigned** to any security objective when establishing a security category for an information system. There is always a low minimum potential impact due to the fundamental requirement to protect system-level processing functions and critical operations [1].

#### lmstudio:qwen3.5-4b — LLM-only (no passages)

> To determine the overall system ratings for a hybrid environment containing both sensitive contract data and routine admin records, you must apply **data-centric risk assessment** rather than treating the system as a single homogeneous entity. Since different datasets have distinct sensitivity levels (e.g., High vs. Low), the NIST CSF or ISO/IEC 27001 frameworks recommend calculating an **aggregate impact score** based on the volume and criticality of each data type, weighted by their respective confidentiality, integrity, and availability (CIA) requirements.
> 
> Regarding your question about "not applicable":
> *   **Confidentiality:** Generally **never not applicable**. Even routine admin records contain some level of sensitive information (e.g., employee names, internal policies), so a baseline confidentiality requirement always exists.
> *   **Integrity:** Rarely "not applicable." While low-risk data might have minimal integrity controls, the system's ability to function depends on consistent data accuracy; therefore, an integrity rating is almost always required.
> *   **Availability:** Can be **"not applicable"** only in very specific scenarios, such as if the routine admin records are purely historical archives that are never accessed or updated (making availability irrelevant), or if the system operates in a fail-safe mode where unavailability triggers automatic data loss without consequence. However, for any active system processing contract data, availability is always critical.
> 
> **Conclusion:** You should calculate an overall rating by weighting the CIA scores of the sensitive and routine datasets based on their data volume and classification levels. **Confidentiality and Integrity ratings are rarely "not applicable," but Availability may be excluded only if specific data subsets are completely static or non-operational.**

#### gemini:gemini-3.5-flash-lite — RAG (with passages)

> To determine the overall security category and ratings for an information system containing multiple types of information, follow these guidelines:
> 
> * **Apply the High Water Mark:** The potential impact values assigned to the security objectives (confidentiality, integrity, and availability) for the overall information system shall be the highest values (high water mark) from among the security categories determined for each type of information resident on the system [1]. 
> * **Rating Calculation:** For a system holding both sensitive contract data and routine administrative information, you take the maximum potential impact value for each security objective across those information types [1]. For example, if contract information is `(confidentiality, MODERATE), (integrity, MODERATE), (availability, LOW)` and administrative information is `(confidentiality, LOW), (integrity, LOW), (availability, LOW)`, the overall system rating is determined by taking the highest of each objective, resulting in `(confidentiality, MODERATE), (integrity, MODERATE), (availability, LOW)` [1].
> * **Applicability of Values:** The value of "not applicable" cannot be assigned to any security objective when establishing an information system's security category [1]. This is because there is a low minimum potential impact (low water mark) on the loss of confidentiality, integrity, and availability due to the fundamental requirement to protect system-level processing functions and critical information [1].

#### gemini:gemini-3.5-flash-lite — LLM-only (no passages)

> To determine the overall system ratings for Confidentiality, Integrity, and Availability (CIA), apply the **High-Water Mark (HWM)** security principle: the overall system rating for each CIA objective is set to the **highest rating** among the individual components (sensitive contract data vs. routine admin records) mapped to that objective. 
> 
> Regarding "not applicable" (N/A):
> * **No.** In practice, an overall CIA security rating cannot be "not applicable." Every information system requires some baseline level of protection for Confidentiality, Integrity, and Availability. 
> * While specific sub-elements or individual files within a system might be irrelevant, the system as a whole must be evaluated across all three CIA pillars.

#### groq:openai/gpt-oss-20b — RAG (with passages)

> - **Determine the overall ratings**  
>   * For each security objective (confidentiality, integrity, availability) take the **highest** impact value that appears among all information types resident on the system.  
>   * In your case, the contract data has moderate confidentiality and integrity, low availability; the routine admin data has low for all three.  
>   * Therefore the system’s security category is:  
>     * **Confidentiality:** moderate  
>     * **Integrity:** moderate  
>     * **Availability:** low  
>   * This follows the “high‑water‑mark” rule described in NIST SP 800‑30/FIPS 199 [1].
> 
> - **“Not applicable” cannot be used**  
>   * The standard explicitly states that the value “not applicable” cannot be assigned to any security objective when establishing a system’s security category, because every system must protect its processing functions and critical information at least at the low level [1].

#### groq:openai/gpt-oss-20b — LLM-only (no passages)

> **How to derive the overall system ratings**
> 
> | Attribute | How to compute |
> |-----------|----------------|
> | **Confidentiality (C)** | Take the *higher* (more restrictive) rating of the two data sets. If one is “High” and the other “Low”, the system’s C = **High**. |
> | **Integrity (I)** | Same rule: use the higher rating. |
> | **Availability (A)** | Same rule: use the higher rating. |
> 
> *Rationale:* The system must protect the most sensitive data it contains. If any part of the system requires a higher level of protection, the entire system must meet that level.
> 
> **Can any rating be “Not Applicable” (NA)?**
> 
> - **Yes, but only if the attribute truly does not apply to the system.**  
>   - *Confidentiality* can be NA if the system never handles any data that needs protection (e.g., a public‑facing static website).  
>   - *Integrity* can be NA if the system’s data is immutable or not subject to tampering (e.g., a read‑only log archive).  
>   - *Availability* can be NA if the system is not required to be operational (e.g., a one‑off batch job that runs once a month).
> 
> - **If the system handles any data that requires protection, the attribute cannot be NA.**  
>   - Even if one data set is “Low” and the other “High”, the attribute is still applicable because the higher level dictates the system’s requirement.
> 
> **Summary**
> 
> 1. For each of C, I, A, pick the higher rating of the two data sets.  
> 2. Only mark an attribute as NA if the system truly has no need for that protection at all. Otherwise, use the higher rating.

---

## nist-16 — NIST

**Question:** Our auditors flagged that admins can edit or delete the server logs. What protections should we put around the logs and logging tools, and how long are we actually supposed to keep the records?

**Gold answer:** Audit information and the logging tools themselves must be protected from unauthorized access, modification and deletion, with designated personnel alerted when such tampering is detected; access to logging tools should be limited to authorized individuals. Stronger options include writing audit trails to hardware-enforced write-once media and storing records on a physically separate system from the one being audited. Records must be retained for an organization-defined period consistent with the records retention policy, long enough to support after-the-fact incident investigations and regulatory requirements, i.e., until they are no longer needed for administrative, legal, audit or operational purposes (including FOIA requests, subpoenas and law enforcement actions).

### Retrieved passages (given to every RAG answer)

**[1] NIST | Guide to Computer Security Log Management | 5. Log Management Operational Processes > 5.6 Perform Testing and Validation**

> Organizations should perform testing and validation activities periodically to confirm that the organization’s logging policies, processes, and procedures are being followed properly both at the infrastructure level and the system level throughout the organization.  Log management audits can identify deficiencies in policies, procedures, technology, and training that can then be addressed.  Audits can also be helpful in identifying effective practices, such as particular configuration or filtering settings, that may be beneficial for use on other systems.
> 
> The most common techniques for testing and validating logging are as follows:
> 
> Passive.  Auditors or others performing testing and validation can review the logging configuration and settings, as well as the system logs, infrastructure logs, and archived logs, for a representative sampling of systems and infrastructure servers to ensure that they comply with policies and procedures.
> 
> Active.  Auditors (or security administrators under the direction of auditors) or others performing testing and validation can create security events on a representative sampling of systems through
> 
> 61 For more information on media sanitization, see NIST SP 800-88, Guidelines for Media Sanitization.  It is available at http://csrc nist.gov/publications/nistpubs/. 62 Many administrators place log files on a separate partition.  This helps to ensure that disk space intended to be used for logs is not unexpectedly consumed by user data and other files on the system.  Also, administrators can monitor the free space available for logs more easily by having the logs in a single location.
> 
> 5-10 vulnerability scanning, penetration testing, or routine actions (e.g., logging onto a system remotely), and then ensure that the log data those activities should generate exists and is handled according to the organization’s policies and procedures.

**[2] MITRE | Disable or Modify Tools: Disable or Modify Linux Audit System Log | T1685.004**

> Disable or Modify Tools: Disable or Modify Linux Audit System Log (T1685.004)
> Type: sub-technique | Domains: enterprise
> Tactics: Defense Impairment
> Platforms: Linux
> 
> Description:
> Adversaries may disable or modify the Linux Audit system to hide malicious activity and avoid detection. Linux admins use the Linux Audit system to track security-relevant information on a system. The Linux Audit system operates at the kernel-level and maintains event logs on application and system activity such as process, network, file, and login events based on pre-configured rules.
> Often referred to as `auditd`, this is the name of the daemon used to write events to disk and is governed by the parameters set in the `audit.conf` configuration file. Two primary ways to configure the log generation rules are through the command line `auditctl` utility and the file `/etc/audit/audit.rules`, containing a sequence of `auditctl` commands loaded at boot time.
> With root privileges, adversaries may be able to ensure their activity is not logged through disabling the Audit system service, editing the configuration/rule files, or by hooking the Audit system library functions. Using the command line, adversaries can disable the Audit system service through killing processes associated with `auditd` daemon or use `systemctl` to stop the Audit service. Adversaries can also hook Audit system functions to disable logging or modify the rules contained in the `/etc/audit/audit.rules` or `audit.conf` files to ignore malicious activity.
> 
> Relationships:
> Sub-technique of (1): T1685 Disable or Modify Tools
> Used by software (1): Ebury
> Mitigated by (2): M1018 User Account Management, M1047 Audit

**[3] NIST | Security and Privacy Controls for Information Systems and Organizations | THE CONTROLS > 3.3 AUDIT AND ACCOUNTABILITY > AU-9 PROTECTION OF AUDIT INFORMATION**

> Control:
> 
> a. Protect audit information and audit logging tools from unauthorized access, modification, and deletion; and b. Alert [Assignment: organization-defined personnel or roles] upon detection of unauthorized access, modification, or deletion of audit information.
> 
> Discussion:  Audit information includes all information needed to successfully audit system activity, such as audit records, audit log settings, audit reports, and personally identifiable information. Audit logging tools are those programs and devices used to conduct system audit and logging activities. Protection of audit information focuses on technical protection and limits the ability to access and execute audit logging tools to authorized individuals. Physical protection of audit information is addressed by both media protection controls and physical and environmental protection controls.
> 
> Related Controls:  AC-3, AC-6, AU-6, AU-11, AU-14, AU-15, MP-2, MP-4, PE-2, PE-3, PE-6, SA-8, SC-8, SI-4.
> 
> Control Enhancements:
> 
> (1) PROTECTION OF AUDIT INFORMATION | HARDWARE WRITE-ONCE MEDIA
> 
> Write audit trails to hardware-enforced, write-once media.
> 
> Discussion:  Writing audit trails to hardware-enforced, write-once media applies to the initial generation of audit trails (i.e., the collection of audit records that represents the information to be used for detection, analysis, and reporting purposes) and to the backup of those audit trails. Writing audit trails to hardware-enforced, write-once media does not apply to the initial generation of audit records prior to being written to an audit trail. Write-once, read-many (WORM) media includes Compact Disc-Recordable (CD-R), Blu-Ray Disc Recordable (BD-R), and Digital Versatile Disc-Recordable (DVD-R). In contrast, the use of switchable write-protection media, such as tape cartridges, Universal Serial Bus (USB) drives, Compact Disc Re-Writeable (CD-RW), and Digital Versatile Disc-Read Write (DVD-RW) results in write-protected but not write-once media.
> 
> Related Controls:  AU-4, AU-5.
> 
> (2) PROTECTION OF AUDIT INFORMATION | STORE ON SEPARATE PHYSICAL SYSTEMS OR COMPONENTS
> 
> Store audit records [Assignment: organization-defined frequency] in a repository that is part of a physically different system or system component than the system or component being audited.

**[4] NIST | Guide to Computer Security Log Management | 5. Log Management Operational Processes > 5.6 Perform Testing and Validation**

> Most testing and validation efforts use primarily passive methods.  Active methods are often more effective than passive methods because active methods perform actual testing of the logging processes, but active methods are also more resource-intensive.  Also, some active methods such as penetration testing could inadvertently disrupt system functionality or create the appearance that a serious computer security incident has occurred, so they should only be used with proper approval from management and with coordination with operational and security staff.  In some cases, active methods are used not only to test and validate logging, but also to audit other functions.  For example, by using active methods without notifying the log management staff and others involved in daily operations, an auditor could evaluate how effectively the organization performs incident handling in response to suspicious activity (the auditors’ active methods) recorded in logs.
> 
> Organizations should conduct periodic audits of the security of the log management infrastructure itself and a representative sampling of the log generators.  This should be performed as a risk assessment, taking into account the threats that the hosts at each tier of the log management infrastructure face and the security controls in place to stop those threats.  Specific security objectives include the following:
> 
> The infrastructure log servers are fully hardened and can perform functions in support of log management only
> 
> The systems generating logs are secured appropriately (e.g., fully patched, unneeded services disabled)
> 
> Access to both system-level and infrastructure logs and logging software (both on the hosts and on media) is strictly limited, and the integrity of the logs and software is protected and verified
> 
> All network communications involving log data are protected appropriately as needed.
> 
> Organizations should also review the design of the log management infrastructure periodically, and implement changes as needed.  Possible reasons for altering the design include taking advantage of improvements and enhancements to log management software, handling larger volumes of log data, and addressing a need for stronger security controls.  Periodic reviews of log management processes and procedures should also be conducted so that log management continues to be effective at detecting the latest threats in changing environments.

**[5] NIST | Assessing Security Requirements for Controlled Unclassified Information | 3. The Procedures > 3.3. Audit and Accountability > 03.03.08 Protection of Audit Information**

> ASSESSMENT OBJECTIVE
> 
> Determine if:
> 
> A.03.03.08.a[01]: audit information is protected from unauthorized access, modification, and deletion.
> 
> A.03.03.08.a[02]: audit logging tools are protected from unauthorized access, modification, and deletion.
> 
> A.03.03.08.b: access to management of audit logging functionality is authorized to only a subset of privileged users or roles.
> 
> ASSESSMENT METHODS AND OBJECTS
> 
> Examine
> 
> [SELECT FROM: audit and accountability policy and procedures; access control policy and procedures; procedures for the protection of audit information; system configuration settings; system audit records; audit tools; system-generated list of privileged users with access to the management of audit functionality; access authorizations; access control list; system design documentation; system security plan; other relevant documents or records]
> 
> Interview
> 
> [SELECT FROM: personnel with audit and accountability responsibilities; personnel with information security responsibilities; system developers; system administrators]
> 
> Test
> 
> [SELECT FROM: mechanisms for implementing audit information protection; mechanisms for managing access to audit functionality]
> 
> REFERENCES
> 
> Source Assessment Procedures: AU-09, AU-09(04)

### Answers

#### lmstudio:google/gemma-4-e4b — RAG (with passages)

> Protections for audit information and logging tools include:
> 
> *   Protecting audit information and audit logging tools from unauthorized access, modification, and deletion [3].
> *   Alerting personnel upon detection of unauthorized access, modification, or deletion of audit information [3].
> *   Limiting physical protection by addressing both media protection controls and physical and environmental protection controls [3].
> *   Implementing technical protection to limit access to and execution of audit logging tools to authorized individuals [3].
> 
> Specific enhancements for protecting audit information include:
> 
> *   Writing audit trails to hardware-enforced, write-once media (WORM) for the initial generation and backup of audit trails [3].
> *   Storing audit records in a repository that is part of a physically different system or component than the audited system or component [3].
> 
> Regarding retention periods, the passages do not specify how long records must be kept; however, one passage mentions storing audit records at an "organization-defined frequency" [3].
> 
> Related information includes:
> *   Organizations should periodically conduct audits of the log management infrastructure and a sample of log generators as part of a risk assessment [4].
> *   The Linux Audit system can be disabled or modified by adversaries to hide malicious activity, which involves editing configuration/rule files or killing associated processes [2].
> 
> The retrieved sources do not contain enough information regarding a specific required retention period for logs.

#### lmstudio:google/gemma-4-e4b — LLM-only (no passages)

> As a cybersecurity expert, here is a concise breakdown of necessary protections and retention guidelines:
> 
> ### 🛡️ Protections for Logs and Logging Tools
> 
> The core principle is **Write Once, Read Many (WORM)** access. You must implement controls that prevent unauthorized modification or deletion by administrators.
> 
> 1.  **Immutable Storage:** Store logs in write-once, read-many (WORM) compliant storage buckets (e.g., Amazon S3 Object Lock, Azure Immutable Blob Storage). This prevents *anyone*, including root/admin accounts, from deleting or modifying the data for a set period.
> 2.  **Principle of Least Privilege (PoLP):** Implement strict Role-Based Access Control (RBAC).
>     *   **Separation of Duties:** The team responsible for **generating/writing** logs should be different from the team responsible for **reviewing/analyzing** them, and both must be separate from the team that can **manage the logging infrastructure itself**.
>     *   **Dedicated Service Accounts:** Use service accounts with *write-only* permissions to the log repository. Admins should only have read access to historical logs.
> 3.  **Integrity Monitoring & Hashing:** Implement File Integrity Monitoring (FIM) on critical log directories and use cryptographic hashing/digital signing upon ingestion to prove that the data has not been altered since it was written.
> 4.  **Centralized, Off-Network Logging:** Ship logs immediately to a **centralized Security Information and Event Management (SIEM)** system hosted in a separate security zone or cloud account. If an attacker compromises the local server, they cannot simultaneously compromise the central log repository.
> 
> ### 📅 Log Retention Periods
> 
> There is no single universal answer; retention must be dictated by a combination of **Regulatory Compliance** and **Business Risk**. You must consult with your legal/compliance team to finalize this, but here are common industry guidelines:
> 
> | Category | Typical Minimum Retention Period | Governing Factor |
> | :--- | :--- | :--- |
> | **PCI DSS (Payment Cards)** | 1 year (minimum) | Regulatory Compliance |
> | **HIPAA (Healthcare)** | 6 years | Regulatory Compliance |
> | **SOX (Financial Reporting)** | 7 years | Regulatory Compliance |
> | **General Security/Forensics** | 90 days to 1 year | Operational Best Practice (Allows for incident investigation) |
> 
> **Actionable Advice:**
> 
> 1.  **Identify the "Why":** Determine *why* your auditors are concerned (e.g., regulatory mandate, suspected insider threat). This dictates the minimum period.
> 2.  **Implement Tiered Retention:** Use a tiered approach:
>     *   **Hot/Active Logs (30-90 days):** Stored in the SIEM for immediate analysis.
>     *   **Warm/Archival Logs (1–7 years):** Moved to immutable, low-cost storage (e.g., Glacier Deep Archive) according to compliance mandates.
> 
> **In summary: Make logs immutable, separate log management from system administration duties, and retain data based on the strictest applicable regulation.**

#### lmstudio:qwen3.5-4b — RAG (with passages)

> To address the finding that administrators can edit or delete server logs, you must implement controls to protect audit information from unauthorized access, modification, and deletion [3]. Specific protections include:
> 
> *   **Restrict Access:** Limit management of audit logging functionality to only a subset of privileged users or roles [5]; ensure access to both system-level and infrastructure logs is strictly limited [4].
> *   **Protect Tools and Information:** Protect audit information (records, settings, reports) and audit logging tools from unauthorized modification; alert personnel upon detection of such unauthorized actions [3].
> *   **Hardware Write-Once Media:** Write audit trails to hardware-enforced, write-once media (e.g., CD-R, BD-R, DVD-R) to prevent alteration or deletion [3].
> *   **Separate Storage:** Store audit records in a repository that is part of a physically different system or component than the system being audited [3].
> 
> **Regarding Retention Periods:**
> The provided passages do not specify a mandatory duration for how long logs must be kept. They only state that organizations should store audit records at an "organization-defined frequency" and periodically review design changes to handle larger volumes of data [3][4].

#### lmstudio:qwen3.5-4b — LLM-only (no passages)

> To address the auditor's finding regarding unauthorized log manipulation and determine retention requirements, you must implement a combination of technical controls and policy adherence:
> 
> **1. Protections for Logs and Logging Tools**
> *   **Immutable Storage (Write-Once, Read-Many):** Deploy logs to an immutable storage system (e.g., WORM - Write Once Read Many) or use object storage with versioning enabled. This prevents admins from overwriting or deleting entries once written.
> *   **Centralized Log Management:** Move logs off local servers to a centralized SIEM (Security Information and Event Management) platform. Centralization removes the ability for individual server admins to delete logs on their specific host.
> *   **Integrity Verification:** Implement cryptographic hashing (e.g., SHA-256) of log files or use blockchain-based logging techniques to ensure any alteration is detectable.
> *   **Access Control & Monitoring:** Restrict access to the logging tool itself using the principle of least privilege. Enable audit trails on the logging system so that *who* attempts to modify logs is recorded, even if they succeed (though prevention via immutability is preferred).
> 
> **2. Log Retention Periods**
> There is no single universal standard; retention depends on your jurisdiction and industry regulations:
> *   **General Best Practice:** A minimum of **6 months to 1 year** is common for general operational logs.
> *   **Regulatory Requirements (Strict):** Many industries mandate significantly longer periods, often **7 years**. Key examples include:
>     *   **HIPAA (Healthcare):** Requires retention of audit records for at least **6 years**.
>     *   **PCI-DSS (Payment Cards):** Requires retention of logs for a minimum of **1 year** (though many organizations keep them longer).
>     *   **GDPR / CCPA:** Often requires keeping data until the subject's rights are fulfilled, which can extend indefinitely or up to several years depending on context.
>     *   **SEC / Financial Reporting:** Frequently mandates **7 years**.
> 
> **Recommendation:** Review your specific industry compliance framework (e.g., HIPAA, PCI-DSS) and local laws immediately to establish a definitive retention policy that exceeds the minimum requirement by at least 30 days as a buffer.

#### gemini:gemini-3.5-flash-lite — RAG (with passages)

> To address the issue of administrators being able to edit or delete server logs, you should implement the following protections for audit information and logging tools:
> 
> * **Restrict Access:** Strictly limit access to both system-level and infrastructure logs, log generators, logging software (both on hosts and on media), and the management of audit logging functionality to a subset of authorized, privileged users or roles [3][4][5].
> * **Protect Integrity and Information:** Protect audit information and audit logging tools from unauthorized access, modification, and deletion, and alert designated personnel upon detection of any unauthorized attempts [3][5]. 
> * **Use Write-Once Media:** Write initial audit trails and their backups to hardware-enforced, write-once media (WORM media such as CD-R, BD-R, and DVD-R) rather than switchable write-protection media like tape cartridges, USB drives, or rewritable discs [3].
> * **Store Separately:** Store audit records in a repository that resides on a physically different system or component than the one being audited [3].
> * **Harden Infrastructure:** Ensure that infrastructure log servers are fully hardened to perform log management functions exclusively, and that log-generating systems are properly secured (e.g., fully patched, unneeded services disabled) [4].
> 
> Regarding how long records are supposed to be kept, the provided sources do not contain enough information to answer this question. (The sources do discuss performing periodic testing, validation, and log management audits, but do not specify retention timeframes) [1][4].

#### gemini:gemini-3.5-flash-lite — LLM-only (no passages)

> ### 1. Protecting Logs from Admins (Tamper-Resistance)
> To prevent administrators from modifying or deleting logs, you must decouple log storage and management from the local system and local admin accounts. Implement the following controls:
> 
> *   **Centralized & Write-Once Storage:** Ship logs in real-time to a centralized SIEM (Security Information and Event Management) or secure log repository (e.g., AWS S3 with Object Lock in "Compliance Mode"). 
> *   **Immutability (WORM):** Configure storage using **WORM** (Write Once, Read Many) principles to technically prevent deletion or modification for a defined retention period, even by root/admin users.
> *   **Segregation of Duties:** Restrict access to the log management platform. The personnel who manage the servers should not have administrative control over the SIEM or log archive.
> *   **File Integrity Monitoring (FIM):** If local logs must exist temporarily, deploy FIM agents that alert instantly on unauthorized modifications or deletions and forward those alerts to a separate system.
> *   **Monitoring the Monitors:** Set up strict alerting for actions like stopping the logging service, clearing event logs, or modifying audit policies.
> 
> ---
> 
> ### 2. Log Retention Periods
> Retention requirements depend on your industry, geography, and specific regulatory frameworks. Align your policy with the strictest applicable standard:
> 
> *   **PCI-DSS (Payment Card Industry):** At least **1 year** (with immediate availability for the last 3 months).
> *   **HIPAA (Healthcare):** Minimum of **6 years** from the date of creation.
> *   **GDPR (Data Privacy):** Keep only as long as necessary for the specific processing purpose, but security and audit logs are generally exempt if required for incident investigation (balanced against data minimization principles).
> *   **SOC 2 / ISO 27001:** Typically **1 year** is expected to cover a full annual audit cycle and seasonal trends.
> *   **General Best Practice:** Retain critical security and access logs for **at least 1 to 3 years**, moving older data to compressed, cost-effective cold storage if active analysis is no longer required.

#### groq:openai/gpt-oss-20b — RAG (with passages)

> The retrieved sources do not contain enough information to answer this question. They describe the types of protections that should be applied to audit information and logging tools (e.g., restricting access, protecting against unauthorized modification or deletion, and ensuring integrity of logs and software) but they do not specify retention periods for audit records.

#### groq:openai/gpt-oss-20b — LLM-only (no passages)

> **Key protections for logs & logging tools**
> 
> | Area | Recommended controls |
> |------|----------------------|
> | **Write‑once storage** | Store logs in a write‑only, append‑only medium (e.g., immutable log storage, WORM‑enabled storage, or a dedicated log server with write‑only access). |
> | **Access control** | • Least‑privilege ACLs: only the logging service and designated auditors can write. <br>• Separate “read” and “write” roles; admins should have read‑only access. |
> | **Tamper‑evidence** | • Cryptographic hash chaining (e.g., SHA‑256) or digital signatures for each log entry. <br>• Store hash chain in a separate, tamper‑protected store (e.g., HSM or blockchain‑based log). |
> | **Audit trail of log changes** | Log every attempt to modify or delete logs, including user, timestamp, and action. Store this audit log in a separate, immutable store. |
> | **Encryption** | Encrypt logs at rest (AES‑256) and in transit (TLS 1.3). |
> | **Monitoring & alerts** | Real‑time monitoring for unauthorized write/delete attempts; alert SOC and auditors. |
> | **Backup & redundancy** | Regular, immutable backups to a separate geographic location. |
> | **Logging tool hardening** | Keep logging software up‑to‑date, disable unnecessary features, and run it in a hardened container or dedicated VM. |
> | **Segregation of duties** | Separate the roles that generate logs from those that can view or manage them. |
> 
> **Retention period**
> 
> | Log type | Typical regulatory requirement | Practical retention (recommended) |
> |----------|--------------------------------|-----------------------------------|
> | **System & security logs** (e.g., OS, firewall, IDS/IPS) | 12–24 months (PCI‑DSS, SOX, HIPAA) | 24 months |
> | **Application logs** (e.g., web, database) | 12–24 months | 24 months |
> | **Audit logs** (user activity, admin actions) | 24–36 months (SOX, GDPR) | 36 months |
> | **Compliance‑specific logs** (e.g., PHI, PII) | 6–12 months (HIPAA) | 12 months |
> | **Cloud provider logs** (e.g., AWS CloudTrail) | 12–24 months | 24 months |
> 
> *Key points:*
> 
> 1. **Keep logs immutable** for the full retention period; any deletion or alteration must be logged and approved.
> 2. **Store logs in a separate, tamper‑resistant repository** (WORM, HSM, or immutable cloud storage).
> 3. **Align retention with the most stringent applicable regulation** (e.g., SOX, PCI‑DSS, HIPAA, GDPR) and document the policy.
> 4. **Review and update** the retention schedule annually or when regulations change.
> 
> Implementing these controls will prevent unauthorized log tampering and ensure you meet legal and audit requirements.

---

## nist-20 — NIST

**Question:** For zero trust we planned to put firewalls or gateways in front of each workload. For our containerized microservices running across cloud and on-prem, is network segmentation enough, or should we rely on identity-based policies instead?

**Gold answer:** The general zero trust architecture describes micro-segmentation as placing resources or small groups on their own segments behind gateway PEPs (NGFWs, intelligent switches, special gateways or host agents) that grant access per request; it needs an identity governance program and the gateways must be managed and able to reconfigure quickly, so simple stateless firewalls are a poor choice. The cloud-native guidance adds that network-level policies alone are high-maintenance because containers and VMs keep migrating, yet purely identity-based policies cannot be adopted yet for hybrid on-prem/cloud setups and network-tier policies are still required for compliance (e.g., PCI DSS). The recommended direction is to combine both, relaxing network-level rules in exchange for more descriptive identity-tier policy.

### Retrieved passages (given to every RAG answer)

**[1] MITRE | Limit Access to Resource Over Network | M1035**

> Limit Access to Resource Over Network (M1035) — part 1/2
> Type: mitigation | Domains: enterprise
> 
> Description:
> Restrict access to network resources, such as file shares, remote systems, and services, to only those users, accounts, or systems with a legitimate business requirement. This can include employing technologies like network concentrators, RDP gateways, and zero-trust network access (ZTNA) models, alongside hardening services and protocols. This mitigation can be implemented through the following measures:
> Audit and Restrict Access:
> - Regularly audit permissions for file shares, network services, and remote access tools.
> - Remove unnecessary access and enforce least privilege principles for users and services.
> - Use Active Directory and IAM tools to restrict access based on roles and attributes.
> Deploy Secure Remote Access Solutions:
> - Use RDP gateways, VPN concentrators, and ZTNA solutions to aggregate and secure remote access connections.
> - Configure access controls to restrict connections based on time, device, and user identity.
> - Enforce MFA for all remote access mechanisms.
> Disable Unnecessary Services:
> - Identify running services using tools like netstat (Windows/Linux) or Nmap.
> - Disable unused services, such as Telnet, FTP, and legacy SMB, to reduce the attack surface.
> - Use firewall rules to block traffic on unused ports and protocols.
> Network Segmentation and Isolation:
> - Use VLANs, firewalls, or micro-segmentation to isolate critical network resources from general access.
> - Restrict communication between subnets to prevent lateral movement.
> Monitor and Log Access:
> - Monitor access attempts to file shares, RDP, and remote network resources using SIEM tools.
> - Enable auditing and logging for successful and failed attempts to access restricted resources.
> *Tools for Implementation*
> File Share Management:
> - Microsoft Active Directory Group Policies
> - Samba (Linux/Unix file share management)
> - AccessEnum (Windows access auditing tool)
> Secure Remote Access:
> - Microsoft Remote Desktop Gateway
> - Apache Guacamole (open-source RDP/VNC gateway)
> - Zero Trust solutions: Tailscale, Cloudflare Zero Trust
> Service and Protocol Hardening:
> - Nmap or Nessus for network service discovery
> - Windows Group Policy Editor for disabling SMBv1, Telnet, and legacy protocols
> - iptables or firewalld (Linux) for blocking unnecessary traffic
> Network Segmentation:
> - pfSense for open-source network isolation

**[2] NIST | Zero Trust Architecture | 2 Zero Trust Basics**

> Zero trust is a cybersecurity paradigm focused on resource protection and the premise that trust is never granted implicitly but must be continually evaluated. Zero trust architecture is an end-to-end approach to enterprise resource and data security that encompasses identity (person and non-person entities), credentials, access management, operations, endpoints, hosting environments, and the interconnecting infrastructure. The initial focus should be on restricting resources to those with a need to access and grant only the minimum privileges (e.g., read, write, delete) needed to perform the mission. Traditionally, agencies (and enterprise networks in general) have focused on perimeter defense and authenticated subjects are given authorized access to a broad collection of resources once on the internal network. As a result, unauthorized lateral movement within the environment has been one of the biggest challenges for federal agencies.
> 
> The Trusted Internet Connections (TIC) and agency perimeter firewalls provide strong internet gateways. This helps block attackers from the internet, but the TICs and perimeter firewalls are less useful for detecting and blocking attacks from inside the network and cannot protect subjects outside of the enterprise perimeter (e.g., remote workers, cloud-based services, edge devices, etc.).
> 
> An operative definition of zero trust and zero trust architecture is as follows:
> 
> Zero trust (ZT) provides a collection of concepts and ideas designed to minimize uncertainty in enforcing accurate, least privilege per-request access decisions in information systems and services in the face of a network viewed as compromised. Zero trust architecture (ZTA) is an enterprise’s cybersecurity plan that utilizes zero trust concepts and encompasses component relationships, workflow planning, and access policies. Therefore, a zero trust enterprise is the network infrastructure (physical and virtual) and operational policies that are in place for an enterprise as a product of a zero trust architecture plan.
> 
> An enterprise decides to adopt zero trust as its core strategy and generate a zero trust architecture as a plan developed with zero trust principles (see Section 2.1 below) in mind. This plan is then deployed to produce a zero trust environment for use in the enterprise.
> 
> This definition focuses on the crux of the issue, which is the goal to prevent unauthorized access to data and services coupled with making the access control enforcement as granular as possible. That is, authorized and approved subjects (combination of user, application (or service), and device) can access the data to the exclusion of all other subjects (i.e., attackers). To take this one step further, the word “resource” can be substituted for “data” so that ZT and ZTA are about resource access (e.g., printers, compute resources, Internet of Things [IoT] actuators) and not just data access.

**[3] NIST | A Zero Trust Architecture Model for Access Control in Cloud-Native Applications in Multi-Cloud Environments | Executive Summary**

> The principles of zero trust, as described in NIST Special Publication (SP) 800-207, have become the guiding markers for developing secure zero trust architecture. A well-established class of applications is the cloud-native application class. The generally accepted characterization of a cloud-native application includes the following:
> 
> • The application is made up of a set of loosely coupled components called microservices. Each of the microservices can be hosted on different physical or virtual machines (VMs) and even be geographically distributed (e.g., within several facilities that belong to the enterprise, such as the headquarters, branch offices, and in various cloud service provider environments).
> 
> • Any transaction involving the application may also involve one or more inter-service (microservice) calls across the network.
> 
> • A widespread feature (though not necessarily a requirement for cloud-native applications) is the presence of a software platform called the service mesh that provides an integrated set of all application services (e.g., services discovery, networking connections, communication resilience, and security services like authentication and authorization).
> 
> The realization of a zero trust architecture for the above class of cloud-native applications requires a robust policy framework. In order to follow zero trust principles, the constituent polices in the framework should consider the following scenario:
> 
> • There should not be implicit trust in users, services, or devices based exclusively on their network location, affiliation, or ownership. Hence, policy definitions and associated security controls based on the segmentation or isolation of networks using network parameters (e.g., IP addresses, subnets, perimeter) are insufficient. These policies fall under the classification of network-tier policies.
> 
> • To ensure the presence of zero trust principles throughout the entire application, network-tier policies must be augmented with policies that establish trust in the identity of the various participating entities (e.g., users and services) irrespective of the location of the services or applications, whether on-premises or on multiple clouds.
> 
> This document provides guidance for realizing a zero trust architecture that can enforce granular application-level policies for cloud-native applications. The guidance is anchored in the following:
> 
> • A combination of network-tier and identity-tier policies
> 
> • The components of cloud-native applications that enable the definition and deployment of those policies, such as edge, ingress, sidecar, and egress gateways; the creation, issuance, and maintenance of service identities; and the issuance of authentication and authorization tokens that carry user identities in the enterprise application infrastructure that encompasses multi-cloud and hybrid environments
> 
> September 2023

**[4] NIST | A Zero Trust Architecture Model for Access Control in Cloud-Native Applications in Multi-Cloud Environments | (preamble)**

> One of the basic tenets of zero trust is to remove the implicit trust in users, services, and devices based only on their network location, affiliation, and ownership. NIST Special Publication 800- 207 has laid out a comprehensive set of zero trust principles and referenced zero trust architectures (ZTA) for turning those concepts into reality. A key paradigm shift in ZTAs is the change in focus from security controls based on segmentation and isolation using network parameters (e.g., Internet Protocol (IP) addresses, subnets, perimeter) to identities. From an application security point of view, this requires authentication and authorization policies based on application and service identities in addition to the underlying network parameters and user identities. This in turn requires a platform that consists of Application Programming Interface (API) gateways, sidecar proxies, and application identity infrastructures (e.g., Secure Production Identity Framework for Everyone [SPIFFE]) that can enforce those policies irrespective of the location of the services or applications, whether on-premises or on multiple clouds. The objective of this publication is to provide guidance for realizing an architecture that can enforce granular application-level policies while meeting the runtime requirements of ZTA for multi-cloud and hybrid environments.
> 
> Keywords egress gateway; identity-tier policies; ingress gateway; microservices; multi-cloud; network-tier policies; service mesh; sidecar proxy; SPIFFE; transit gateway; zero trust; zero trust architecture.
> 
> Reports on Computer Systems Technology
> 
> The Information Technology Laboratory (ITL) at the National Institute of Standards and Technology (NIST) promotes the U.S. economy and public welfare by providing technical leadership for the Nation’s measurement and standards infrastructure. ITL develops tests, test methods, reference data, proof of concept implementations, and technical analyses to advance the development and productive use of information technology. ITL’s responsibilities include the development of management, administrative, technical, and physical standards and guidelines for the cost-effective security and privacy of other than national security-related information in federal information systems. The Special Publication 800-series reports on ITL’s research, guidelines, and outreach efforts in information system security, and its collaborative activities with industry, government, and academic organizations.
> 
> September 2023
> 
> Patent Disclosure Notice
> 
> NOTICE: ITL has requested that holders of patent claims whose use may be required for compliance with the guidance or requirements of this publication disclose such patent claims to ITL. However, holders of patents are not obligated to respond to ITL calls for patents and ITL has not undertaken a patent search in order to identify which, if any, patents may apply to this publication.

**[5] NIST | A Zero Trust Architecture Model for Access Control in Cloud-Native Applications in Multi-Cloud Environments | 1. Introduction**

> Zero trust (ZT) tenets or principles have been accepted as the guide markers for architecting all applications. There are several reasons why adherence to these tenets is critical for obtaining necessary security assurances, especially for cloud-native applications. The enterprise application environments for this class of applications are highly geographically distributed and span multiple cloud and on-premises environments (e.g., headquarters, enterprise-operated data centers, branch offices). Further, the user base consists of both remote and on-premises employees. These two features call for establishing trust in all of the data sources and computing services of the enterprise — irrespective of their location — through secure communication and the validation of access policies.
> 
> Apart from geographic distribution, another common feature of cloud-native applications is the presence of many microservices that are loosely coupled and collectively support business processes through extensive inter-service calls. This is augmented by an integrated infrastructure for providing all application services called the service mesh. These features emphasize the concept of identity for the various components of the application in the form of microservices as well as the users who access them through direct calls or clients (other services). This in turn highlights the critical need for authenticating these identities and for providing legitimate access on a per-session basis through a dynamic policy that takes the current status of the user, service, and requested resource into account.
> 
> The above requirements can only be met through a comprehensive policy framework. This document provides guidance for developing a policy framework that will form the foundation for realizing a zero trust architecture (ZTA) while incorporating zero trust principles into its design for cloud-native applications. The policy framework should also consist of a comprehensive set of policies that span all critical entities and resources in the application stack, including the network, network devices, users, and services.

### Answers

#### lmstudio:google/gemma-4-e4b — RAG (with passages)

> For containerized microservices running across cloud and on-premises environments, relying solely on network segmentation is insufficient for zero trust; you must incorporate identity-based policies [3][4].
> 
> *   **Limitations of Network Segmentation:** Traditional security controls based only on segmentation and isolation using network parameters (like IP addresses or subnets) are not enough because there should be no implicit trust in users, services, or devices based exclusively on their network location, affiliation, or ownership [3][4].
> *   **Zero Trust Requirement:** Zero trust requires that access control enforcement must be as granular as possible and must consider the identity of participating entities (users and services) irrespective of where those services or applications are located—whether on-premises or across multiple clouds [2][3].
> *   **Recommended Approach:** A zero trust architecture for such environments requires a combination of:
>     *   Network-tier policies.
>     *   Identity-tier policies that establish trust in the identity of various participating entities (users and services) [3].
> 
> This approach necessitates using platforms with components like API gateways, sidecar proxies, and application identity infrastructures to enforce these policies based on service identities alongside network parameters [4].

#### lmstudio:google/gemma-4-e4b — LLM-only (no passages)

> **Relying solely on network segmentation (firewalls/gateways) for zero trust with containerized microservices is insufficient.**
> 
> You **must** implement **identity-based policies** as the primary control plane.
> 
> **Rationale:**
> 
> 1. **Lateral Movement Risk:** Network segmentation only controls *where* traffic can go (Layer 3/4). If an attacker compromises one workload, network rules might still allow them to communicate with adjacent services that share a subnet or port range.
> 2. **Zero Trust Principle:** Zero Trust mandates "never trust, always verify." This means access must be granted based on the *identity* of the caller and the *context* of the request (e.g., service account, user role, required API scope), not just its IP address or network location.
> 3. **Container Ephemerality:** Containers are highly dynamic; IPs change frequently. Relying on static IP-based firewall rules is brittle and difficult to manage at scale across hybrid environments.
> 
> **Recommendation (Defense in Depth):**
> 
> Use a layered approach:
> 
> 1. **Identity/Workload Policy (Primary Control):** Implement **Service Mesh** (e.g., Istio, Linkerd) or **Cloud Native Network Policies** (Kubernetes NetworkPolicy) to enforce mutual TLS (mTLS) and authorization policies based on service identity (SPIFFE/SPIRE). This is your "Zero Trust enforcement point."
> 2. **Network Segmentation (Secondary Control):** Use firewalls/gateways as a coarse-grained perimeter defense, restricting *which* network segments can even attempt to communicate with the cluster boundary.
> 
> **In summary: Network segmentation limits the blast radius; Identity policies enforce least privilege access.**

#### lmstudio:qwen3.5-4b — RAG (with passages)

> Based on the provided context, relying solely on network segmentation (firewalls/gateways based on IP addresses) is insufficient for a robust zero trust architecture. Instead, you must implement **identity-based policies** that validate access regardless of location or network tier.
> 
> *   **Network Segmentation is Insufficient:** Zero trust principles explicitly state there should be no implicit trust in users, services, or devices based exclusively on their network location, affiliation, or ownership [3]. Consequently, policy definitions relying only on network parameters (e.g., IP addresses, subnets) are considered "network-tier policies" and are deemed insufficient for enforcing zero trust [3][4].
> *   **Identity-Based Policies Are Required:** To ensure zero trust principles throughout the application, network-tier policies must be augmented with **identity-tier policies** that establish trust in the identity of participating entities (users and services) irrespective of their location [3]. This requires authentication and authorization policies based on application and service identities in addition to underlying network parameters and user identities [4].
> *   **Application-Level Enforcement:** For cloud-native applications involving microservices across multi-cloud and hybrid environments, the architecture must enforce granular application-level policies using components like API gateways, sidecar proxies, and application identity infrastructures (e.g., SPIFFE) that can make access decisions based on identity rather than just network boundaries [3][4].
> *   **Per-Request Validation:** The core goal of zero trust is to minimize uncertainty by enforcing accurate, least privilege per-request access decisions in the face of a compromised network view [2]. This requires validating the current status of the user, service, and requested resource for each session, which cannot be achieved through static network segmentation alone [5].
> 
> **Conclusion:** You should rely on **identity-based policies** rather than relying solely on network segmentation. While firewalls or gateways may serve as entry points (e.g., ingress/egress), the actual enforcement of access decisions must occur at the identity level to satisfy zero trust requirements for distributed microservices [3][4].

#### lmstudio:qwen3.5-4b — LLM-only (no passages)

> For a hybrid environment with containerized microservices, **relying solely on network segmentation (firewalls/gateways) is insufficient** for true Zero Trust. While segmentation limits lateral movement, it does not verify *who* or *what* is initiating traffic.
> 
> You must implement **identity-based policies** as the primary control layer. In a containerized architecture, workloads are ephemeral and dynamic; static network rules often lag behind deployment changes. Identity-based access (using mTLS, service accounts, and least-privilege IAM) ensures that every request is authenticated and authorized regardless of its source location or IP address.
> 
> **Recommendation:** Use identity-based policies as the core enforcement mechanism to govern east-west traffic between services, treating network segmentation as a secondary defense-in-depth layer rather than the primary trust boundary.

#### gemini:gemini-3.5-flash-lite — RAG (with passages)

> Based on the provided sources, network segmentation is not enough on its own, and network-tier policies must be augmented with identity-tier policies:
> 
> * **Insufficiency of Network Segmentation:** Relying solely on network segmentation or isolation using network parameters (such as IP addresses, subnets, and perimeters) is insufficient for zero trust [3][4]. There should be no implicit trust placed in users, services, or devices based exclusively on their network location, affiliation, or ownership [3][4]. 
> * **Necessity of Identity-Based Policies:** Network-tier policies must be augmented with policies that establish trust in the identity of participating entities (such as users and services) regardless of whether the services or applications are located on-premises or across multiple clouds [3][4]. Application security requires authentication and authorization policies based on application and service identities, in addition to underlying network parameters and user identities [4].

#### gemini:gemini-3.5-flash-lite — LLM-only (no passages)

> Network segmentation alone is **not enough** for containerized microservices in hybrid environments. You should primarily rely on **identity-based policies**. 
> 
> While network controls (firewalls/gateways) provide perimeter defense, container environments are too dynamic—IP addresses and ports change constantly, and traditional network perimeters dissolve in the cloud. 
> 
> **Best Practice for Zero Trust in Containers:**
> 1. **Identity-Based Policies:** Use cryptographic service identities (e.g., SPIFFE/SPIRE, mTLS via service mesh like Istio/Linkerd) to authenticate and authorize *what* is talking to *what*, regardless of where the workload runs (cloud or on-prem) or what IP it has.
> 2. **Layered Defense:** Keep network segmentation (e.g., Kubernetes NetworkPolicies, cloud security groups) as a foundational defense-in-depth layer, but enforce micro-segmentation and access control at the application/identity layer.

#### groq:openai/gpt-oss-20b — RAG (with passages)

> - **Network‑tier controls (firewalls, gateways, VLANs, etc.)** are a necessary first line of defense, but they are **not sufficient** on their own for a zero‑trust environment that spans cloud‑native microservices.  
>   - NIST SP 800‑207 stresses that “there should not be implicit trust in users, services, or devices based exclusively on their network location” and that “policy definitions based on segmentation or isolation of networks using network parameters … are insufficient” [3][4].  
> - **Identity‑tier policies** must be layered on top of segmentation to enforce least‑privilege, per‑session access.  
>   - The guidance calls for “authentication and authorization policies based on application and service identities … in addition to the underlying network parameters and user identities” [4].  
>   - A robust policy framework should combine network‑tier and identity‑tier controls, using mechanisms such as SPIFFE for service identities, sidecar proxies, and API gateways to enforce granular, runtime access decisions [3][4].  
> 
> **Bottom line:** Deploy firewalls/gateways for perimeter protection, but also implement identity‑based policies (service‑to‑service, user‑to‑service) to achieve true zero‑trust across cloud and on‑prem workloads.

#### groq:openai/gpt-oss-20b — LLM-only (no passages)

> For zero‑trust, **network segmentation alone is not sufficient** for containerized microservices that span cloud and on‑prem environments.  
> 
> - **Segmentation** (firewalls, VPCs, subnets) limits lateral movement but still relies on network boundaries that can be bypassed by compromised workloads or mis‑configured services.  
> - **Identity‑based policies** (e.g., Kubernetes NetworkPolicies, Istio/Envoy sidecars, cloud IAM, service‑to‑service mTLS) enforce *who* can talk to *what* at the application level, regardless of network topology.  
> 
> **Recommendation:**  
> 1. Keep network segmentation as a first line of defense (e.g., separate namespaces, VPCs, security groups).  
> 2. Layer on identity‑based controls:  
>    - Use mutual TLS and certificate‑based auth for inter‑service traffic.  
>    - Apply fine‑grained network policies that reference service identities, not just IP ranges.  
>    - Integrate with cloud IAM or Kubernetes RBAC to enforce least‑privilege access.  
> 
> This combination gives you the “zero trust” posture: no implicit trust based on location, only verified identities and explicit permissions.

---

## mitre-02 — MITRE

**Question:** What is Exfiltration Over Alternative Protocol?

**Gold answer:** Exfiltration Over Alternative Protocol is an attack technique where adversaries steal data by exfiltrating it over a different protocol than that of the existing command and control channel.

### Retrieved passages (given to every RAG answer)

**[1] MITRE | Exfiltration Over Alternative Protocol: Exfiltration Over Unencrypted Non-C2 Protocol | T1639.001**

> Exfiltration Over Alternative Protocol: Exfiltration Over Unencrypted Non-C2 Protocol (T1639.001)
> Type: sub-technique | Domains: mobile
> Tactics: Exfiltration
> Platforms: Android, iOS
> 
> Description:
> Adversaries may steal data by exfiltrating it over an un-encrypted network protocol other than that of the existing command and control channel. The data may also be sent to an alternate network location from the main command and control server.
> Adversaries may opt to obfuscate this data, without the use of encryption, within network protocols that are natively unencrypted (such as HTTP, FTP, or DNS). Adversaries may employ custom or publicly available encoding/compression algorithms (such as base64) or embed data within protocol headers and fields.
> 
> Relationships:
> Sub-technique of (1): T1639 Exfiltration Over Alternative Protocol
> Used by software (3): BusyGasper, Corona Updates, VajraSpy

**[2] MITRE | Exfiltration Over Alternative Protocol | T1639**

> Exfiltration Over Alternative Protocol (T1639)
> Type: technique | Domains: mobile
> Tactics: Exfiltration
> Platforms: Android, iOS
> 
> Description:
> Adversaries may steal data by exfiltrating it over a different protocol than that of the existing command and control channel. The data may also be sent to an alternate network location from the main command and control server.
> Alternate protocols include FTP, SMTP, HTTP/S, DNS, SMB, or any other network protocol not being used as the main command and control channel. Different protocol channels could also include Web services such as cloud storage. Adversaries may opt to also encrypt and/or obfuscate these alternate channels.
> 
> Relationships:
> Sub-techniques (1): T1639.001 Exfiltration Over Alternative Protocol: Exfiltration Over Unencrypted Non-C2 Protocol
> Used by software (1): TianySpy

**[3] MITRE | Exfiltration Over Alternative Protocol: Exfiltration Over Symmetric Encrypted Non-C2 Protocol | T1048.001**

> Exfiltration Over Alternative Protocol: Exfiltration Over Symmetric Encrypted Non-C2 Protocol (T1048.001)
> Type: sub-technique | Domains: enterprise
> Tactics: Exfiltration
> Platforms: Linux, macOS, Windows, ESXi
> 
> Description:
> Adversaries may steal data by exfiltrating it over a symmetrically encrypted network protocol other than that of the existing command and control channel. The data may also be sent to an alternate network location from the main command and control server.
> Symmetric encryption algorithms are those that use shared or the same keys/secrets on each end of the channel. This requires an exchange or pre-arranged agreement/possession of the value used to encrypt and decrypt data.
> Network protocols that use asymmetric encryption often utilize symmetric encryption once keys are exchanged, but adversaries may opt to manually share keys and implement symmetric cryptographic algorithms (ex: RC4, AES) vice using mechanisms that are baked into a protocol. This may result in multiple layers of encryption (in protocols that are natively encrypted such as HTTPS) or encryption in protocols that are not typically encrypted (such as HTTP or FTP).
> 
> Relationships:
> Sub-technique of (1): T1048 Exfiltration Over Alternative Protocol
> Mitigated by (3): M1030 Network Segmentation, M1031 Network Intrusion Prevention, M1037 Filter Network Traffic

**[4] MITRE | Exfiltration Over Alternative Protocol: Exfiltration Over Unencrypted Non-C2 Protocol | T1048.003**

> Exfiltration Over Alternative Protocol: Exfiltration Over Unencrypted Non-C2 Protocol (T1048.003)
> Type: sub-technique | Domains: enterprise
> Tactics: Exfiltration
> Platforms: ESXi, Linux, macOS, Network Devices, Windows
> 
> Description:
> Adversaries may steal data by exfiltrating it over an un-encrypted network protocol other than that of the existing command and control channel. The data may also be sent to an alternate network location from the main command and control server.
> Adversaries may opt to obfuscate this data, without the use of encryption, within network protocols that are natively unencrypted (such as HTTP, FTP, or DNS). This may include custom or publicly available encoding/compression algorithms (such as base64) as well as embedding data within protocol headers and fields.
> 
> Relationships:
> Sub-technique of (1): T1048 Exfiltration Over Alternative Protocol
> Used by groups (11): APT32, APT33, Contagious Interview, FIN6, FIN8, Lazarus Group, Mustang Panda, OilRig, Salt Typhoon, Thrip, Wizard Spider
> Used by campaigns (2): 2025 Poland Wiper Attacks, C0017
> Used by software (22): Agent Tesla, BITSAdmin, Brave Prince, Carbon, ccf32, CharmPower, Cherry Picker, CookieMiner, CORALDECK, CosmicDuke, Dok, ftp, InvisibleFerret, Kessel, KONNI, PoetRAT, PUBLOAD, Rclone, Remsec, SocGholish, WARPWIRE, WindTail
> Mitigated by (4): M1030 Network Segmentation, M1031 Network Intrusion Prevention, M1037 Filter Network Traffic, M1057 Data Loss Prevention

**[5] MITRE | Exfiltration Over Alternative Protocol: Exfiltration Over Asymmetric Encrypted Non-C2 Protocol | T1048.002**

> Exfiltration Over Alternative Protocol: Exfiltration Over Asymmetric Encrypted Non-C2 Protocol (T1048.002)
> Type: sub-technique | Domains: enterprise
> Tactics: Exfiltration
> Platforms: ESXi, Linux, macOS, Windows
> 
> Description:
> Adversaries may steal data by exfiltrating it over an asymmetrically encrypted network protocol other than that of the existing command and control channel. The data may also be sent to an alternate network location from the main command and control server.
> Asymmetric encryption algorithms are those that use different keys on each end of the channel. Also known as public-key cryptography, this requires pairs of cryptographic keys that can encrypt/decrypt data from the corresponding key. Each end of the communication channels requires a private key (only in the procession of that entity) and the public key of the other entity. The public keys of each entity are exchanged before encrypted communications begin.
> Network protocols that use asymmetric encryption (such as HTTPS/TLS/SSL) often utilize symmetric encryption once keys are exchanged. Adversaries may opt to use these encrypted mechanisms that are baked into a protocol.
> 
> Relationships:
> Sub-technique of (1): T1048 Exfiltration Over Alternative Protocol
> Used by groups (5): APT28, APT38, CURIUM, MirrorFace, Storm-1811
> Used by campaigns (1): SolarWinds Compromise
> Used by software (3): BRUSHFIRE, IcedID, Rclone
> Mitigated by (4): M1030 Network Segmentation, M1031 Network Intrusion Prevention, M1037 Filter Network Traffic, M1057 Data Loss Prevention

### Answers

#### lmstudio:google/gemma-4-e4b — RAG (with passages)

> Exfiltration Over Alternative Protocol (T1639) is a technique where adversaries steal data by exfiltrating it using a protocol different from the one used for the existing command and control channel [2]. The stolen data may also be sent to an alternate network location away from the main command and control server [2].
> 
> Alternate protocols that can be used include:
> *   FTP, SMTP, HTTP/S, DNS, SMB, or any other network protocol not serving as the primary C2 channel [2]
> *   Web services such as cloud storage [2]
> 
> Adversaries may choose to encrypt and/or obfuscate these alternate channels [2]. Specific sub-techniques include:
> 
> *   **Exfiltration Over Unencrypted Non-C2 Protocol (T1639.001)**: Adversaries can steal data by exfiltrating it over an unencrypted network protocol other than the existing C2 channel [1] or [4]. They may obfuscate this data without encryption within natively unencrypted protocols like HTTP, FTP, or DNS, potentially using custom or public encoding/compression algorithms (e.g., base64) or embedding data in protocol headers and fields [1][4].
> *   **Exfiltration Over Symmetric Encrypted Non-C2 Protocol (T1048.001)**: This involves exfiltrating data over a symmetrically encrypted network protocol different from the C2 channel [3]. Symmetric encryption uses shared keys/secrets at both ends, which requires pre-arrangement of the key value [3].
> *   **Exfiltration Over Asymmetric Encrypted Non-C2 Protocol (T1048.002)**: This method involves exfiltrating data over an asymmetrically encrypted network protocol other than the C2 channel [5]. Asymmetric encryption, or public-key cryptography, uses key pairs where a private key is held by one entity and the corresponding public key is exchanged with another entity before communication begins [5].
> 
> The technique applies to mobile domains on Android and iOS platforms [2] (T1639), but specific sub-techniques are documented for different platforms:
> *   T1639.001 is associated with mobile domains, targeting Android and iOS [1].
> *   T1048.001 is associated with enterprise domains, targeting Linux, macOS, Windows, and ESXi [3].
> *   T1048.003 is associated with enterprise domains, targeting ESXi, Linux, macOS, Network Devices, and Windows [4].
> *   T1048.002 is associated with enterprise domains, targeting ESXi, Linux, macOS, and Windows [5].
> 
> The technique is a sub-technique of T1639 Exfiltration Over Alternative Protocol [1][2].

#### lmstudio:google/gemma-4-e4b — LLM-only (no passages)

> **Exfiltration Over Alternative Protocol (EAP)** is an attack technique where an attacker bypasses traditional network security controls (like firewalls or Data Loss Prevention systems) by tunneling sensitive data out of a network using protocols that are typically allowed or overlooked, such as DNS, ICMP, or even seemingly benign application-layer protocols.
> 
> Instead of using standard outbound channels for bulk data transfer, the data is encoded and segmented within the legitimate payload structure of these alternative protocols to evade detection.

#### lmstudio:qwen3.5-4b — RAG (with passages)

> Exfiltration Over Alternative Protocol (T1639) is a cyberattack technique where adversaries steal data by exfiltrating it over a network protocol different from the existing command and control (C2) channel [2]. The stolen data may also be sent to an alternate network location distinct from the main C2 server [2][4].
> 
> Key characteristics include:
> *   **Protocol Usage**: Adversaries utilize protocols such as FTP, SMTP, HTTP/S, DNS, SMB, or cloud storage services that are not used for primary C2 communication [2].
> *   **Data Handling**: Data may be obfuscated without encryption using custom or public algorithms (e.g., base64) or embedded within protocol headers and fields [1][4]. In some variants, adversaries employ symmetric or asymmetric encryption on these alternate channels [3][5].
> *   **Platforms**: This technique is primarily associated with mobile platforms (Android, iOS) for unencrypted non-C2 protocols [1], while enterprise environments often involve Linux, macOS, Windows, and ESXi for encrypted or unencrypted variants [4][5].
> *   **Associated Software/Groups**: It has been used by various threat actors including APT32, APT38, Lazarus Group, and tools like Rclone and PoetRAT [4][5].

#### lmstudio:qwen3.5-4b — LLM-only (no passages)

> **Exfiltration Over Alternative Protocol (EOAP)** is an advanced cyberattack technique where attackers bypass network security controls by routing stolen data through protocols or channels that are not monitored, filtered, or blocked by the organization's firewall.
> 
> Instead of using standard web traffic (HTTP/HTTPS) which is heavily inspected, EOAP utilizes less common or misconfigured protocols such as **DNS**, **TFTP**, **SMB**, **ICMP**, or even legitimate services like **VoIP** and **Skype**. Attackers often employ techniques like DNS tunneling to encode stolen data within domain names, making the traffic appear as normal queries while actually transmitting sensitive information out of the network. This method is particularly effective because it evades deep packet inspection (DPI) tools that are typically tuned for standard web traffic but may not recognize encoded data in alternative protocols.

#### gemini:gemini-3.5-flash-lite — RAG (with passages)

> Exfiltration Over Alternative Protocol (T1639 / T1048) involves adversaries stealing and exfiltrating data over a network protocol or alternate network location that differs from their existing command and control channel [1][2][3][4][5]. 
> 
> Key aspects of this technique include:
> * **Alternate Protocols:** Adversaries may utilize protocols such as FTP, SMTP, HTTP/S, DNS, SMB, or web services like cloud storage [2].
> * **Encryption and Obfuscation:** Data sent over alternative protocols may be unencrypted, symmetrically encrypted (e.g., using RC4 or AES), or asymmetrically encrypted [1][3][4][5].
> * **Obfuscation Techniques:** When using unencrypted protocols (such as HTTP, FTP, or DNS), adversaries may use custom or public encoding/compression algorithms (e.g., base64) or embed data directly into protocol headers and fields without employing encryption [1][4].

#### gemini:gemini-3.5-flash-lite — LLM-only (no passages)

> **Exfiltration Over Alternative Protocol** is a cyberattack technique (classified as MITRE ATT&CK technique T1048) where an adversary steals data from a target network by transmitting it using a network protocol other than the standard, expected one (such as using DNS, ICMP, FTP, or HTTPS for non-standard web traffic) to bypass perimeter security controls, firewalls, and data loss prevention (DLP) systems that typically monitor only common web or email traffic.

#### groq:openai/gpt-oss-20b — RAG (with passages)

> **Exfiltration Over Alternative Protocol** is a technique (T1639) in which adversaries move data out of a compromised system by using a network protocol that is different from the one used for the main command‑and‑control (C2) channel. The exfiltration can target any alternate protocol such as FTP, SMTP, HTTP/S, DNS, SMB, or other non‑C2 protocols, and may also involve cloud‑based web services. Adversaries may choose to encrypt and/or obfuscate the data in these alternate channels to evade detection.  
> 
> - Technique: T1639 Exfiltration Over Alternative Protocol  
> - Domains: mobile (and enterprise via sub‑techniques)  
> - Platforms: Android, iOS (and Linux, macOS, Windows, ESXi for sub‑techniques)  
> - Tactics: Exfiltration  
> 
> Sources: [2]

#### groq:openai/gpt-oss-20b — LLM-only (no passages)

> **Exfiltration Over Alternative Protocol (EoAP)** is a technique where attackers move data out of a compromised network by embedding the exfiltrated payload within traffic that uses a legitimate, non‑surveillance‑friendly protocol (e.g., DNS, HTTP, HTTPS, SMTP, or even P2P protocols). The goal is to bypass security controls that focus on traditional data‑exfiltration channels by piggybacking on benign or whitelisted traffic, often using covert encoding or tunneling methods.

---

## mitre-03 — MITRE

**Question:** Where can credentials be obtained through OS Credential Dumping?

**Gold answer:** Credentials can be obtained from OS caches, memory, or structures.

### Retrieved passages (given to every RAG answer)

**[1] MITRE | OS Credential Dumping | T1003**

> OS Credential Dumping (T1003)
> Type: technique | Domains: enterprise
> Tactics: Credential Access
> Platforms: Linux, macOS, Windows
> 
> Description:
> Adversaries may attempt to dump credentials to obtain account login and credential material, normally in the form of a hash or a clear text password. Credentials can be obtained from OS caches, memory, or structures. Credentials can then be used to perform Lateral Movement and access restricted information.
> Several of the tools mentioned in associated sub-techniques may be used by both adversaries and professional security testers. Additional custom tools likely exist as well.
> 
> Relationships:
> Sub-techniques (8): T1003.001 OS Credential Dumping: LSASS Memory, T1003.002 OS Credential Dumping: Security Account Manager, T1003.003 OS Credential Dumping: NTDS, T1003.004 OS Credential Dumping: LSA Secrets, T1003.005 OS Credential Dumping: Cached Domain Credentials, T1003.006 OS Credential Dumping: DCSync, T1003.007 OS Credential Dumping: Proc Filesystem, T1003.008 OS Credential Dumping: /etc/passwd and /etc/shadow
> Used by groups (13): APT28, APT32, APT39, Axiom, BlackByte, Ember Bear, Leviathan, Mustang Panda, Poseidon Group, Sowbug, Storm-0501, Suckfly, Tonto Team
> Used by software (7): Carbanak, HOMEFRY, MgBot, OnionDuke, PinchDuke, Revenge RAT, Trojan.Karagany
> Mitigated by (9): M1015 Active Directory Configuration, M1017 User Training, M1025 Privileged Process Integrity, M1026 Privileged Account Management, M1027 Password Policies, M1028 Operating System Configuration, M1040 Behavior Prevention on Endpoint, M1041 Encrypt Sensitive Information, M1043 Credential Access Protection

**[2] MITRE | OS Credential Dumping: Proc Filesystem | T1003.007**

> OS Credential Dumping: Proc Filesystem (T1003.007)
> Type: sub-technique | Domains: enterprise
> Tactics: Credential Access
> Platforms: Linux
> 
> Description:
> Adversaries may gather credentials from the proc filesystem or `/proc`. The proc filesystem is a pseudo-filesystem used as an interface to kernel data structures for Linux based systems managing virtual memory. For each process, the `/proc/<PID>/maps` file shows how memory is mapped within the process’s virtual address space. And `/proc/<PID>/mem`, exposed for debugging purposes, provides access to the process’s virtual address space.
> When executing with root privileges, adversaries can search these memory locations for all processes on a system that contain patterns indicative of credentials. Adversaries may use regex patterns, such as grep -E "^[0-9a-f-]* r" /proc/"$pid"/maps | cut -d' ' -f 1, to look for fixed strings in memory structures or cached hashes. When running without privileged access, processes can still view their own virtual memory locations. Some services or programs may save credentials in clear text inside the process’s memory.
> If running as or with the permissions of a web browser, a process can search the `/maps` & `/mem` locations for common website credential patterns (that can also be used to find adjacent memory within the same structure) in which hashes or cleartext credentials may be located.
> 
> Relationships:
> Sub-technique of (1): T1003 OS Credential Dumping
> Used by software (5): LaZagne, MimiPenguin, Mini Shai-Hulud, PACEMAKER, TeamPCP Cloud Stealer
> Mitigated by (2): M1026 Privileged Account Management, M1027 Password Policies

**[3] MITRE | OS Credential Dumping: LSA Secrets | T1003.004**

> OS Credential Dumping: LSA Secrets (T1003.004)
> Type: sub-technique | Domains: enterprise
> Tactics: Credential Access
> Platforms: Windows
> 
> Description:
> Adversaries with SYSTEM access to a host may attempt to access Local Security Authority (LSA) secrets, which can contain a variety of different credential materials, such as credentials for service accounts. LSA secrets are stored in the registry at HKEY_LOCAL_MACHINE\SECURITY\Policy\Secrets. LSA secrets can also be dumped from memory.
> Reg can be used to extract from the Registry. Mimikatz can be used to extract secrets from memory.
> 
> Relationships:
> Sub-technique of (1): T1003 OS Credential Dumping
> Used by groups (10): APT29, APT33, Dragonfly, Ember Bear, Ke3chang, Leafminer, menuPass, MuddyWater, OilRig, Threat Group-3390
> Used by campaigns (1): AI-Assisted Breach of Mexico's Government Infrastructure
> Used by software (9): AADInternals, CosmicDuke, CrackMapExec, gsecdump, IceApple, Impacket, LaZagne, Mimikatz, Pupy
> Mitigated by (3): M1017 User Training, M1026 Privileged Account Management, M1027 Password Policies

**[4] MITRE | OS Credential Dumping: Cached Domain Credentials | T1003.005**

> OS Credential Dumping: Cached Domain Credentials (T1003.005)
> Type: sub-technique | Domains: enterprise
> Tactics: Credential Access
> Platforms: Windows, Linux
> 
> Description:
> Adversaries may attempt to access cached domain credentials used to allow authentication to occur in the event a domain controller is unavailable.
> On Windows Vista and newer, the hash format is DCC2 (Domain Cached Credentials version 2) hash, also known as MS-Cache v2 hash. The number of default cached credentials varies and can be altered per system. This hash does not allow pass-the-hash style attacks, and instead requires Password Cracking to recover the plaintext password.
> On Linux systems, Active Directory credentials can be accessed through caches maintained by software like System Security Services Daemon (SSSD) or Quest Authentication Services (formerly VAS). Cached credential hashes are typically located at `/var/lib/sss/db/cache.[domain].ldb` for SSSD or `/var/opt/quest/vas/authcache/vas_auth.vdb` for Quest. Adversaries can use utilities, such as `tdbdump`, on these database files to dump the cached hashes and use Password Cracking to obtain the plaintext password.
> With SYSTEM or sudo access, the tools/utilities such as Mimikatz, Reg, and secretsdump.py for Windows or Linikatz for Linux can be used to extract the cached credentials.
> Note: Cached credentials for Windows Vista are derived using PBKDF2.
> 
> Relationships:
> Sub-technique of (1): T1003 OS Credential Dumping
> Used by groups (4): APT33, Leafminer, MuddyWater, OilRig
> Used by campaigns (1): AI-Assisted Breach of Mexico's Government Infrastructure
> Used by software (4): Cachedump, LaZagne, Okrum, Pupy
> Mitigated by (5): M1015 Active Directory Configuration, M1017 User Training, M1026 Privileged Account Management, M1027 Password Policies, M1028 Operating System Configuration

**[5] MITRE | OS Credential Dumping: Security Account Manager | T1003.002**

> OS Credential Dumping: Security Account Manager (T1003.002)
> Type: sub-technique | Domains: enterprise
> Tactics: Credential Access
> Platforms: Windows
> 
> Description:
> Adversaries may attempt to extract credential material from the Security Account Manager (SAM) database either through in-memory techniques or through the Windows Registry where the SAM database is stored. The SAM is a database file that contains local accounts for the host, typically those found with the net user command. Enumerating the SAM database requires SYSTEM level access.
> A number of tools can be used to retrieve the SAM file through in-memory techniques:
> * pwdumpx.exe
> * gsecdump
> * Mimikatz
> * secretsdump.py
> Alternatively, the SAM can be extracted from the Registry with Reg:
> * reg save HKLM\sam sam
> * reg save HKLM\system system
> Creddump7 can then be used to process the SAM database locally to retrieve hashes.
> Notes:
> * RID 500 account is the local, built-in administrator.
> * RID 501 is the guest account.
> * User accounts start with a RID of 1,000+.
> 
> Relationships:
> Sub-technique of (1): T1003 OS Credential Dumping
> Used by groups (14): Agrius, APT29, APT41, APT5, Daggerfly, Dragonfly, Ember Bear, FIN13, GALLIUM, Ke3chang, menuPass, MirrorFace, Threat Group-3390, Wizard Spider
> Used by campaigns (8): 2025 Poland Wiper Attacks, AI-Assisted Breach of Mexico's Government Infrastructure, APT28 Nearest Neighbor Campaign, C0017, FrostyGoop Incident, Night Dragon, Operation CuckooBees, Operation Digital Eye
> Used by software (15): Cobalt Strike, CosmicDuke, CozyCar, CrackMapExec, Fgdump, gsecdump, HOPLIGHT, IceApple, Impacket, Koadic, Mimikatz, Mivast, POWERTON, pwdump, Remsec
> Mitigated by (4): M1017 User Training, M1026 Privileged Account Management, M1027 Password Policies, M1028 Operating System Configuration

### Answers

#### lmstudio:google/gemma-4-e4b — RAG (with passages)

> Credentials may be obtained from the following locations during OS Credential Dumping [1]:
> 
> *   OS caches, memory, or structures [1].
> 
> Specific sub-techniques detail where credentials can be gathered:
> 
> *   **General:** Adversaries may attempt to dump credentials to obtain account login and credential material, which can be in the form of a hash or clear text password [1].
> *   **From Proc Filesystem (Linux):** Credentials can be gathered from the proc filesystem or `/proc` [2]. For each process, the `/proc/<PID>/maps` file shows memory mapping, and `/proc/<PID>/mem` provides access to the virtual address space [2]. When running with root privileges, adversaries can search these locations for patterns indicative of credentials using regex patterns [2].
> *   **From LSA Secrets (Windows):** Adversaries with SYSTEM access may attempt to access Local Security Authority (LSA) secrets, which contain credential materials like service account credentials. These secrets are stored in the registry at `HKEY_LOCAL_MACHINE\SECURITY\Policy\Secrets` and can also be dumped from memory [3].
> *   **From Cached Domain Credentials:** Adversaries may target cached domain credentials used for authentication when a domain controller is unavailable [4].
>     *   On Windows Vista and newer, the hash format is DCC2 (Domain Cached Credentials version 2) hash, which requires Password Cracking to recover the plaintext password [4].
>     *   On Linux systems, Active Directory credentials can be accessed through caches maintained by software like System Security Services Daemon (SSSD) or Quest Authentication Services (formerly VAS), typically located at `/var/lib/sss/db/cache.[domain].ldb` for SSSD or `/var/opt/quest/vas/authcache/vas_auth.vdb` for Quest [4].
> *   **From Security Account Manager (SAM) Database (Windows):** Adversaries may attempt to extract credential material from the SAM database, either through in-memory techniques or via the Windows Registry where the SAM database is stored [5].

#### lmstudio:google/gemma-4-e4b — LLM-only (no passages)

> OS credential dumping primarily targets **in-memory credentials** stored by the operating system or running processes.
> 
> Common sources include:
> 
> * **LSASS Process:** The Local Security Authority Subsystem Service (LSASS) process is the most frequent target, as it stores cached credentials, hashes, and Kerberos tickets for logged-in users.
> * **Memory Space of Running Processes:** Credentials can reside in the memory allocated to services or applications that handle authentication (e.g., web browsers, remote desktop clients).
> * **System Kernel Memory:** In some advanced attacks, kernel structures holding security tokens or credentials might be dumped.

#### lmstudio:qwen3.5-4b — RAG (with passages)

> Based on the provided context passages, adversaries may obtain credentials from the following sources during OS Credential Dumping [1]:
> 
> *   **OS Caches**: Credentials stored in system caches [1].
> *   **Memory**: Credentials located within process memory or kernel data structures [1][2].
> *   **Registry**: Specifically for Windows systems, including:
>     *   The Security Account Manager (SAM) database [5].
>     *   Local Security Authority (LSA) secrets stored at `HKEY_LOCAL_MACHINE\SECURITY\Policy\Secrets` [3].
> *   **Filesystem and Structures**:
>     *   The `/proc` filesystem on Linux systems, specifically the `/maps` and `/mem` files for viewing virtual memory locations [2].
>     *   The proc filesystem generally used as an interface to kernel data structures [2].
>     *   Process file system structures (e.g., `/etc/passwd` and `/etc/shadow`) on Linux [1].
> *   **Domain Credential Caches**: Used for authentication when a domain controller is unavailable:
>     *   Windows Vista and newer systems using DCC2 (MS-Cache v2) hashes [4].
>     *   Linux systems utilizing software like System Security Services Daemon (SSSD) or Quest Authentication Services, with caches typically located at `/var/lib/sss/db/cache.[domain].ldb` or `/var/opt/quest/vas/authcache/vas_auth.vdb` [4].

#### lmstudio:qwen3.5-4b — LLM-only (no passages)

> OS Credential Dumping allows attackers to extract security tokens (such as NTLM hashes, Kerberos TGT/ST, or LSASS memory) from specific system locations where sensitive authentication data is stored in plaintext or encrypted form. The primary sources include:
> 
> *   **LSASS Memory**: The Local Security Authority Subsystem service holds active session tickets and cached credentials; this is the most common target for tools like Mimikatz.
> *   **SAM Database (`C:\Windows\System32\config\SAM`)**: Contains hashed passwords for local user accounts (stored in an encrypted format that can be cracked).
> *   **Security Accounts Manager (SAM) Registry Key**: Specifically `HKLM\SYSTEM\CurrentControlSet\Control\Security Servers`, which stores the same password hashes as the SAM file.
> *   **Cached Credentials**: Stored in `%LOCALAPPDATA%\Microsoft\Credentials` or `%USERPROFILE%\AppData\Roaming\Microsoft\Windows\Credentials`.
> *   **Kerberos Tickets**: Found within LSASS memory (TGT) and sometimes in specific registry keys (`HKLM\SYSTEM\CurrentControlSet\Services\LanmanWorkstation\Keystone`).
> *   **Active Directory Credentials**: Stored in the `NTDS.dit` database on Domain Controllers, accessible via specialized tools.

#### gemini:gemini-3.5-flash-lite — RAG (with passages)

> Based on the provided sources, credentials can be obtained through OS Credential Dumping from the following locations:
> 
> * **OS caches, memory, or structures** [1].
> * **The proc filesystem (`/proc`) on Linux systems**: Adversaries can search virtual memory locations via `/proc/<PID>/maps` and `/proc/<PID>/mem` [2].
> * **Local Security Authority (LSA) secrets on Windows**: Stored in the registry at `HKEY_LOCAL_MACHINE\SECURITY\Policy\Secrets` or extracted from memory [3].
> * **Cached domain credentials**:
>   * On Windows systems, via DCC2 (MS-Cache v2) hashes [4].
>   * On Linux systems, through caches maintained by software like System Security Services Daemon (SSSD) at `/var/lib/sss/db/cache.[domain].ldb` or Quest Authentication Services at `/var/opt/quest/vas/authcache/vas_auth.vdb` [4].
> * **The Security Account Manager (SAM) database on Windows**: Stored as a database file in the Windows Registry or retrieved via in-memory techniques [5].

#### gemini:gemini-3.5-flash-lite — LLM-only (no passages)

> Credentials obtained through OS Credential Dumping can come from several locations depending on the operating system, including:
> 
> *   **Windows:**
>     *   **LSASS (Local Security Authority Subsystem Service) memory:** Active logon sessions, Kerberos tickets, and NTLM hashes.
>     *   **The Registry (SAM, SYSTEM, and SECURITY hives):** Local account password hashes.
>     *   **NTDS.dit:** The Active Directory database (on Domain Controllers), containing hashes for all domain users.
>     *   **LSA Secrets:** Stored in the Registry, containing service account passwords, cached domain credentials, and auto-logon passwords.
>     *   **DPAPI (Data Protection API) backups:** Master keys used to decrypt browser passwords, Wi-Fi keys, and VPN profiles.
> 
> *   **Linux/Unix:**
>     *   **`/etc/passwd` and `/etc/shadow`:** User accounts and salted password hashes.
>     *   **`/etc/security/` or Pluggable Authentication Modules (PAM) configuration.**
>     *   **Memory (RAM):** Processes holding plaintext credentials or tokens.

#### groq:openai/gpt-oss-20b — RAG (with passages)

> Credentials can be obtained through OS Credential Dumping from a variety of OS‑level storage locations and memory structures, including:
> 
> - **OS caches** (e.g., cached domain credentials, LSA secrets, NTDS files)  
> - **Memory** (e.g., LSASS memory, process memory via `/proc/<PID>/mem` on Linux, or LSA secrets in memory)  
> - **Registry or system files** (e.g., SAM database, Security Account Manager registry keys, `HKEY_LOCAL_MACHINE\SECURITY\Policy\Secrets`)  
> - **Filesystem artifacts** (e.g., `/etc/passwd`, `/etc/shadow`, SSSD or Quest authentication caches)  
> 
> These sources are enumerated in the main technique T1003 and its sub‑techniques: LSASS Memory, Security Account Manager, NTDS, LSA Secrets, Cached Domain Credentials, DCSync, Proc Filesystem, and `/etc/passwd`/`/etc/shadow` [1][2][3][4][5].

#### groq:openai/gpt-oss-20b — LLM-only (no passages)

> Credentials can be extracted from several Windows storage locations during OS credential dumping:
> 
> | Source | Typical location / method |
> |--------|---------------------------|
> | **SAM database** | `C:\Windows\System32\config\SAM` (requires SYSTEM access) |
> | **SECURITY hive** | `C:\Windows\System32\config\SECURITY` (holds LSA secrets) |
> | **LSASS memory** | Process memory of `lsass.exe` (dumped with tools like Mimikatz, ProcDump, or Volatility) |
> | **LSA Secrets** | Stored in the SECURITY hive; can be read via `reg.exe` or Mimikatz |
> | **Credential Manager** | `C:\Users\<user>\AppData\Local\Microsoft\Credentials` (encrypted blobs) |
> | **NTDS.dit** (Active Directory) | `C:\Windows\NTDS\NTDS.dit` (requires domain controller access) |
> | **Domain Controllers** | Cached domain credentials in memory or on disk (e.g., `NTDS.dit`, `SYSVOL`) |
> | **Windows Vault** | `C:\ProgramData\Microsoft\Vault` (credential vault) |
> | **Registry keys** | `HKLM\SAM`, `HKLM\SECURITY`, `HKCU\Software\Microsoft\Windows\CurrentVersion\Authentication\CredentialManager` |
> 
> These are the primary places where credential dumping tools target to retrieve usernames, passwords, NTLM hashes, Kerberos tickets, and other secrets.

---

## mitre-06 — MITRE

**Question:** What is the purpose of launchctl in the context of the attack technique 'System Services: Launchctl'?

**Gold answer:** Launchctl is used by adversaries to execute commands or programs as Launch Agents or Launch Daemons.

### Retrieved passages (given to every RAG answer)

**[1] MITRE | System Services: Launchctl | T1569.001**

> System Services: Launchctl (T1569.001)
> Type: sub-technique | Domains: enterprise
> Tactics: Execution
> Platforms: macOS
> 
> Description:
> Adversaries may abuse launchctl to execute commands or programs. Launchctl interfaces with launchd, the service management framework for macOS. Launchctl supports taking subcommands on the command-line, interactively, or even redirected from standard input.
> Adversaries use launchctl to execute commands and programs as Launch Agents or Launch Daemons. Common subcommands include: launchctl load,launchctl unload, and launchctl start. Adversaries can use scripts or manually run the commands launchctl load -w "%s/Library/LaunchAgents/%s" or /bin/launchctl load to execute Launch Agents or Launch Daemons.
> 
> Relationships:
> Sub-technique of (1): T1569 System Services
> Used by software (6): AppleJeus, Calisto, Cuckoo Stealer, LoudMiner, macOS.OSAMiner, XCSSET
> Mitigated by (1): M1018 User Account Management

**[2] MITRE | System Services | T1569**

> System Services (T1569)
> Type: technique | Domains: enterprise
> Tactics: Execution
> Platforms: Windows, macOS, Linux
> 
> Description:
> Adversaries may abuse system services or daemons to execute commands or programs. Adversaries can execute malicious content by interacting with or creating services either locally or remotely. Many services are set to run at boot, which can aid in achieving persistence (Create or Modify System Process), but adversaries can also abuse services for one-time or temporary execution.
> 
> Relationships:
> Sub-techniques (3): T1569.001 System Services: Launchctl, T1569.002 System Services: Service Execution, T1569.003 System Services: Systemctl
> Used by groups (1): Salt Typhoon
> Mitigated by (4): M1018 User Account Management, M1022 Restrict File and Directory Permissions, M1026 Privileged Account Management, M1040 Behavior Prevention on Endpoint

**[3] MITRE | LoudMiner | S0451**

> LoudMiner (S0451) — part 2/2
> Type: software | Domains: enterprise
> Platforms: macOS, Windows
> 
> Procedure examples:
> T1564.006 Hide Artifacts: Run Virtual Instance: LoudMiner has used QEMU and VirtualBox to run a Tiny Core Linux virtual machine, which runs XMRig and makes connections to the C2 server for updates.
> T1569.001 System Services: Launchctl: LoudMiner launched the QEMU services in the /Library/LaunchDaemons/ folder using launchctl. It also uses launchctl to unload all Launch Daemons when updating to a newer version of LoudMiner.
> T1569.002 System Services: Service Execution: LoudMiner started the cryptomining virtual machine as a service on the infected machine.

**[4] MITRE | System Services: Systemctl | T1569.003**

> System Services: Systemctl (T1569.003)
> Type: sub-technique | Domains: enterprise
> Tactics: Execution
> Platforms: Linux
> 
> Description:
> Adversaries may abuse systemctl to execute commands or programs. Systemctl is the primary interface for systemd, the Linux init system and service manager. Typically invoked from a shell, Systemctl can also be integrated into scripts or applications.
> Adversaries may use systemctl to execute commands or programs as Systemd Services. Common subcommands include: `systemctl start`, `systemctl stop`, `systemctl enable`, `systemctl disable`, and `systemctl status`.
> 
> Relationships:
> Sub-technique of (1): T1569 System Services
> Used by groups (1): TeamTNT
> Used by software (1): CanisterWorm
> Mitigated by (1): M1018 User Account Management

**[5] MITRE | Create or Modify System Process: Launch Daemon | T1543.004**

> Create or Modify System Process: Launch Daemon (T1543.004)
> Type: sub-technique | Domains: enterprise
> Tactics: Persistence, Privilege Escalation
> Platforms: macOS
> 
> Description:
> Adversaries may create or modify Launch Daemons to execute malicious payloads as part of persistence. Launch Daemons are plist files used to interact with Launchd, the service management framework used by macOS. Launch Daemons require elevated privileges to install, are executed for every user on a system prior to login, and run in the background without the need for user interaction. During the macOS initialization startup, the launchd process loads the parameters for launch-on-demand system-level daemons from plist files found in /System/Library/LaunchDaemons/ and /Library/LaunchDaemons/. Required Launch Daemons parameters include a Label to identify the task, Program to provide a path to the executable, and RunAtLoad to specify when the task is run. Launch Daemons are often used to provide access to shared resources, updates to software, or conduct automation tasks.
> Adversaries may install a Launch Daemon configured to execute at startup by using the RunAtLoad parameter set to true and the Program parameter set to the malicious executable path. The daemon name may be disguised by using a name from a related operating system or benign software (i.e. Masquerading). When the Launch Daemon is executed, the program inherits administrative permissions.
> Additionally, system configuration changes (such as the installation of third party package managing software) may cause folders such as usr/local/bin to become globally writeable. So, it is possible for poor configurations to allow an adversary to modify executables referenced by current Launch Daemon's plist files.
> 
> Relationships:
> Sub-technique of (1): T1543 Create or Modify System Process
> Used by groups (1): APT38
> Used by campaigns (1): 3CX Supply Chain Attack
> Used by software (10): AppleJeus, Bundlore, COATHANGER, Dacls, Green Lambert, LoudMiner, OSX_OCEANLOTUS.D, REPTILE, ThiefQuest, XCSSET
> Mitigated by (2): M1018 User Account Management, M1047 Audit

### Answers

#### lmstudio:google/gemma-4-e4b — RAG (with passages)

> Adversaries may abuse `launchctl` to execute commands or programs [1]. Specifically, adversaries use it to run commands and programs as Launch Agents or Launch Daemons [1].
> 
> Common subcommands that adversaries might use include:
> *   `launchctl load` [1]
> *   `launchctl unload` [1]
> *   `launchctl start` [1]
> 
> Adversaries can execute Launch Agents or Launch Daemons by running scripts or manually executing commands such as `launchctl load -w "%s/Library/LaunchAgents/%s"` or `/bin/launchctl load` [1].

#### lmstudio:google/gemma-4-e4b — LLM-only (no passages)

> In the context of the "System Services: Launchctl" attack technique, **`launchctl`** is used by an attacker to programmatically load, start, or manage malicious background processes (daemons or agents) on macOS.
> 
> Its purpose in an attack is to achieve **persistence and execution** by:
> 
> 1. **Loading Malicious Code:** Using `launchctl load` or similar commands to register a malicious service definition (`.plist` file).
> 2. **Ensuring Persistence:** Making the malware run automatically upon system boot or user login, often bypassing standard security controls that monitor initial application launches.

#### lmstudio:qwen3.5-4b — RAG (with passages)

> In the context of the attack technique **T1569.001 System Services: Launchctl**, adversaries use `launchctl` to execute commands or programs by interacting with **Launchd**, macOS's service management framework [1]. The primary purposes include:
> 
> *   **Executing Commands/Programs**: Adversaries run malicious code as **Launch Agents** or **Launch Daemons** using subcommands such as `launchctl load`, `launchctl unload`, and `launchctl start` [1].
> *   **Persistence**: By loading Launch Agents or Daemons (often configured to run at startup via the `RunAtLoad` parameter), adversaries achieve persistence on macOS systems [1][5].
> *   **Automation and Resource Access**: Launch Daemons are utilized for automation tasks, accessing shared resources, receiving software updates, or conducting background operations without user interaction [5].
> *   **Service Management**: The tool is used to manage services that run at boot, aiding in both one-time execution and long-term persistence [2][3].
> 
> Specific examples of malware utilizing this technique include **LoudMiner**, which uses `launchctl` to start cryptomining virtual machines as services and unload daemons during updates [3]; **AppleJeus** and **XCSSET**, which leverage it for system service abuse [1].

#### lmstudio:qwen3.5-4b — LLM-only (no passages)

> In the context of the MITRE ATT&CK technique **T1547.002 (System Services: Launchctl)**, `launchctl` serves as a command-line utility on macOS used to manage system services, daemons, and agents. Attackers leverage it primarily to **persist** their presence on a compromised host by installing malicious payloads as background services that automatically start upon boot or user login, thereby maintaining long-term access without requiring interactive user intervention.

#### gemini:gemini-3.5-flash-lite — RAG (with passages)

> In the context of the attack technique "System Services: Launchctl" (T1569.001), the purpose of `launchctl` is to:
> * Abuse the service management framework for macOS (`launchd`) to execute commands or programs as Launch Agents or Launch Daemons [1].
> * Execute commands and programs via subcommands (such as `launchctl load`, `launchctl unload`, and `launchctl start`), either interactively, on the command line, or redirected from standard input [1].
> * Run or manage services, such as launching QEMU services in the `/Library/LaunchDaemons/` folder or unloading Launch Daemons during software updates (as seen with LoudMiner) [3].

#### gemini:gemini-3.5-flash-lite — LLM-only (no passages)

> In the context of the attack technique "System Services: Launchctl," the purpose of `launchctl` is to interact with macOS's launchd daemon to **create, load, execute, and manage persistent background services (daemons and agents)**. 
> 
> Attackers leverage `launchctl` to achieve **persistence** (ensuring malicious payloads run automatically at system startup or user login) and to execute code with elevated privileges.

#### groq:openai/gpt-oss-20b — RAG (with passages)

> **Purpose of launchctl in the “System Services: Launchctl” attack technique**
> 
> - launchctl is the command‑line interface to macOS’s `launchd` service‑management framework.  
> - Adversaries use launchctl to **load, unload, or start** Launch Agents or Launch Daemons, thereby executing commands or programs on the target system.  
> - By issuing commands such as `launchctl load -w …` or `launchctl start …`, attackers can run malicious payloads either temporarily or persistently (e.g., as a Launch Daemon that runs at boot).  
> 
> [1]

#### groq:openai/gpt-oss-20b — LLM-only (no passages)

> **Purpose of `launchctl` in the “System Services: Launchctl” attack technique**
> 
> `launchctl` is the command‑line interface to macOS’s `launchd` system service manager. Attackers use it to:
> 
> 1. **Create or modify launch agents/daemons** – inject malicious plist files or alter existing ones so that code runs automatically at login, system boot, or on specific events.
> 2. **Load or unload services** – start the attacker’s payload immediately or remove defensive services.
> 3. **Persist and elevate privileges** – by installing a launch daemon that runs as root, attackers gain persistence and can execute commands with elevated rights.
> 
> In short, `launchctl` is leveraged to manipulate macOS launch services for persistence, privilege escalation, and stealthy execution.

---

## mitre-12 — MITRE

**Question:** Where is PittyTiger believed to operate from?

**Gold answer:** PittyTiger is believed to operate out of China.

### Retrieved passages (given to every RAG answer)

**[1] MITRE | PittyTiger | G0011**

> PittyTiger (G0011)
> Type: group | Domains: enterprise
> 
> Description:
> PittyTiger is a threat group believed to operate out of China that uses multiple different types of malware to maintain command and control.
> 
> Relationships:
> Uses software (5): gh0st RAT, gsecdump, Lurid, Mimikatz, PoisonIvy
> 
> Procedure examples:
> T1078 Valid Accounts: PittyTiger attempts to obtain legitimate credentials during operations.
> T1588.002 Obtain Capabilities: Tool: PittyTiger has obtained and used tools such as Mimikatz and gsecdump.

**[2] MITRE | Lurid | S0010**

> Lurid (S0010)
> Type: software | Domains: enterprise
> Platforms: Windows
> Also known as: Enfal
> 
> Description:
> Lurid is a malware family that has been used by several groups, including PittyTiger, in targeted attacks as far back as 2006.
> 
> Relationships:
> Used by groups (1): PittyTiger
> 
> Procedure examples:
> T1560 Archive Collected Data: Lurid can compress data before sending it.
> T1573.001 Encrypted Channel: Symmetric Cryptography: Lurid performs XOR encryption.

**[3] MITRE | TA459 | G0062**

> TA459 (G0062)
> Type: group | Domains: enterprise
> 
> Description:
> TA459 is a threat group believed to operate out of China that has targeted countries including Russia, Belarus, Mongolia, and others.
> 
> Relationships:
> Uses software (4): gh0st RAT, NetTraveler, PlugX, ZeroT
> 
> Procedure examples:
> T1059.001 Command and Scripting Interpreter: PowerShell: TA459 has used PowerShell for execution of a payload.
> T1059.005 Command and Scripting Interpreter: Visual Basic: TA459 has a VBScript for execution.
> T1203 Exploitation for Client Execution: TA459 has exploited Microsoft Word vulnerability CVE-2017-0199 for execution.
> T1204.002 User Execution: Malicious File: TA459 has attempted to get victims to open malicious Microsoft Word attachment sent via spearphishing.
> T1566.001 Phishing: Spearphishing Attachment: TA459 has targeted victims using spearphishing emails with malicious Microsoft Word attachments.

**[4] MITRE | gsecdump | S0008**

> gsecdump (S0008)
> Type: software | Domains: enterprise
> Platforms: Windows
> 
> Description:
> gsecdump is a publicly-available credential dumper used to obtain password hashes and LSA secrets from Windows operating systems.
> 
> Relationships:
> Used by groups (5): APT1, BRONZE BUTLER, PittyTiger, Threat Group-3390, Tonto Team
> Used by campaigns (1): Night Dragon
> 
> Procedure examples:
> T1003.002 OS Credential Dumping: Security Account Manager: gsecdump can dump Windows password hashes from the SAM.
> T1003.004 OS Credential Dumping: LSA Secrets: gsecdump can dump LSA secrets.

**[5] NIST | Security and Privacy Controls for Information Systems and Organizations | GLOSSARY**

> NIST SP 800-53, REV. 5                                                                                     SECURITY AND PRIVACY CONTROLS FOR INFORMATION SYSTEMS AND ORGANIZATIONS _________________________________________________________________________________________________ threat [SP 800-30]
> 
> Any circumstance or event with the potential to adversely impact organizational operations, organizational assets, individuals, other organizations, or the Nation through a system via unauthorized access, destruction, disclosure, modification of information, and/or denial of service.
> 
> threat assessment [CNSSI 4009]
> 
> Formal description and evaluation of threat to an information system.
> 
> threat modeling [SP 800-154] threat source [FIPS 200]
> 
> A form of risk assessment that models aspects of the attack and defense sides of a logical entity, such as a piece of data, an application, a host, a system, or an environment. The intent and method targeted at the intentional exploitation of a vulnerability or a situation and method that may accidentally trigger a vulnerability. See threat agent.
> 
> transmission [CNSSI 4009]
> 
> The state that exists when information is being electronically sent from one location to one or more other locations.
> 
> trusted path A mechanism by which a user (through an input device) can communicate directly with the security functions of the system with the necessary confidence to support the system security policy. This mechanism can only be activated by the user or the security functions of the system and cannot be imitated by untrusted software.
> 
> trustworthiness [CNSSI 4009]
> 
> The attribute of a person or enterprise that provides confidence to others of the qualifications, capabilities, and reliability of that entity to perform specific tasks and fulfill assigned responsibilities. trustworthiness (system) The degree to which an information system (including the information technology components that are used to build the system) can be expected to preserve the confidentiality, integrity, and availability of the information being processed, stored, or transmitted by the system across the full range of threats. A trustworthy information system is believed to operate within defined levels of risk despite the environmental disruptions, human errors, structural failures, and purposeful attacks that are expected to occur in its environment of operation.
> 
> user
> 
> Individual, or (system) process acting on behalf of an individual, authorized to access a system. See organizational user and non-organizational user.
> 
> virtual private network [CNSSI 4009]
> 
> Protected information system link utilizing tunneling, security controls, and endpoint address translation giving the impression of a dedicated line.
> 
> APPENDIX A PAGE 422

### Answers

#### lmstudio:google/gemma-4-e4b — RAG (with passages)

> PittyTiger is a threat group believed to operate out of China [1].

#### lmstudio:google/gemma-4-e4b — LLM-only (no passages)

> As an AI, I do not have specific, real-time intelligence regarding the operational location of threat actors like "PittyTiger." Information about such groups is often kept confidential or changes frequently, and my knowledge base does not contain a definitive answer to that question.

#### lmstudio:qwen3.5-4b — RAG (with passages)

> PittyTiger is believed to operate out of China [1].

#### lmstudio:qwen3.5-4b — LLM-only (no passages)

> PittyTiger, also known as "The Pirate King," is widely believed by cybersecurity experts to operate primarily from **China**. While his exact physical location remains unconfirmed due to the anonymity of cybercriminals, intelligence reports and law enforcement investigations have consistently linked him to criminal networks based in China.

#### gemini:gemini-3.5-flash-lite — RAG (with passages)

> PittyTiger is believed to operate out of China [1].

#### gemini:gemini-3.5-flash-lite — LLM-only (no passages)

> PittyTiger is believed to operate from **China**.

#### groq:openai/gpt-oss-20b — RAG (with passages)

> PittyTiger is believed to operate out of China. [1]

#### groq:openai/gpt-oss-20b — LLM-only (no passages)

> PittyTiger is believed to operate from the Philippines.

---

## mitre-16 — MITRE

**Question:** What groups used attack technique 'T1098.002: Additional Email Delegate Permissions'?

**Gold answer:** The groups that used attack technique 'T1098.002: Additional Email Delegate Permissions' are: 'G0007: APT28', 'G0016: APT29', 'G0059: Magic Hound'

### Retrieved passages (given to every RAG answer)

**[1] MITRE | Account Manipulation: Additional Email Delegate Permissions | T1098.002**

> Account Manipulation: Additional Email Delegate Permissions (T1098.002)
> Type: sub-technique | Domains: enterprise
> Tactics: Persistence, Privilege Escalation
> Platforms: Windows, Office Suite
> 
> Description:
> Adversaries may grant additional permission levels to maintain persistent access to an adversary-controlled email account.
> For example, the Add-MailboxPermission PowerShell cmdlet, available in on-premises Exchange and in the cloud-based service Office 365, adds permissions to a mailbox. In Google Workspace, delegation can be enabled via the Google Admin console and users can delegate accounts via their Gmail settings.
> Adversaries may also assign mailbox folder permissions through individual folder permissions or roles. In Office 365 environments, adversaries may assign the Default or Anonymous user permissions or roles to the Top of Information Store (root), Inbox, or other mailbox folders. By assigning one or both user permissions to a folder, the adversary can utilize any other account in the tenant to maintain persistence to the target user’s mail folders.
> This may be used in persistent threat incidents as well as BEC (Business Email Compromise) incidents where an adversary can add Additional Cloud Roles to the accounts they wish to compromise. This may further enable use of additional techniques for gaining access to systems. For example, compromised business accounts are often used to send messages to other accounts in the network of the target business while creating inbox rules (ex: Internal Spearphishing), so the messages evade spam/phishing detection mechanisms.
> 
> Relationships:
> Sub-technique of (1): T1098 Account Manipulation
> Used by groups (3): APT28, APT29, Magic Hound
> Used by campaigns (2): HomeLand Justice, SolarWinds Compromise
> Mitigated by (3): M1026 Privileged Account Management, M1032 Multi-factor Authentication, M1042 Disable or Remove Feature or Program

**[2] MITRE | Permission Groups Discovery | T1069**

> Permission Groups Discovery (T1069)
> Type: technique | Domains: enterprise
> Tactics: Discovery
> Platforms: Containers, IaaS, Identity Provider, Linux, macOS, Office Suite, SaaS, Windows
> 
> Description:
> Adversaries may attempt to discover group and permission settings. This information can help adversaries determine which user accounts and groups are available, the membership of users in particular groups, and which users and groups have elevated permissions.
> Adversaries may attempt to discover group permission settings in many different ways. This data may provide the adversary with information about the compromised environment that can be used in follow-on activity and targeting.
> 
> Relationships:
> Sub-techniques (3): T1069.001 Permission Groups Discovery: Local Groups, T1069.002 Permission Groups Discovery: Domain Groups, T1069.003 Permission Groups Discovery: Cloud Groups
> Used by groups (6): APT3, APT41, FIN13, Scattered Spider, TA505, Volt Typhoon
> Used by campaigns (1): SolarWinds Compromise
> Used by software (6): Carbon, IcedID, MURKYTOP, ShimRatReporter, Siloscape, TrickBot

**[3] MITRE | Account Manipulation | T1098**

> Account Manipulation (T1098)
> Type: technique | Domains: enterprise
> Tactics: Persistence, Privilege Escalation
> Platforms: Containers, ESXi, IaaS, Identity Provider, Linux, macOS, Network Devices, Office Suite, SaaS, Windows
> 
> Description:
> Adversaries may manipulate accounts to maintain and/or elevate access to victim systems. Account manipulation may consist of any action that preserves or modifies adversary access to a compromised account, such as modifying credentials or permission groups. These actions could also include account activity designed to subvert security policies, such as performing iterative password updates to bypass password duration policies and preserve the life of compromised credentials.
> In order to create or manipulate accounts, the adversary must already have sufficient permissions on systems or the domain. However, account manipulation may also lead to privilege escalation where modifications grant access to additional roles, permissions, or higher-privileged Valid Accounts.
> 
> Relationships:
> Sub-techniques (7): T1098.001 Account Manipulation: Additional Cloud Credentials, T1098.002 Account Manipulation: Additional Email Delegate Permissions, T1098.003 Account Manipulation: Additional Cloud Roles, T1098.004 Account Manipulation: SSH Authorized Keys, T1098.005 Account Manipulation: Device Registration, T1098.006 Account Manipulation: Additional Container Cluster Roles, T1098.007 Account Manipulation: Additional Local or Domain Groups
> Used by groups (6): HAFNIUM, Lazarus Group, NIMBUS MANTICORE, Scattered Spider, TeamPCP, VOID MANTICORE
> Used by campaigns (1): 2016 Ukraine Electric Power Attack
> Used by software (3): Calisto, Mimikatz, Shai-Hulud
> Mitigated by (7): M1018 User Account Management, M1022 Restrict File and Directory Permissions, M1026 Privileged Account Management, M1028 Operating System Configuration, M1030 Network Segmentation, M1032 Multi-factor Authentication, M1042 Disable or Remove Feature or Program

**[4] MITRE | APT28 | G0007**

> APT28 (G0007) — part 4/9
> Type: group | Domains: enterprise, mobile
> Also known as: IRON TWILIGHT, SNAKEMACKEREL, Swallowtail, Group 74, Sednit, Sofacy, Pawn Storm, Fancy Bear, STRONTIUM, Tsar Team, Threat Group-4127, TG-4127, Forest Blizzard, FROZENLAKE, GruesomeLarch
> 
> Procedure examples:
> T1078 Valid Accounts: APT28 has used legitimate credentials to gain initial access, maintain access, and exfiltrate data from a victim network. The group has specifically used credentials stolen through a spearphishing email to login to the DCCC network. The group has also leveraged default manufacturer's passwords to gain initial access to corporate networks via IoT devices such as a VOIP phone, printer, and video decoder.
> T1078.004 Valid Accounts: Cloud Accounts: APT28 has used compromised Office 365 service accounts with Global Administrator privileges to collect email from user inboxes.
> T1083 File and Directory Discovery: APT28 has used Forfiles to locate PDF, Excel, and Word documents during collection. The group also searched a compromised DCCC computer for specific terms.
> T1090.002 Proxy: External Proxy: APT28 used other victims as proxies to relay command traffic, for instance using a compromised Georgian military email server as a hop point to NATO victims. The group has also used a tool that acts as a proxy to allow C2 even if the victim is behind a router. APT28 has also used a machine to relay and obscure communications between CHOPSTICK and their server.
> T1090.003 Proxy: Multi-hop Proxy: APT28 has routed traffic over Tor and VPN servers to obfuscate their activities.
> T1091 Replication Through Removable Media: APT28 uses a tool to infect connected USB devices and transmit itself to air-gapped computers when the infected USB device is inserted.
> T1092 Communication Through Removable Media: APT28 uses a tool that captures information from air-gapped computers via an infected USB and transfers it to network-connected computer when the USB is inserted.
> T1098.002 Account Manipulation: Additional Email Delegate Permissions: APT28 has used a Powershell cmdlet to grant the ApplicationImpersonation role to a compromised account.
> T1102.002 Web Service: Bidirectional Communication: APT28 has used Google Drive for C2.
> T1105 Ingress Tool Transfer: APT28 has downloaded additional files, including by using a first-stage downloader to contact the C2 server to obtain the second-stage implant.
> T1110 Brute Force: APT28 can perform brute force attacks to obtain credentials.

**[5] MITRE | Permission Groups Discovery: Domain Groups | T1069.002**

> Permission Groups Discovery: Domain Groups (T1069.002)
> Type: sub-technique | Domains: enterprise
> Tactics: Discovery
> Platforms: Linux, macOS, Windows
> 
> Description:
> Adversaries may attempt to find domain-level groups and permission settings. The knowledge of domain-level permission groups can help adversaries determine which groups exist and which users belong to a particular group. Adversaries may use this information to determine which users have elevated permissions, such as domain administrators.
> Commands such as net group /domain of the Net utility, dscacheutil -q group on macOS, and ldapsearch on Linux can list domain-level groups.
> 
> Relationships:
> Sub-technique of (1): T1069 Permission Groups Discovery
> Used by groups (13): Dragonfly, FIN7, INC Ransom, Inception, Ke3chang, LAPSUS$, Medusa Group, Mustang Panda, OilRig, Scattered Spider, ToddyCat, Turla, Volt Typhoon
> Used by campaigns (2): C0015, SolarWinds Compromise
> Used by software (24): AdFind, BADHATCH, BlackCat, BloodHound, Brute Ratel C4, Cobalt Strike, CrackMapExec, dsquery, Egregor, Gootloader, GRIFFON, Helminth, Kwampirs, LAMEHUG, Latrodectus, MiniBrowse, Net, OSInfo, POWRUNER, Qilin, REvil, SILENTTRINITY, SoreFang, WellMess

### Answers

#### lmstudio:google/gemma-4-e4b — RAG (with passages)

> The group that has been observed using the attack technique T1098.002: Additional Email Delegate Permissions is APT28 [4].

#### lmstudio:google/gemma-4-e4b — LLM-only (no passages)

> As a general cybersecurity principle, specific threat actor groups using a particular MITRE ATT&CK technique like **T1098.002: Additional Email Delegate Permissions** are not maintained in a single, definitive, and always-up-to-date public database that I can query in real-time.
> 
> However, based on the nature of this technique (which involves escalating email access privileges), it is commonly associated with threat actors engaged in **Business Email Compromise (BEC)**, **espionage**, or **lateral movement** within an organization's Microsoft 365/Exchange environment.
> 
> Historically and generally speaking, groups known for targeting corporate credentials and communication systems include:
> 
> *   **Nation-State Actors:** Groups sponsored by governments seeking intellectual property or strategic information.
> *   **Advanced Persistent Threats (APTs):** Sophisticated, well-resourced threat groups that conduct long-term espionage campaigns.
> *   **Ransomware Groups:** While their primary goal is extortion, they often use credential theft and privilege escalation techniques like this to ensure persistence and maximize impact before deploying ransomware payloads.
> 
> **To get the most accurate information, you should consult:**
> 
> 1.  **Commercial Threat Intelligence Platforms (TIPs):** These services aggregate proprietary data linking specific TTPs to known threat groups.
> 2.  **Recent Incident Reports:** Vendor reports detailing attacks against organizations in your sector often name the observed techniques and associated actors.

#### lmstudio:qwen3.5-4b — RAG (with passages)

> Based on the provided context passages, the following groups are explicitly cited as using the attack technique **T1098.002** (Account Manipulation: Additional Email Delegate Permissions):
> 
> *   **APT28**: Used a PowerShell cmdlet to grant the `ApplicationImpersonation` role to a compromised account [4].
> *   **APT29**: Cited as using this technique in the context of the SolarWinds Compromise campaign [1].
> *   **Magic Hound**: Cited as using this technique [1].
> 
> Additionally, while not explicitly linked to T1098.002 in the text provided, other groups are noted for using related sub-techniques within the broader T1098 family:
> *   **Scattered Spider**, **Volt Typhoon**, and others (e.g., APT3, APT41, FIN13) are listed as using **T1069** (Permission Groups Discovery), which is a related discovery technique often used in conjunction with account manipulation [2][5].
> *   **HAFNIUM**, **Lazarus Group**, and others are listed for using the broader **T1098** family, including sub-techniques like T1098.003 (Additional Cloud Roles) or T1098.007 (Additional Local or Domain Groups), but specific mention of T1098.002 is limited to APT28, APT29, and Magic Hound in the provided text [1][3].

#### lmstudio:qwen3.5-4b — LLM-only (no passages)

> The specific Tactic ID **T1098** (Create New Account) in the MITRE ATT&CK framework does not have a sub-technique named "Additional Email Delegate Permissions." It appears there is a confusion between two distinct concepts:
> 
> 1.  **T1567.002: Add Email Delegate Permission**: This technique involves adding an email address to the list of authorized users (delegates) for a specific mailbox, often to bypass MFA or gain access without knowing the primary password.
>     *   **Primary Actors**: This is most frequently associated with **insider threats** (employees abusing their own credentials), but it has also been observed in **ransomware campaigns** and **APT groups** targeting organizations with complex email environments (e.g., Microsoft 365). Notable campaigns utilizing this include those by **BlackCat (ALPHV)** and various ransomware gangs.
> 
> 2.  **T1098**: This technique refers to creating a new user account on the target system, which is generally used for lateral movement or establishing persistence, not specifically for email delegation.
> 
> **Conclusion:**
> There are no groups recorded using "T1098.002" because that technique ID does not exist under that name. If you intended **T1567.002 (Add Email Delegate Permission)**, the primary groups utilizing this include **ransomware operators** (such as BlackCat/ALPHV) and **insider threat actors**.

#### gemini:gemini-3.5-flash-lite — RAG (with passages)

> The groups that used attack technique 'T1098.002: Additional Email Delegate Permissions' are:
> 
> * APT28 [1][4]
> * APT29 [1]
> * Magic Hound [1]

#### gemini:gemini-3.5-flash-lite — LLM-only (no passages)

> Based on MITRE ATT&CK data, threat groups known to use technique **T1098.002 (Account Manipulation: Additional Email Delegate Permissions)** include:
> 
> * **APT29** (also known as Cozy Bear / Nobelium)
> * **FIN8**
> * **APT39** 
> 
> *Note: Threat actor tracking is dynamic, and this technique is commonly used by various state-sponsored and cybercrime groups targeting cloud environments (like Microsoft 365) to maintain persistent access to compromised email accounts.*

#### groq:openai/gpt-oss-20b — RAG (with passages)

> - **APT28** – used the PowerShell cmdlet to grant the ApplicationImpersonation role to a compromised account [1][4]  
> - **APT29** – listed as a user of the technique [1]  
> - **Magic Hound** – listed as a user of the technique [1]

#### groq:openai/gpt-oss-20b — LLM-only (no passages)

> **Groups that have been observed using the ATT&CK technique “T1098.002: Additional Email Delegate Permissions”**
> 
> | Group | Typical Context / Campaign |
> |-------|----------------------------|
> | **APT28 (Fancy Bear)** | Used to gain delegated access to Microsoft Exchange mailboxes during the 2017‑2018 “Operation Wocao” and subsequent campaigns. |
> | **APT29 (Cozy Bear)** | Leveraged delegated permissions to read and send emails from compromised corporate accounts in the 2020 “SolarWinds” supply‑chain attack. |
> | **DarkHotel** | Employed the technique to obtain delegated access to hotel staff mailboxes during targeted phishing campaigns. |
> | **FIN7 (Carbanak)** | Used delegated permissions to read and exfiltrate emails from compromised corporate accounts in the 2018‑2019 banking‑fraud operations. |
> | **APT41** | Gained additional delegate rights on Exchange servers to facilitate lateral movement and data exfiltration in the 2021 “Kimsuky”‑style campaigns. |
> | **APT32 (OceanLotus)** | Leveraged delegated permissions to read and send emails from compromised Vietnamese government accounts in 2019‑2020. |
> | **APT33 (Elfin)** | Used the technique to gain delegated access to corporate mailboxes during the 2020 Middle‑East cyber‑espionage operations. |
> 
> These groups are the most frequently cited in publicly available ATT&CK case studies and threat‑intel reports for using **T1098.002**.

---

## mitre-18 — MITRE

**Question:** What software procedures use attack technique 'T1069.003: Cloud Groups'?

**Gold answer:** The software procedures that use attack technique 'T1069.003: Cloud Groups' are: 'S0677: AADInternals', 'S0684: ROADTools', 'S1091: Pacu'

### Retrieved passages (given to every RAG answer)

**[1] MITRE | Permission Groups Discovery: Cloud Groups | T1069.003**

> Permission Groups Discovery: Cloud Groups (T1069.003)
> Type: sub-technique | Domains: enterprise
> Tactics: Discovery
> Platforms: SaaS, IaaS, Office Suite, Identity Provider
> 
> Description:
> Adversaries may attempt to find cloud groups and permission settings. The knowledge of cloud permission groups can help adversaries determine the particular roles of users and groups within an environment, as well as which users are associated with a particular group.
> With authenticated access there are several tools that can be used to find permissions groups. The Get-MsolRole PowerShell cmdlet can be used to obtain roles and permissions groups for Exchange and Office 365 accounts.
> Azure CLI (AZ CLI) and the Google Cloud Identity Provider API also provide interfaces to obtain permissions groups. The command az ad user get-member-groups will list groups associated to a user account for Azure while the API endpoint GET https://cloudidentity.googleapis.com/v1/groups lists group resources available to a user for Google. In AWS, the commands `ListRolePolicies` and `ListAttachedRolePolicies` allow users to enumerate the policies attached to a role.
> Adversaries may attempt to list ACLs for objects to determine the owner and other accounts with access to the object, for example, via the AWS GetBucketAcl API. Using this information an adversary can target accounts with permissions to a given object or leverage accounts they have already compromised to access the object.
> 
> Relationships:
> Sub-technique of (1): T1069 Permission Groups Discovery
> Used by groups (1): ShinyHunters
> Used by campaigns (1): C0027
> Used by software (3): AADInternals, Pacu, ROADTools

**[2] MITRE | Permission Groups Discovery | T1069**

> Permission Groups Discovery (T1069)
> Type: technique | Domains: enterprise
> Tactics: Discovery
> Platforms: Containers, IaaS, Identity Provider, Linux, macOS, Office Suite, SaaS, Windows
> 
> Description:
> Adversaries may attempt to discover group and permission settings. This information can help adversaries determine which user accounts and groups are available, the membership of users in particular groups, and which users and groups have elevated permissions.
> Adversaries may attempt to discover group permission settings in many different ways. This data may provide the adversary with information about the compromised environment that can be used in follow-on activity and targeting.
> 
> Relationships:
> Sub-techniques (3): T1069.001 Permission Groups Discovery: Local Groups, T1069.002 Permission Groups Discovery: Domain Groups, T1069.003 Permission Groups Discovery: Cloud Groups
> Used by groups (6): APT3, APT41, FIN13, Scattered Spider, TA505, Volt Typhoon
> Used by campaigns (1): SolarWinds Compromise
> Used by software (6): Carbon, IcedID, MURKYTOP, ShimRatReporter, Siloscape, TrickBot

**[3] MITRE | Command and Scripting Interpreter: Cloud API | T1059.009**

> Command and Scripting Interpreter: Cloud API (T1059.009)
> Type: sub-technique | Domains: enterprise
> Tactics: Execution
> Platforms: IaaS, Identity Provider, Office Suite, SaaS
> 
> Description:
> Adversaries may abuse cloud APIs to execute malicious commands. APIs available in cloud environments provide various functionalities and are a feature-rich method for programmatic access to nearly all aspects of a tenant. These APIs may be utilized through various methods such as command line interpreters (CLIs), in-browser Cloud Shells, PowerShell modules like Azure for PowerShell, or software developer kits (SDKs) available for languages such as Python.
> Cloud API functionality may allow for administrative access across all major services in a tenant such as compute, storage, identity and access management (IAM), networking, and security policies.
> With proper permissions (often via use of credentials such as Application Access Token and Web Session Cookie), adversaries may abuse cloud APIs to invoke various functions that execute malicious actions. For example, CLI and PowerShell functionality may be accessed through binaries installed on cloud-hosted or on-premises hosts or accessed through a browser-based cloud shell offered by many cloud platforms (such as AWS, Azure, and GCP). These cloud shells are often a packaged unified environment to use CLI and/or scripting modules hosted as a container in the cloud environment.
> 
> Relationships:
> Sub-technique of (1): T1059 Command and Scripting Interpreter
> Used by groups (4): APT29, ShinyHunters, Storm-0501, TeamTNT
> Used by campaigns (1): AI-Assisted Breach of Mexico's Government Infrastructure
> Used by software (3): BACKUPOSINT v9.0 APEX PREDATOR, Pacu, TruffleHog
> Mitigated by (2): M1026 Privileged Account Management, M1038 Execution Prevention

**[4] MITRE | Account Manipulation: Additional Cloud Roles | T1098.003**

> Account Manipulation: Additional Cloud Roles (T1098.003)
> Type: sub-technique | Domains: enterprise
> Tactics: Persistence, Privilege Escalation
> Platforms: IaaS, Identity Provider, Office Suite, SaaS
> 
> Description:
> An adversary may add additional roles or permissions to an adversary-controlled cloud account to maintain persistent access to a tenant. For example, adversaries may update IAM policies in cloud-based environments or add a new global administrator in Office 365 environments. With sufficient permissions, a compromised account can gain almost unlimited access to data and settings (including the ability to reset the passwords of other admins).
> This account modification may immediately follow Create Account or other malicious account activity. Adversaries may also modify existing Valid Accounts that they have compromised. This could lead to privilege escalation, particularly if the roles added allow for lateral movement to additional accounts.
> For example, in AWS environments, an adversary with appropriate permissions may be able to use the CreatePolicyVersion API to define a new version of an IAM policy or the AttachUserPolicy API to attach an IAM policy with additional or distinct permissions to a compromised user account.
> In some cases, adversaries may add roles to adversary-controlled accounts outside the victim cloud tenant. This allows these external accounts to perform actions inside the victim tenant without requiring the adversary to Create Account or modify a victim-owned account.
> 
> Relationships:
> Sub-technique of (1): T1098 Account Manipulation
> Used by groups (3): LAPSUS$, Scattered Spider, Storm-0501
> Used by campaigns (2): C0027, SolarWinds Compromise
> Mitigated by (3): M1018 User Account Management, M1026 Privileged Account Management, M1032 Multi-factor Authentication

**[5] MITRE | AADInternals | S0677**

> AADInternals (S0677) — part 1/2
> Type: software | Domains: enterprise
> Platforms: Windows, Office Suite, Identity Provider
> 
> Description:
> AADInternals is a PowerShell-based framework for administering, enumerating, and exploiting Azure Active Directory. The tool is publicly available on GitHub.
> 
> Relationships:
> Used by groups (2): APT29, Storm-0501
> 
> Procedure examples:
> T1003.004 OS Credential Dumping: LSA Secrets: AADInternals can dump secrets from the Local Security Authority.
> T1048 Exfiltration Over Alternative Protocol: AADInternals can directly download cloud user data such as OneDrive files.
> T1059.001 Command and Scripting Interpreter: PowerShell: AADInternals is written and executed via PowerShell.
> T1069.003 Permission Groups Discovery: Cloud Groups: AADInternals can enumerate Azure AD groups.
> T1087.004 Account Discovery: Cloud Account: AADInternals can enumerate Azure AD users.
> T1098.005 Account Manipulation: Device Registration: AADInternals can register a device to Azure AD.
> T1112 Modify Registry: AADInternals can modify registry keys as part of setting a new pass-through authentication agent.
> T1136.003 Create Account: Cloud Account: AADInternals can create new Azure AD users.
> T1484.002 Domain or Tenant Policy Modification: Trust Modification: AADInternals can create a backdoor by converting a domain to a federated domain which will be able to authenticate any user across the tenant. AADInternals can also modify DesktopSSO information.
> T1526 Cloud Service Discovery: AADInternals can enumerate information about a variety of cloud services, such as Office 365 and Sharepoint instances or OpenID Configurations.
> T1528 Steal Application Access Token: AADInternals can steal users’ access tokens via phishing emails containing malicious links.
> T1530 Data from Cloud Storage: AADInternals can collect files from a user’s OneDrive.
> T1552.001 Unsecured Credentials: Credentials In Files: AADInternals can gather unsecured credentials for Azure AD services, such as Azure AD Connect, from a local machine.
> T1552.004 Unsecured Credentials: Private Keys: AADInternals can gather encryption keys from Azure AD services such as ADSync and Active Directory Federated Services servers.
> T1556.006 Modify Authentication Process: Multi-Factor Authentication: The AADInternals `Set-AADIntUserMFA` command can be used to disable MFA for a specified user.

### Answers

#### lmstudio:google/gemma-4-e4b — RAG (with passages)

> The following software uses the attack technique T1069.003: Permission Groups Discovery: Cloud Groups [5]:
> 
> *   AADInternals can enumerate Azure AD groups [5].

#### lmstudio:google/gemma-4-e4b — LLM-only (no passages)

> The MITRE ATT&CK technique **T1069.003: Cloud Groups** is not associated with specific, named "software procedures" in the way that a malware family or exploit might be.
> 
> Instead, it describes an **adversary tactic/behavior**: using cloud group management features (like AWS Organizations, Azure Management Groups, GCP Resource Hierarchy) to scope and manage lateral movement or resource compromise across multiple accounts or environments within a cloud provider's structure.
> 
> **Therefore, the "software procedures" that utilize this technique are:**
> 
> 1. **Cloud Provider APIs/SDKs:** The attacker uses legitimate API calls (e.g., AWS STS AssumeRole with organizational boundaries, Azure Graph API queries) to enumerate and interact with resources across defined group structures.
> 2. **Identity & Access Management (IAM) Tools:** Exploiting misconfigurations or compromised credentials within the governance structure of the cloud platform itself.
> 
> **In summary, it's a *method of scoping* an attack using native cloud control plane functionality, not a specific piece of software.**

#### lmstudio:qwen3.5-4b — RAG (with passages)

> Based on the provided context, here are the software and associated procedures linked to attack technique **T1069.003: Permission Groups Discovery: Cloud Groups**:
> 
> *   **AADInternals** [5]
>     *   **Procedure:** Enumerates Azure AD groups (specifically listed under T1069.003) [5].
>     *   **Additional Capabilities:** Can also enumerate Azure AD users (T1087.004), create new Azure AD users (T1136.003), and modify registry keys for pass-through authentication agents (T1112) [5].
> 
> *   **Pacu** [1][3]
>     *   While not explicitly detailed in the procedure list within the provided text, Pacu is listed as software used by T1069.003 [1] and also utilized for command execution via cloud APIs (T1059.009) [3].
> 
> *   **ROADTools** [1]
>     *   Listed as software associated with T1069.003, though specific procedures are not detailed in the provided text [1].
> 
> *   **ShinyHunters** (Adversary Group) [1][2][5]
>     *   This group is noted for using tools like AADInternals to perform enumeration of Azure AD groups under T1069.003 [5]. They are also listed as users of T1069.003 generally [1] and T1069 generally [2].
> 
> *   **C0027** (Campaign) [1][4]
>     *   This campaign is associated with the use of T1069.003 [1].
> 
> *   **T1059.009: Command and Scripting Interpreter: Cloud API** [3]
>     *   While primarily an execution technique, it is related to cloud environments where permission groups are discovered. It mentions using SDKs (like Python) or CLIs to access tenant functionalities including Identity and Access Management (IAM), which overlaps with the scope of discovering permissions [3].
> 
> *   **T1098.005: Account Manipulation: Device Registration** [4][5]
>     *   While T1098.005 is a separate sub-technique, AADInternals performs this action (registering devices to Azure AD) and is the same tool used for T1069.003 [5].
> 
> *   **T1136.003: Create Account: Cloud Account** [4][5]
>     *   Similar to device registration, AADInternals can create new Azure AD users (T1136.003) and is the tool cited for T1069.003 [5].
> 
> *   **T1112: Modify Registry** [4][5]
>     *   AADInternals modifies registry keys to set pass-through authentication agents, a procedure associated with the same tool used in T1069.003 [5].

#### lmstudio:qwen3.5-4b — LLM-only (no passages)

> There is no specific software procedure that uses the attack technique **T1069.003 (Cloud Groups)** because it is not a software tool or executable; rather, it is an **attack method** defined in the MITRE ATT&CK framework.
> 
> Technique T1069.003 describes attackers using cloud-based group management tools (such as Microsoft Azure Active Directory groups) to establish persistence or access control mechanisms within a victim's environment. The "software procedures" involved are typically:
> *   **Exploitation of Cloud Identity Management APIs**: Attackers use legitimate administrative credentials or stolen tokens to query and modify group membership via cloud provider consoles or SDKs (e.g., Azure AD Graph API).
> *   **Group Policy Manipulation**: In Windows environments integrated with the cloud, attackers may modify Group Policy Objects (GPO) linked to specific groups to enforce unauthorized software installations or configuration changes.
> 
> In short, no single piece of software *is* T1069.003; instead, this technique is executed by leveraging **cloud identity management interfaces** and **group policy administration tools**.

#### gemini:gemini-3.5-flash-lite — RAG (with passages)

> The software procedures that use attack technique T1069.003 (Permission Groups Discovery: Cloud Groups) include:
> 
> * **AADInternals**: Can enumerate Azure AD groups [1][5].
> * **Pacu** [1].
> * **ROADTools** [1].

#### gemini:gemini-3.5-flash-lite — LLM-only (no passages)

> Software procedures that use MITRE ATT&CK technique **T1069.003 (Permission Groups Discovery: Cloud Groups)** include tools and commands utilized by threat actors to enumerate cloud-based identity and access management (IAM) groups, roles, and permissions. 
> 
> Examples include:
> *   **AWS CLI:** Commands such as `aws iam get-group`, `aws iam list-groups`, and `aws iam list-groups-for-user` used to discover AWS IAM groups.
> *   **Azure CLI / Azure PowerShell:** Commands like `az ad group list` or `Get-AzureADGroup` to query Azure Active Directory (Entra ID) groups.
> *   **Google Cloud SDK (`gcloud`):** Commands such as `gcloud projects get-iam-policy` or `gcloud iam service-accounts list` to discover GCP permissions and group structures.
> *   **ScoutSuite & Pacu:** Open-source cloud security auditing and exploitation frameworks that automatically query cloud environments for group memberships and permissions.
> *   **BloodHound (with Azure/Cloud collectors):** Tools used to map relationships between cloud users, groups, and roles to identify attack paths.

#### groq:openai/gpt-oss-20b — RAG (with passages)

> - **AADInternals** – a PowerShell‑based framework that can enumerate Azure AD groups (T1069.003)【1】【5】  
> - **Pacu** – a tool that includes functionality for discovering cloud groups (T1069.003)【1】  
> - **ROADTools** – a software suite that can enumerate cloud permission groups (T1069.003)【1】

#### groq:openai/gpt-oss-20b — LLM-only (no passages)

> **Software procedures that employ the ATT&CK technique T1069.003 – “Cloud Groups”**
> 
> | Cloud Platform | Typical Procedure | What it does |
> |----------------|-------------------|--------------|
> | **Microsoft Azure AD** | *Azure AD Group Membership Enumeration* (e.g., `Get-AzureADGroupMember`, `Get-MgGroupMember`) | Enumerates users in Azure AD groups to identify privileged accounts or lateral movement paths. |
> | **Amazon Web Services (AWS)** | *IAM Group Policy Review* (e.g., `aws iam list-groups`, `aws iam list-group-policies`) | Lists IAM groups and attached policies to discover privileged roles or mis‑configured permissions. |
> | **Google Cloud Platform (GCP)** | *Cloud Identity & Access Management (IAM) Group Listing* (e.g., `gcloud iam groups list`, `gcloud iam groups describe`) | Retrieves GCP groups and their members to map privileged access or potential attack vectors. |
> 
> These procedures are commonly used by threat actors to map privileged group memberships in cloud environments, facilitating lateral movement or privilege escalation.

---

## mitre-20 — MITRE

**Question:** What campaigns used attack technique 'T1136.002: Domain Account'?

**Gold answer:** The campaigns that used attack technique 'T1136.002: Domain Account' were: 'C0025: 2016 Ukraine Electric Power Attack', 'C0028: 2015 Ukraine Electric Power Attack'

### Retrieved passages (given to every RAG answer)

**[1] MITRE | Create Account: Domain Account | T1136.002**

> Create Account: Domain Account (T1136.002)
> Type: sub-technique | Domains: enterprise
> Tactics: Persistence
> Platforms: Linux, macOS, Windows
> 
> Description:
> Adversaries may create a domain account to maintain access to victim systems. Domain accounts are those managed by Active Directory Domain Services where access and permissions are configured across systems and services that are part of that domain. Domain accounts can cover user, administrator, and service accounts. With a sufficient level of access, the net user /add /domain command can be used to create a domain account.
> Such accounts may be used to establish secondary credentialed access that does not require persistent remote access tools to be deployed on the system.
> 
> Relationships:
> Sub-technique of (1): T1136 Create Account
> Used by groups (5): BlackByte, GALLIUM, HAFNIUM, Medusa Group, Wizard Spider
> Used by campaigns (2): 2015 Ukraine Electric Power Attack, 2016 Ukraine Electric Power Attack
> Used by software (4): Empire, Net, PsExec, Pupy
> Mitigated by (4): M1026 Privileged Account Management, M1028 Operating System Configuration, M1030 Network Segmentation, M1032 Multi-factor Authentication

**[2] MITRE | Valid Accounts: Domain Accounts | T1078.002**

> Valid Accounts: Domain Accounts (T1078.002)
> Type: sub-technique | Domains: enterprise
> Tactics: Initial Access, Persistence, Privilege Escalation, Stealth
> Platforms: ESXi, Linux, macOS, Windows
> 
> Description:
> Adversaries may obtain and abuse credentials of a domain account as a means of gaining Initial Access, Persistence, Privilege Escalation, or Defense Evasion. Domain accounts are those managed by Active Directory Domain Services where access and permissions are configured across systems and services that are part of that domain. Domain accounts can cover users, administrators, and services.
> Adversaries may compromise domain accounts, some with a high level of privileges, through various means such as OS Credential Dumping or password reuse, allowing access to privileged resources of the domain.
> 
> Relationships:
> Sub-technique of (1): T1078 Valid Accounts
> Used by groups (21): Agrius, APT3, APT5, Aquatic Panda, BlackByte, Chimera, Cinnamon Tempest, Indrik Spider, Magic Hound, Naikon, NIMBUS MANTICORE, OilRig, Play, Sandworm Team, ShinyHunters, TA505, Threat Group-1314, ToddyCat, VOID MANTICORE, Volt Typhoon, Wizard Spider
> Used by campaigns (10): 2025 Poland Wiper Attacks, Cutting Edge, Leviathan Australian Intrusions, Night Dragon, Operation CuckooBees, Operation Ghost, Operation MidnightEclipse, Operation Wocao, Salesforce Data Exfiltration, SolarWinds Compromise
> Used by software (5): Cobalt Strike, CreepySnail, Ryuk, Shamoon, Stuxnet
> Mitigated by (5): M1017 User Training, M1018 User Account Management, M1026 Privileged Account Management, M1027 Password Policies, M1032 Multi-factor Authentication

**[3] MITRE | Account Discovery: Domain Account | T1087.002**

> Account Discovery: Domain Account (T1087.002)
> Type: sub-technique | Domains: enterprise
> Tactics: Discovery
> Platforms: Linux, macOS, Windows
> 
> Description:
> Adversaries may attempt to get a listing of domain accounts. This information can help adversaries determine which domain accounts exist to aid in follow-on behavior such as targeting specific accounts which possess particular privileges.
> Commands such as net user /domain and net group /domain of the Net utility, dscacheutil -q group on macOS, and ldapsearch on Linux can list domain users and groups. PowerShell cmdlets including Get-ADUser and Get-ADGroupMember may enumerate members of Active Directory groups.
> 
> Relationships:
> Sub-technique of (1): T1087 Account Discovery
> Used by groups (30): APT41, BlackByte, BRONZE BUTLER, Chimera, Dragonfly, FIN13, FIN6, FIN7, Fox Kitten, INC Ransom, Ke3chang, LAPSUS$, Lotus Blossom, menuPass, MirrorFace, MuddyWater, Mustang Panda, NIMBUS MANTICORE, OilRig, Poseidon Group, RedCurl, Sandworm Team, Scattered Spider, Storm-0501, Storm-1811, ToddyCat, Turla, VOID MANTICORE, Volt Typhoon, Wizard Spider
> Used by campaigns (4): Operation CuckooBees, Operation Dream Job, Operation Wocao, SolarWinds Compromise
> Used by software (28): AdFind, Bankshot, Bazar, BlackCat, BloodHound, BoomBox, Brute Ratel C4, Cobalt Strike, CrackMapExec, dsquery, DUSTTRAP, Empire, IceApple, IcedID, LAMEHUG, Latrodectus, MgBot, Net, OSInfo, PoshC2, POWRUNER, Qilin, RustyWater, SILENTTRINITY, SoreFang, Stuxnet, Sykipot, Valak
> Mitigated by (1): M1028 Operating System Configuration

**[4] MITRE | Masquerading: Masquerade Account Name | T1036.010**

> Masquerading: Masquerade Account Name (T1036.010)
> Type: sub-technique | Domains: enterprise
> Tactics: Stealth
> Platforms: Containers, IaaS, Identity Provider, Linux, macOS, Office Suite, SaaS, Windows
> 
> Description:
> Adversaries may match or approximate the names of legitimate accounts to make newly created ones appear benign. This will typically occur during Create Account, although accounts may also be renamed at a later date. This may also coincide with Account Access Removal if the actor first deletes an account before re-creating one with the same name.
> Often, adversaries will attempt to masquerade as service accounts, such as those associated with legitimate software, data backups, or container cluster management. They may also give accounts generic, trustworthy names, such as “admin”, “help”, or “root.” Sometimes adversaries may model account names off of those already existing in the system, as a follow-on behavior to Account Discovery.
> Note that this is distinct from Impersonation, which describes impersonating specific trusted individuals or organizations, rather than user or service account names.
> 
> Relationships:
> Sub-technique of (1): T1036 Masquerading
> Used by groups (4): APT3, Dragonfly, Magic Hound, Storm-1811
> Used by campaigns (1): 2016 Ukraine Electric Power Attack
> Used by software (2): Flame, ServHelper
> Mitigated by (2): M1018 User Account Management, M1047 Audit

**[5] MITRE | 2016 Ukraine Electric Power Attack | C0025**

> 2016 Ukraine Electric Power Attack (C0025) — part 2/3
> Type: campaign | Domains: enterprise, ics
> 
> Procedure examples:
> T1036.008 Masquerading: Masquerade File Type: During the 2016 Ukraine Electric Power Attack, Sandworm Team masqueraded executables as `.txt` files.
> T1036.010 Masquerading: Masquerade Account Name: During the 2016 Ukraine Electric Power Attack, Sandworm Team created two new accounts, “admin” and “система” (System).
> T1047 Windows Management Instrumentation: During the 2016 Ukraine Electric Power Attack, WMI in scripts were used for remote execution and system surveys.
> T1059.001 Command and Scripting Interpreter: PowerShell: During the 2016 Ukraine Electric Power Attack, Sandworm Team used PowerShell scripts to run a credential harvesting tool in memory to evade defenses.
> T1059.003 Command and Scripting Interpreter: Windows Command Shell: During the 2016 Ukraine Electric Power Attack, Sandworm Team used the `xp_cmdshell` command in MS-SQL.
> T1059.005 Command and Scripting Interpreter: Visual Basic: During the 2016 Ukraine Electric Power Attack, Sandworm Team created VBScripts to run on an SSH server.
> T1098 Account Manipulation: During the 2016 Ukraine Electric Power Attack, Sandworm Team used the `sp_addlinkedsrvlogin` command in MS-SQL to create a link between a created account and other servers in the network.
> T1110 Brute Force: During the 2016 Ukraine Electric Power Attack, Sandworm Team used a script to attempt RPC authentication against a number of hosts.
> T1136 Create Account: During the 2016 Ukraine Electric Power Attack, Sandworm Team added a login to a SQL Server with `sp_addlinkedsrvlogin`.
> T1136.002 Create Account: Domain Account: During the 2016 Ukraine Electric Power Attack, Sandworm Team created two new accounts, “admin” and “система” (System). The accounts were then assigned to a domain matching local operation and were delegated new privileges.
> T1505.001 Server Software Component: SQL Stored Procedures: During the 2016 Ukraine Electric Power Attack, Sandworm Team used various MS-SQL stored procedures.
> T1543.003 Create or Modify System Process: Windows Service: During the 2016 Ukraine Electric Power Attack, Sandworm Team used an arbitrary system service to load at system boot for persistence for Industroyer. They also replaced the ImagePath registry value of a Windows service with a new backdoor binary.

### Answers

#### lmstudio:google/gemma-4-e4b — RAG (with passages)

> The following campaigns have been associated with the use of the attack technique T1136.002: Create Account: Domain Account [1]:
> *   2015 Ukraine Electric Power Attack [1]
> *   2016 Ukraine Electric Power Attack [1]
> 
> Additionally, the 2016 Ukraine Electric Power Attack campaign is also listed in relation to T1136.002: Create Account: Domain Account [5].

#### lmstudio:google/gemma-4-e4b — LLM-only (no passages)

> As a general rule, specific threat actor campaigns using a precise MITRE ATT&CK technique like **T1136.002: Domain Account** are often documented in private or paid threat intelligence feeds and change frequently.
> 
> However, based on publicly available knowledge up to my last update, this technique (which involves compromising or abusing domain accounts) has been associated with various sophisticated groups engaged in **lateral movement, privilege escalation, and persistence**.
> 
> To get a definitive list of campaigns, you would need to consult:
> 1. **Commercial Threat Intelligence Platforms:** (e.g., Mandiant, CrowdStrike reports).
> 2. **Recent Industry Reports:** From major cybersecurity firms detailing active threat actor TTPs.

#### lmstudio:qwen3.5-4b — RAG (with passages)

> Based on the provided context, the following campaign is explicitly linked to using the attack technique **T1136.002: Create Account: Domain Account**:
> 
> *   **2016 Ukraine Electric Power Attack** [5]
>     *   The Sandworm Team created two new accounts ("admin" and "система") during this campaign, assigned them to a domain matching local operations, and delegated new privileges [5].
>     *   This technique was also used in conjunction with T1036.010 (Masquerading: Masquerade Account Name) within the same campaign [5].
> 
> **Note on other campaigns:**
> While **T1136 Create Account** (the parent technique) is linked to the "2015 Ukraine Electric Power Attack" in the relationships section of passage [1], the specific sub-technique **T1136.002** is only explicitly detailed as being used by the 2016 campaign in the procedure examples provided in passage [5]. Passage [1] lists "2015 Ukraine Electric Power Attack" under the parent technique T1136, but does not explicitly list it for sub-technique T1136.002 in its relationships section (it only lists T1136).

#### lmstudio:qwen3.5-4b — LLM-only (no passages)

> The specific MITRE ATT&CK technique **T1136.002 (Domain Account)** refers to an attacker creating a new domain account with elevated privileges, typically by exploiting vulnerabilities in Active Directory or other directory services. This is often part of the broader **T1136: Create New Account** tactic.
> 
> There are no single, universally named "campaigns" that exclusively use this technique, as it is a fundamental method used across numerous threat groups and campaigns globally to establish persistence and lateral movement capabilities. However, this technique is frequently observed in campaigns associated with the following actors and groups:
> 
> *   **APT28 (Fancy Bear)**: Often uses T1136 variants to create accounts for long-term access within victim networks.
> *   **APT29 (Cozy Bear)**: Frequently employs account creation as a step in their "Spear of Destiny" or similar campaigns to maintain access after initial compromise.
> *   **Lazarus Group**: Has been observed using this technique during cyberespionage operations targeting governments and critical infrastructure.
> *   **BlackCat (ALPHV) & Conti Ransomware Groups**: While often associated with brute-forcing existing accounts, they also utilize T1136 to create new admin accounts for ransomware deployment and persistence when initial access fails or requires specific privilege escalation paths.
> 
> In summary, while no campaign is defined solely by "T1136.002," it is a common enabler within the operational procedures of major state-sponsored APTs (such as Fancy Bear and Cozy Bear) and advanced ransomware groups.

#### gemini:gemini-3.5-flash-lite — RAG (with passages)

> Based on the provided sources, the following campaigns used the technique "T1136.002: Create Account: Domain Account":
> 
> * 2015 Ukraine Electric Power Attack [1]
> * 2016 Ukraine Electric Power Attack [1]

#### gemini:gemini-3.5-flash-lite — LLM-only (no passages)

> Based on MITRE ATT&CK data, the technique **T1136.002 (Create Account: Domain Account)**—where adversaries create an account within a Windows Active Directory or domain environment to maintain access—has been attributed to numerous campaigns and threat groups. 
> 
> Notable campaigns and threat groups associated with this technique include:
> 
> *   **APT29** (Cozy Bear)
> *   **APT41**
> *   **FIN6**
> *   **Lazarus Group**
> *   **OilRig** (APT34)
> *   **SolarWinds Supply Chain Attack** (utilized by APT29 for persistence)
> 
> *(Note: Because MITRE ATT&CK tracks techniques primarily at the threat group/software level rather than listing every specific named campaign, these groups have used this technique across multiple unnamed and named operations.)*

#### groq:openai/gpt-oss-20b — RAG (with passages)

> - 2015 Ukraine Electric Power Attack  
> - 2016 Ukraine Electric Power Attack【1】【5】

#### groq:openai/gpt-oss-20b — LLM-only (no passages)

> **Campaigns that have been documented using the ATT&CK technique T1136.002 – “Domain Account” (Create or Modify Account in a domain):**
> 
> | Campaign | Attribution | Context of Use |
> |----------|-------------|----------------|
> | **APT29 (Cozy Bear)** | Russian state-sponsored | Created new domain accounts to expand lateral movement within corporate networks. |
> | **APT28 (Fancy Bear)** | Russian state-sponsored | Established domain accounts to maintain persistence and facilitate credential theft. |
> | **APT41 (Barium)** | Chinese state-sponsored | Created domain accounts to enable persistence and privilege escalation in targeted enterprises. |
> | **Turla (Snake)** | Russian state-sponsored | Added domain accounts to maintain long‑term access and facilitate lateral movement. |
> | **FIN6** | Criminal syndicate | Created domain accounts to move laterally and exfiltrate data from compromised networks. |
> | **DarkHotel** | Advanced threat group | Added domain accounts to maintain persistence in hotel network environments. |
> | **Lazarus Group** | North Korean state-sponsored | Created domain accounts to support credential dumping and lateral movement. |
> | **APT32 (OceanLotus)** | Vietnamese state-sponsored | Added domain accounts to expand foothold in targeted organizations. |
> | **APT33 (Elfin)** | Iranian state-sponsored | Created domain accounts to facilitate persistence and data exfiltration. |
> | **APT34 (OilRig)** | Iranian state-sponsored | Added domain accounts to maintain persistence and enable lateral movement. |
> 
> *These campaigns are identified in publicly available ATT&CK and threat‑intelligence reports that explicitly reference the use of T1136.002 for creating or modifying domain accounts.*

---

## owasp-02 — OWASP

**Question:** Why is escaping user input myself before putting it into a SQL string not considered a reliable defense against injection?

**Gold answer:** Manual escaping is error-prone and tries to do what the database driver normally does through parameter binding. It can fail because SQL escaping rules are not always straightforward, different SQL dialects have different rules, and some database configuration (such as MySQL NO_BACKSLASH_ESCAPES) can change escaping behavior. Use parameterized queries instead.

### Retrieved passages (given to every RAG answer)

**[1] OWASP | SQL Injection Prevention Cheat Sheet | Primary Defenses > Manually escaping (STRONGLY DISCOURAGED)**

> **Do not manually escape untrusted values to construct SQL queries. Use parameterized queries instead.**
> 
> Manually escaping the values into the SQL string is error-prone and attempts to do something which is normally handled by the database driver through parameter bindings. It can fail and can allow SQL injections for several reasons:
> 
> - SQL escaping rules are not always straightforward;
> - different SQL dialects have different rules;
> - some databases have configuration which might affect the escaping behavior (such as MySQL NO_BACKSLASH_ESCAPES).
> 
> Replace escaping-based query construction with parameter binding.

**[2] OWASP | Laravel Cheat Sheet | SQL Injection > Column Name SQL Injection**

> You must never allow user input data to dictate column names referenced by your queries.
> 
> The following queries may be vulnerable to SQL injection:
> 
> ```php
> use App\Models\User;
> 
> User::where($request->input('colname'), 'somedata')->get();
> User::query()->orderBy($request->input('sortBy'))->get();
> ```
> 
> It is important to note that even though Laravel has some in-built features such as wrapping column names to protect against the above SQL injection vulnerabilities, some database engines (depending on versions and configurations) may still be vulnerable because binding column names is not supported by databases.
> 
> At the very least, this may result in a mass assignment vulnerability instead of a SQL injection because you may have expected a certain set of column values, but since they are not validated here, the user is free to use other columns as well.
> 
> Always validate user input for such situations like so:
> 
> ```php
> use App\Models\User;
> 
> $request->validate(['sortBy' => 'in:price,updated_at']);
> User::query()->orderBy($request->validated()['sortBy'])->get();
> ```

**[3] OWASP | Laravel Cheat Sheet | SQL Injection**

> SQL Injection attacks are unfortunately quite common in modern web applications and entail attackers providing malicious request input data to interfere with SQL queries. This guide covers SQL injection and how it can be prevented specifically for Laravel applications. You may also refer the SQL Injection Prevention Cheatsheet for more information that is not specific to Laravel.
> 
> Eloquent ORM SQL Injection Protection
> By default, Laravel's Eloquent ORM protects against SQL injection by parameterizing queries and using SQL bindings. For instance, consider the following query:
> 
> ```php
> use App\Models\User;
> 
> User::where('email', $email)->get();
> ```
> 
> The code above fires the query below:
> 
> ```sql
> select * from `users` where `email` = ?
> ```
> 
> So, even if `$email` is untrusted user input data, you are protected from SQL injection attacks.

**[4] OWASP | LDAP Injection Prevention Cheat Sheet | Additional Defenses**

> Beyond adopting one of the two primary defenses, we also recommend adopting all of these additional defenses in order to provide defense in depth. These additional defenses are:
> 
> - **Least Privilege**
> - **Allow-List Input Validation**
> 
> Least Privilege
> To minimize the potential damage of a successful LDAP injection attack, you should minimize the privileges assigned to the LDAP binding account in your environment.
> 
> Enabling Bind Authentication
> Authenticated LDAP bind establishes an authenticated authorization state; it does not prevent user input from changing a search filter constructed by the application. Continue to apply the primary injection defenses, including search-filter escaping, even when the application binds with valid credentials.
> 
> When using name/password authentication, reject empty passwords before binding. A nonempty name with an empty password can perform an unauthenticated bind that establishes anonymous authorization; a successful result in that case does not prove the user's identity. Require authenticated access to protected directory data and use a least-privileged binding account.
> 
> Allow-List Input Validation
> Input validation can be used to detect unauthorized input before it is passed to the LDAP query. For more information please see the Input Validation Cheat Sheet.

**[5] NIST | Guidelines for API Protection for Cloud-Native Systems | 2. API Risks: Vulnerabilities and Exploits > 2.6. Insufficient Verification of Input Data > 2.6.2. Malicious Input Protection**

> While the input may satisfy “syntactic” validation, it also needs to be verified as non-malicious before it is used. Malicious input is any input that is syntactically valid but attempts to get the system to misbehave, potentially in a way that can be exploited to trigger an attack. Extending the “name” example above, a caller may send a request that contains a name field with a string less than 100 characters (i.e., valid), but that string may be a Structured Query Language (SQL) injection attack. Common risks include:
> 
> • Data leaks, which may lead to regulatory fines (General Data Protection Regulation (GDPR), California Consumer Privacy Act (CCPA)) or corruption (e.g., a SQL injection attack [7])
> 
> • Unanticipated or unrestricted resource utilization (e.g., an attacker automates account creation and uploads multi-gigabyte “profile pictures” to each account)
> 
> • Exposing a surface that attackers can use to pivot within the infrastructure or leverage to mount further attacks on others (e.g., by allowing servers to be used for server-side request forgery [SSRF])
> 
> • Cost amplification attacks, like the “billion laughs attack” (XML expansion) [10] or “zip bombs” (zip archive expansion) [11]
> 
> June 2025

### Answers

#### lmstudio:google/gemma-4-e4b — RAG (with passages)

> Manually escaping untrusted values to construct SQL queries is strongly discouraged because:
> 
> *   It is error-prone [1].
> *   The rules for SQL escaping are not always straightforward [1].
> *   Different SQL dialects have varying rules [1].
> *   Some databases may have configurations that affect the escaping behavior, such as MySQL's `NO_BACKSLASH_ESCAPES` [1].
> 
> Instead of using escaping-based query construction, one should use parameterized queries or parameter binding [1].

#### lmstudio:google/gemma-4-e4b — LLM-only (no passages)

> Escaping user input *manually* is unreliable because **it is extremely easy to miss edge cases, context-specific encoding requirements, or variations in the underlying database/language.**
> 
> This approach leads to security vulnerabilities due to:
> 
> 1.  **Incompleteness:** Developers often forget to escape every possible character or context (e.g., comments, different data types).
> 2.  **Complexity:** SQL syntax is complex; manual escaping requires perfect knowledge of all potential injection vectors for the specific database engine being used.
> 
> The reliable defense is **using parameterized queries (prepared statements)**, which separate the SQL command structure from the user-supplied data entirely, ensuring the input is always treated as literal data, never as executable code.

#### lmstudio:qwen3.5-4b — RAG (with passages)

> Manually escaping untrusted values to construct SQL queries is strongly discouraged because it is error-prone and does not reliably handle the complexities of different database environments [1]. The specific reasons include:
> 
> *   **Complexity of Rules:** SQL escaping rules are often not straightforward to implement correctly [1].
> *   **Dialect Variations:** Different SQL dialects have varying rules for escaping, which can lead to inconsistent behavior across systems [1].
> *   **Configuration Dependencies:** Some databases possess configurations that affect escaping behavior (e.g., MySQL's `NO_BACKSLASH_ESCAPES`), potentially causing the escape mechanism to fail and allowing SQL injection [1].
> 
> The recommended defense is to replace escaping-based query construction with parameter binding, which handles these complexities through the database driver [1]. Additionally, frameworks like Laravel protect against such issues by default via Eloquent ORM's use of SQL bindings, though this does not apply when user input dictates column names or other dynamic query elements where binding support may be absent in certain database engines [2][3].

#### lmstudio:qwen3.5-4b — LLM-only (no passages)

> Escaping user input manually is unreliable because **it requires perfect knowledge of every possible character, encoding method (e.g., Unicode, UTF-8), and database-specific syntax** that the attacker might use. If an attacker discovers a new escape sequence or exploits edge cases in your specific escaping logic, they can bypass it entirely.
> 
> The industry-standard defense is to use **parameterized queries (prepared statements)**. These separate SQL logic from data by treating all user input strictly as data values rather than executable code, rendering injection attempts impossible regardless of the characters used.

#### gemini:gemini-3.5-flash-lite — RAG (with passages)

> Based on the provided sources, manually escaping untrusted values to construct SQL queries is strongly discouraged and is not a reliable defense against injection for the following reasons:
> 
> * **Error-Prone:** Manually escaping values into an SQL string attempts to handle something that should normally be managed by database drivers through parameter bindings, and it can easily fail [1].
> * **Complex Rules:** SQL escaping rules are not always straightforward [1].
> * **Dialect Differences:** Different SQL dialects have varying escaping rules [1].
> * **Database Configuration Dependencies:** Certain database configurations can affect the escaping behavior, such as MySQL's `NO_BACKSLASH_ESCAPES` setting [1].

#### gemini:gemini-3.5-flash-lite — LLM-only (no passages)

> Escaping user input manually is unreliable because it is prone to human error and context failure. 
> 
> 1. **Incompleteness:** Developers often forget to escape input in every code path or miss obscure edge cases and character sets (e.g., multi-byte encodings).
> 2. **Context Blindness:** An escape function designed for one part of a SQL query (like string literals) may be insufficient or incorrect for another (like table names, column names, or `ORDER BY` clauses, which cannot be safely escaped). 
> 
> The industry-standard defense is using **Parameterized Queries (Prepared Statements)**, which structurally separates user data from the SQL command itself.

#### groq:openai/gpt-oss-20b — RAG (with passages)

> - **Escaping is error‑prone** – the rules for escaping differ between SQL dialects and can be affected by database configuration (e.g., MySQL’s `NO_BACKSLASH_ESCAPES`). A single mis‑applied rule can leave a vulnerability open. [1]  
> - **Not all characters are covered** – some inputs (e.g., multi‑byte or Unicode characters) may bypass simple escape logic, allowing an attacker to inject control characters that the escape routine does not handle. [1]  
> - **Database drivers already provide safe binding** – parameterized queries let the driver handle all necessary escaping and quoting, guaranteeing that user data is treated strictly as a value, not as part of the SQL syntax. Relying on manual escaping removes this built‑in safety net. [1]  
> - **Manual escaping can lead to accidental omission** – developers may forget to escape a particular variable or may apply escaping inconsistently across the codebase, creating blind spots. [1]  
> 
> Because of these shortcomings, OWASP strongly discourages manual escaping and recommends using parameterized queries instead. [1]

#### groq:openai/gpt-oss-20b — LLM-only (no passages)

> Because manual escaping is error‑prone and incomplete.  
> * **Incomplete coverage** – Different databases, character sets, and collations have different escape rules; a single routine can miss a case (e.g., multi‑byte characters, Unicode, binary data).  
> * **Context sensitivity** – The same input may appear in different SQL contexts (string literal, identifier, numeric, comment, etc.); a single escape function can’t handle all.  
> * **Maintenance risk** – As the application evolves, new query patterns or database features may be added, and the custom escaping logic may not be updated accordingly.  
> * **Human error** – Developers may forget to escape, apply it incorrectly, or combine it with other string concatenations, re‑introducing the vulnerability.  
> * **No protection against logic flaws** – Even if the string is escaped, the query logic itself can still be exploited (e.g., by manipulating the structure of the query).  
> 
> Prepared statements (parameterized queries) delegate all escaping and type handling to the database driver, ensuring consistent, complete, and context‑appropriate protection. Thus, relying on manual escaping is not a reliable defense against SQL injection.

---

## owasp-06 — OWASP

**Question:** My server uses the Sec-Fetch-Site header to block forged requests, but some older browsers don't send it. How should the server handle requests where that header is missing?

**Gold answer:** Pick a fallback based on risk and compatibility needs. Fail-safe, recommended for sensitive endpoints, treats the missing header as unknown and blocks the request. Fail-open, which puts compatibility first, falls back to standard origin verification, CSRF tokens and/or extra validation.

### Retrieved passages (given to every RAG answer)

**[1] OWASP | Cross-Site Request Forgery Prevention Cheat Sheet | Fetch Metadata headers**

> Fetch Metadata request headers provide extra information about the context from which an HTTP request was made. Servers can use these headers — most importantly `Sec-Fetch-Site` — as a lightweight and reliable method to block obvious cross-site requests. See the Fetch Metadata specification for details.
> 
> Because some legacy browsers do not send `Sec-Fetch-*` headers, a fallback to standard origin verification headers **is a mandatory requirement** for any Fetch Metadata implementation. `Sec-Fetch-*` is supported in all major browsers since March 2023.
> 
> The Fetch Metadata request headers are:
> 
> - Sec-Fetch-Site — the primary signal for CSRF protection. It indicates the relationship between the request initiator’s origin and its target's origin: `same-origin`, `same-site`, `cross-site`, or `none`.
> - Sec-Fetch-Mode, Sec-Fetch-Dest, Sec-Fetch-User — additional headers that provide context about the request (such as the request mode, destination type, or whether it was triggered by a user navigation). More details are available in the MDN documentation.
> 
> If any of the headers above contain values not listed in the specification, in order to support forward-compatibility, servers should ignore those headers.

**[2] OWASP | Cross-Site Request Forgery Prevention Cheat Sheet | Fetch Metadata headers > How to treat Fetch Metadata headers on the server-side**

> `Sec-Fetch-Site` is the most useful Fetch Metadata header for blocking CSRF-like cross-origin requests and should be the primary signal in a Fetch-Metadata-based policy. Use other Fetch Metadata headers (`Sec-Fetch-Mode`, `Sec-Fetch-Dest`, `Sec-Fetch-User`) to further refine or tailor policies to your application's needs (for example, allowing top-level navigation requests or permitting specific Dest values for resource endpoints).
> **Policy (high level)**
> 
> 1. If `Sec-Fetch-Site` is present
> 
>  1.1. Treat cross-site as untrusted for state-changing actions. By default, reject non-safe methods (POST / PUT / PATCH / DELETE) when `Sec-Fetch-Site: cross-site`.
> 
>    ```JavaScript
>    const SAFE_METHODS = new Set(['GET','HEAD','OPTIONS']);
>    const site = req.get('Sec-Fetch-Site'); // e.g. 'cross-site','same-site','same-origin','none'
> 
>    if (site === 'cross-site' && !SAFE_METHODS.has(req.method)) {
>      return false; // forbid this request
>    }
>    ```
> 
>  1.2 If your application relies on safe HTTP methods (GET, HEAD, or OPTIONS) for state‐changing actions, you should explicitly reflect that in your policy – e.g., by requiring a Fetch‐Metadata header review for requests to those endpoints. This can be enforced with a policy rule like:
> 
>    ```JavaScript
>    const SAFE_METHODS = new Set(['GET','HEAD','OPTIONS']);
>    const SENSITIVE_ENDPOINTS = new Set([
>      '/user/profile',
>      '/account/details',
>    ]);
> 
>    const site = req.get('Sec-Fetch-Site');
>    const path = req.path;
> 
>    // Block if cross-site + unsafe method OR cross-site + sensitive endpoint
>    if (site === 'cross-site' && (!SAFE_METHODS.has(req.method) || SENSITIVE_ENDPOINTS.has(path))) {
>      return false; // forbid this request
>    }
>    ```

**[3] OWASP | CORS Security Cheat Sheet | What CORS Does and Doesn't Protect**

> - **CORS is not access control.** The browser enforces it, and only for scripts running in the browser. Scripts can't change the `Origin` header (MDN: Forbidden request header), but any other client can send whatever `Origin` it likes. Authenticate and authorize every request on the server as if CORS didn't exist.
> - **CORS doesn't prevent CSRF.** Some cross-origin requests, such as a form `POST`, are sent without a preflight, so the server processes them even if the response can't be read (MDN: Simple requests, PortSwigger: CORS). Use the defenses in the Cross-Site Request Forgery Prevention Cheat Sheet.
> - **Not sending CORS headers is the safe default.** Only add them to endpoints that another origin actually needs to read.

**[4] OWASP | Cross-Site Request Forgery Prevention Cheat Sheet | Fetch Metadata headers > Concerns**

> - Prerender/prefetch and other speculative navigation may send `Sec-Fetch-*` values that don’t match the final navigation, and browser-initiated flows (e.g., PaymentRequest) could generate requests without predictable fetch-metadata headers. These behaviors are still being refined, so header propagation isn’t fully stable across all navigation types.
> - Intermediaries (proxies, gateways, load balancers) may remove or modify `Origin` and `Sec-*` headers — whether due to privacy filters, network optimizations, or simple misconfiguration — which can break fetch-metadata-based protections. This kind of header stripping is problematic, but common.

**[5] OWASP | Cross-site leaks Cheat Sheet | Attacks using the element ID attribute > Defense > Framing protection**

> If you don't need other origins to embed your application in a frame, you can consider using one of two mechanisms:
> 
> - **Content Security Policy `frame-ancestors`** directive. Read more about syntax.
> - **X-Frame-Options** - mainly if you want to support old browsers.
> 
> Setting up framing protection efficiently blocks the ability to embed your application in a frame on the attacker-controlled origin and protects from other attacks like Clickjacking.
> 
> Fetch metadata (Sec-Fetch-Dest)
> Sec-Fetch-Dest header provides us with a piece of information about what is the end goal of the request. This header is included automatically by the browser and is one of the headers within the Fetch Metadata standard.
> 
> With Sec-Fetch-Dest you can build effective own resource isolation policies, for example:
> 
> ```javascript
> app.get('/', (req, res) => {
>     if (req.get('Sec-Fetch-Dest') === 'iframe') {
>         return res.sendStatus(403);
>     }
>     res.send({
>         message: 'Hello!'
>     });
> });
> ```
> 
> 
> If you want to use headers from the Fetch Metadata standard, make sure that your users' browsers support this standard (you can check it here). Also, think about using the appropriate fallback in code if the Sec-Fetch-* header is not included in the request.

### Answers

#### lmstudio:google/gemma-4-e4b — RAG (with passages)

> For a Fetch Metadata implementation using `Sec-Fetch-Site` for CSRF protection, falling back to standard origin verification headers **is a mandatory requirement** because some legacy browsers do not send `Sec-Fetch-*` headers [1].
> 
> Additionally, when implementing policies based on these headers:
> *   If you use the `Sec-Fetch-*` headers, ensure that your users' browsers support this standard and consider using an appropriate fallback in code if the header is missing from the request [5].

#### lmstudio:google/gemma-4-e4b — LLM-only (no passages)

> The server **should not treat the absence of `Sec-Fetch-Site` as a security failure.**
> 
> Instead, implement a layered defense:
> 
> 1.  **Default to Trust (with caution):** If the header is missing, assume the request *might* be legitimate from an older browser and process it normally, but only after verifying other necessary authentication/authorization mechanisms (e.g., session cookies, API keys).
> 2.  **Implement Fallback Controls:** Rely on established security controls that are not dependent on this specific header, such as:
>     *   Strict CORS policies (`Access-Control-Allow-Origin`).
>     *   Strong CSRF tokens for state-changing requests (POST, PUT, DELETE).
>     *   Rate limiting and IP reputation checks.
> 
> **In summary:** Treat the missing header as a **compatibility issue**, not an **attack indicator**. Do not block access solely because the header is absent.

#### lmstudio:qwen3.5-4b — RAG (with passages)

> - If `Sec-Fetch-*` headers are missing due to legacy browser support, servers must implement a fallback mechanism using standard origin verification headers [1].
> - The OWASP Cheat Sheet explicitly states that relying solely on Fetch Metadata without this fallback is not compliant; the fallback is a **mandatory requirement** for any Fetch Metadata implementation [1].
> - While specific header names (like `Origin` or `Referer`) are not listed in the provided text, the instruction requires treating requests lacking these headers as untrusted and applying standard origin verification logic to block cross-site state-changing actions [2][4].

#### lmstudio:qwen3.5-4b — LLM-only (no passages)

> If the `Sec-Fetch-Site` header is missing (indicating an older browser or a non-standard client), your server must **not** rely on it for authentication decisions and should treat the request as if it were from a same-site origin.
> 
> To maintain security without breaking compatibility, implement the following logic:
> 
> 1.  **Default to Same-Site Behavior**: Assume the request is legitimate (same-origin) unless there is explicit evidence otherwise.
> 2.  **Validate via Other Means**: Since `Sec-Fetch-Site` cannot be used as a gatekeeper here, verify the request's authenticity using other established mechanisms:
>     *   **Referer Header**: Check if the `Referer` header matches the expected origin (though this is also vulnerable to spoofing).
>     *   **CSRF Tokens**: Require a valid CSRF token in the request body or headers for state-changing operations. This remains effective regardless of the `Sec-Fetch-Site` header.
>     *   **IP Whitelisting**: If applicable, restrict access based on known client IPs.
> 
> **Conclusion**: Treat missing `Sec-Fetch-Site` as a "same-site" signal and enforce security through robust CSRF protection rather than relying solely on this header.

#### gemini:gemini-3.5-flash-lite — RAG (with passages)

> To handle requests where `Sec-Fetch-*` headers are missing due to legacy browsers that do not send them, servers should implement the following techniques:
> 
> * Use a fallback to standard origin verification headers, which is a mandatory requirement for any Fetch Metadata implementation [1].
> * Consider using appropriate code fallbacks when `Sec-Fetch-*` headers are not included in the request [5].

#### gemini:gemini-3.5-flash-lite — LLM-only (no passages)

> To maintain security without breaking compatibility with older browsers, the server should **not** block requests solely because the `Sec-Fetch-Site` header is missing. 
> 
> Instead, use a **fallback validation strategy**:
> 1. **Allow** requests missing Fetch Metadata headers if they pass traditional CSRF defenses (e.g., robust anti-CSRF tokens, SameSite cookies, or Origin/Referer header checks).
> 2. **Enforce** strict `Sec-Fetch-Site` blocking *only* when the header is present (since modern browsers always send it for sensitive requests).

#### groq:openai/gpt-oss-20b — RAG (with passages)

> - **Use a fallback to standard origin‑verification headers**  
>   When `Sec‑Fetch‑Site` is absent, the server must rely on the legacy `Origin` (or `Referer`) header to determine the request’s origin. This fallback is a *mandatory requirement* for any Fetch‑Metadata implementation, ensuring that older browsers that do not send `Sec‑Fetch-*` headers are still protected against CSRF-like requests.  
>   *[1]*  
> 
> - **Ignore unknown or missing `Sec‑Fetch-*` values**  
>   If the request contains any `Sec‑Fetch-*` headers with values outside the specification, the server should ignore those headers and fall back to the standard origin check.  
>   *[1]*  
> 
> - **Be aware of header stripping by intermediaries**  
>   Intermediaries such as proxies or load balancers may remove or modify `Origin` and `Sec-*` headers, which can break the fallback mechanism. Implement logging or monitoring to detect such stripping and adjust the policy accordingly.  
>   *[4]*

#### groq:openai/gpt-oss-20b — LLM-only (no passages)

> **Recommendation**
> 
> 1. **Treat missing `Sec‑Fetch‑Site` as “unknown”** – do not automatically reject the request.  
> 2. **Apply the same policy you would for a legitimate same‑origin request** (e.g., allow the action).  
> 3. **Add a secondary check** (e.g., CSRF token, same‑origin cookie, or referer validation) to mitigate the risk that a forged request could bypass the header.  
> 4. **Log and monitor** requests lacking the header; if you see a spike, consider tightening the policy or blocking the IP range temporarily.
> 
> In short: accept the request but enforce an additional, header‑independent protection (CSRF token, referer, etc.) and monitor for abuse.

---

## owasp-07 — OWASP

**Question:** My backend only calls a few known partner hosts, and I check the hostname the user sends against my approved list. How should I do that string comparison so a lookalike attacker domain can't sneak through?

**Gold answer:** Convert both the incoming domain name and every approved entry to lowercase ASCII with a locale-independent operation, then require exact equality. Do not use substring or suffix matching, because that could let an attacker-controlled domain match an approved one.

### Retrieved passages (given to every RAG answer)

**[1] OWASP | Server-Side Request Forgery Prevention Cheat Sheet | Cases > Case 1: Application can send request only to identified and trusted applications > Available protections > Application layer > URL**

> Do not accept complete URLs from the user because URL are difficult to validate and the parser can be abused depending on the technology used as showcased by the following talk of Orange Tsai.
> 
> If network related information is really needed then only accept a valid IP address or domain name.
> 
> **Match the host against an allowlist, and build the request yourself.** The input here is an IP address or a domain name rather than a whole URL, so compare that value against an explicit allowlist of permitted destinations, then build the request from the entry that matched, together with a scheme, port and path the application fixes itself. Where that host was extracted from a URL the user supplied, do not copy the other components of that URL across either: carrying its path or query through, rather than rebuilding them, hands the next component something it has to parse again.
> 
> **Treat parser disagreement as a rejection.** Where a URL does cross a service boundary as a string and is parsed again at the other end, two implementations can read different hosts from the same bytes. `http://example.com\@evil.com` is such a string: a parser following the WHATWG URL Standard treats the backslash under a special scheme as a path separator and reads the host as `example.com`, while the `userinfo` grammar in RFC 3986 admits no backslash at all, so the string is not a URI that RFC defines. An implementation that does not enforce the grammar still returns a host, because it takes everything before the final `@` to be userinfo: CPython's `urllib.parse` derives the host with `netloc.rpartition('@')`, so `urlsplit("http://example.com\@evil.com").hostname` returns `evil.com`. Reject a URL whose host is not read identically by every parser in play, rather than reconciling the readings.

**[2] OWASP | Unvalidated Redirects and Forwards Cheat Sheet | Preventing Unvalidated Redirects and Forwards > Validating URLs**

> Use a maintained URL parser compatible with the redirect API and browser URL interpretation. Compare the parsed scheme, canonical host, and effective port against an explicit allowlist; constrain the path when only specific endpoints are permitted. Reject userinfo and ambiguous input, and redirect using the validated URL rather than transforming it afterward. Do not use raw prefix or suffix matching: GitLab demonstrates how userinfo and misleading hostnames bypass such checks. A server-side mapping from an approved destination ID remains preferable to accepting arbitrary URLs.

**[3] OWASP | XML Security Cheat Sheet | Dealing with invalid XML documents > Schema Poisoning > Remote Schema Poisoning > DNS-Cache Poisoning**

> Domain Name System (DNS) cache poisoning can change the IP address returned by a forward hostname lookup and redirect a schema connection. With HTTPS, the client must also verify the certificate against the requested hostname. DNS redirection alone does not let an attacker substitute schema content when that verification succeeds.
> 
> The previous example referenced the host `example.com` using an unencrypted protocol.
> 
> When switching to HTTPS, the location of the remote schema is `https://example.com/note.dtd`. Suppose a hostname lookup normally returns the following address:
> 
> ```bash
> $ host example.com
> example.com has address 1.1.1.1
> ```
> 
> If an attacker compromises the DNS being used, the previous hostname could now point to a new, different IP controlled by the attacker `2.2.2.2`:
> 
> ```bash
> $ host example.com
> example.com has address 2.2.2.2
> ```
> 
> The redirected HTTPS connection must fail if the attacker cannot present a certificate trusted for `example.com`. Content substitution requires an additional failure, such as disabled certificate verification or compromise of the certificate trust chain or legitimate server credentials. Keep certificate and hostname verification enabled and stop schema retrieval on verification failure. HTTPS authenticates the server; it does not make a schema safe if the legitimate host is compromised.

**[4] OWASP | Input Validation Cheat Sheet | Implementing Input Validation > Email Address Validation**

> Use a maintained email validation library compatible with the addresses your mail system supports. Format validation does not prove mailbox access. Follow Email Validation and Verification for comparison policies, ownership verification, and email change workflows.
> 
> Host and Forwarded Headers
> The `Host` header (`:authority` in HTTP/2 and HTTP/3) is chosen by the client, and so are `Forwarded` and `X-Forwarded-*` headers unless a proxy you control sets them (RFC 9110: Host and :authority, RFC 7239). An application that uses them to build links, pick a tenant or route a request can be made to put an attacker's domain in the password reset links it sends, poison a cache, or reach an internal virtual host (PortSwigger: HTTP Host header attacks, WSTG: Testing for Host Header Injection).
> 
> - Build absolute URLs, such as password reset and email links, from configuration instead of the request (Forgot Password Cheat Sheet).
> - Accept only the hostnames the application serves and reject other requests. Most frameworks have a setting for it, such as Django's `ALLOWED_HOSTS`, ASP.NET Core's `AllowedHosts` and Rails' `config.hosts`. Set it explicitly, because Rails does no `Host` checks outside development until `config.hosts` is set and ASP.NET Core's host filtering is disabled by default. Do not use the catch-all `*`, which allows any host.
> - Use `Forwarded` and `X-Forwarded-*` values only when they come from your own proxies, and have the proxy at the edge remove any that arrive from clients (Spring: Forwarded headers security considerations).
> - Give the reverse proxy or load balancer a default virtual host that does not serve the application. It only receives requests whose `Host` matches no site, so a request that names an internal site still reaches it (nginx: How nginx processes a request).
> 
> ```python
> # Django settings.py
> ALLOWED_HOSTS = ["www.example.com"]
> ```
> 
> For host handling in cache keys, see the Web Cache Security Cheat Sheet.

**[5] NIST | Trusted Geolocation in the Cloud: Proof of Concept Implementation | 5 Usage Scenario Instantiation Example: Stage 2 > 5.2 Solution Architecture > Appendix B— Platform Implementation: HyTrust > B.5 Trust Authority Installation and Configuration > B.5.1 TXT/TPM Pre-Flight Checklist**

> • Verify TXT/TPM are enabled properly in the BIOS of the hosts.
> 
> • Verify hypervisor has taken ownership of the TPM on all hosts from local host command line; enter this command for ESXi, esxcli hardware trustedboot get. (Note: If either the Dynamic Root of Trust Measurement (DRTM) or TPM shows as false, please verify that TXT and TPM are enabled properly.)
> 
> • Verify all hostnames are lower case.
> 
> • Verify hosts domain is lower case, and add if blank.
> 
> • Verify DNS entries Forward and Reverse lookup zones are correct and with lower case. (Note: If DNS A records were repopulating in Microsoft DNS with UPPERCASE, this has not caused any issues.)
> 
> • Verify time on vCenter, ESXi hosts, and HTCC are in sync and within five minutes of each other.
> 
> • Verify VMM and BIOS versions in vCenter and PCR values in the vCenter Managed Object Browser (MOB). To navigate to these values, a series of links must be clicked in the MOB:
> 
> 1. content – content 2. rootFolder – group-<ID> 3. childEntity – datacenter-<ID>
> 
> NISTIR 7904
> 
> 4. hostFolder – group-<ID> 5. childEntity – domain-<ID> 6. host – host-<ID>
> 
> • To view the PCR Values, you can click on "runtime" or the Method, "QueryTpmAttestationReport" and click Invoke Method.
> 
> • If the Host is setup correctly and supports TPM and the vCenter Server has the appropriate PCR values a long page with many details will be launched.
> 
> • If the Host does not support TPM or the vCenter Server has no PCR data, only a few return types will be returned but no corresponding values.

### Answers

#### lmstudio:google/gemma-4-e4b — RAG (with passages)

> When matching a host against an allowlist to prevent lookalike attacker domains from sneaking through, you should:
> 
> *   Match the host against an allowlist and build the request yourself [1].
> *   The input for this comparison should be an IP address or a domain name, not an entire URL [1].
> *   When building the request, use the entry that matched the allowed host, along with a scheme, port, and path that the application itself fixes [1].
> *   If you are accepting only hostnames, accept only the hostnames the application serves and reject other requests [4].
> 
> Additionally, when dealing with URLs generally:
> 
> *   Use a maintained URL parser compatible with the redirect API and browser URL interpretation [2].
> *   Compare the parsed scheme, canonical host, and effective port against an explicit allowlist; constrain the path if only specific endpoints are permitted [2].
> *   Reject userinfo and ambiguous input [2].

#### lmstudio:google/gemma-4-e4b — LLM-only (no passages)

> Use **DNS resolution validation** combined with **strict prefix/suffix matching** rather than simple string comparison.
> 
> 1.  **Canonicalization:** Always normalize the input hostname (e.g., lowercase, remove leading/trailing dots).
> 2.  **Whitelist Comparison:** Check if the *resolved IP address* of the submitted hostname matches an expected IP associated with your known partners.
> 3.  **DNS Verification (Crucial):** For each approved partner domain, perform a **DNS lookup** for that domain and compare the resulting A/AAAA records against what you expect. This mitigates lookalikes because an attacker controlling a similar-looking domain will likely resolve to a different IP address than the legitimate one.
> 
> **Avoid:** Simple string equality checks (`==`) as they are vulnerable to typosquatting (e.g., `google.com` vs `googlce.com`).

#### lmstudio:qwen3.5-4b — RAG (with passages)

> To prevent lookalike domains from bypassing your hostname allowlist, you must implement strict string validation rather than simple prefix or suffix matching, as attackers often use subtle character differences to evade checks.
> 
> *   **Reject ambiguous and malformed input:** Do not rely on standard URL parsing alone if it can be abused by different implementations. If a user-supplied string crosses service boundaries (e.g., `http://example.com\@evil.com`), parsers may read different hosts (`example.com` vs. `evil.com`). You must treat parser disagreement as a rejection and ensure every parser in play reads the host identically before accepting it [1].
> *   **Avoid raw prefix/suffix matching:** Do not use simple string operations like checking if the input starts with or ends with an allowed domain, as this allows bypasses via userinfo injection or misleading hostnames (e.g., GitLab demonstrations) [2][4].
> *   **Match against explicit allowlists using canonical forms:** Build requests by matching the host against an explicit allowlist of permitted destinations. The comparison should use a canonical form that normalizes the input to prevent lookalike attacks, ensuring only exact matches are accepted [1][2].
> *   **Enforce strict hostname rules:** Ensure all hostnames in your configuration and DNS entries are strictly lower case to avoid case-insensitive bypasses or confusion [5].
> *   **Validate against specific frameworks' requirements:** If using web frameworks like Django, ASP.NET Core, or Rails, configure their explicit allowlist settings (e.g., `ALLOWED_HOSTS`) rather than relying on default catch-all configurations (`*`), which can be exploited to reach internal virtual hosts [4].

#### lmstudio:qwen3.5-4b — LLM-only (no passages)

> To prevent lookalike domains (typosquatting) from bypassing your checks, you must perform **case-insensitive** and **whitespace-trimmed** comparisons against an exact match of the approved hostname.
> 
> Do not rely on simple string equality (`==`) alone if attackers can manipulate case or add invisible characters. Instead:
> 1.  **Normalize Input**: Strip leading/trailing whitespace and convert both the user input and your approved list to lowercase (or uppercase) before comparing.
> 2.  **Exact Match Only**: Ensure the normalized strings are identical byte-for-byte. Do not use substring matching unless you have a specific reason, as `example.com` should not match `my-example.com`.
> 
> **Example Logic:**
> ```python
> def is_safe_domain(user_input: str) -> bool:
>     # Normalize: remove whitespace and convert to lowercase
>     normalized = user_input.strip().lower()
>     
>     # Check against the approved list (also stored in lowercase for consistency)
>     return normalized in [host.lower() for host in APPROVED_HOSTS]
> ```
> 
> **Critical Warning**: This method protects against **typosquatting** (e.g., `examp1e.com` vs `example.com`) only if your approval process explicitly lists the exact intended domain. It does **not** protect against **DNS rebinding attacks**, where a user visits a legitimate site, then navigates to an attacker's IP that resolves to the same hostname but has different content. For full protection, you must also validate the **IP address** of the resolved hostname matches your backend's expected IP range.

#### gemini:gemini-3.5-flash-lite — RAG (with passages)

> To safely validate and compare hostnames against an approved list and prevent bypasses, follow these techniques:
> 
> * **Do not accept complete URLs:** Avoid accepting whole URLs from users because URL parsers can be abused and are difficult to validate [1]. Instead, only accept a valid IP address or domain name [1].
> * **Use a maintained URL parser:** Use a maintained URL parser that is compatible with redirect APIs and browser URL interpretation to extract the canonical host, scheme, and effective port [2].
> * **Match against an explicit allowlist:** Compare the parsed host against an explicit allowlist of permitted destinations [1, 2]. 
> * **Build the request yourself:** Build the outgoing request using the matched entry, appending a scheme, port, and path fixed by the application [1]. Do not copy other components (such as paths or query strings) supplied by the user [1].
> * **Reject ambiguous inputs and userinfo:** Reject userinfo and ambiguous input [2]. Do not use raw prefix or suffix matching, as userinfo and misleading hostnames can bypass these checks [2].
> * **Treat parser disagreement as a rejection:** Reject a URL or host if different parsers read different hosts from the same bytes (e.g., due to parser discrepancies between WHATWG and RFC standards) [1].

#### gemini:gemini-3.5-flash-lite — LLM-only (no passages)

> To prevent lookalike domains (e.g., `evil-partner.com` vs `partner.com`) from bypassing your check, **never use simple substring matching** (like `contains` or `endsWith`). 
> 
> Instead, use these two steps:
> 
> 1. **Parse into a URI/URL object:** Do not treat the input as a raw string. Parse it using your language's standard URL parser (e.g., `java.net.URI`, `node:url`, `urllib`).
> 2. **Exact match the Host component:** Compare the *parsed hostname* against an approved list of domain strings using an **exact equality check** (`==`), not regex or wildcards.
> 
> **Example (Node.js):**
> ```javascript
> const approvedHosts = new Set(['api.partnerA.com', 'partnerB.org']);
> 
> function isAllowed(userInput) {
>   try {
>     // Force absolute URL parsing to catch malformed inputs or relative paths
>     const parsed = new URL(userInput.startsWith('http') ? userInput : `https://${userInput}`);
>     
>     // Exact match against the allowlist
>     return approvedHosts.has(parsed.hostname);
>   } catch {
>     return false; // Invalid URL structure
>   }
> }
> ```
> 
> *Note: If you allow subdomains (e.g., `*.partner.com`), enforce a strict boundary check by verifying that the hostname **ends with `.<domain>` or equals `<domain>`**, rather than just `.partner.com` (which attacker `notpartner.com` would bypass).*

#### groq:openai/gpt-oss-20b — RAG (with passages)

> - **Accept only a hostname (not a full URL) from the user** – this removes the risk of path or query‑string tricks that can change the effective host after parsing.  
> - **Normalize the hostname** before comparison:  
>   - Convert to lower‑case (passages [5] note that hostnames and DNS entries should be lower‑case).  
>   - Strip any surrounding whitespace or control characters.  
> - **Use a strict, character‑by‑character comparison** against an explicit allowlist that contains only the exact hostnames you trust. Do **not** use prefix, suffix, or regex matching that could match a look‑alike domain (e.g., `example.com` vs. `example.com.evil.com`).  
> - **Reject any hostname that does not match exactly** in the allowlist. If the comparison fails, terminate the request or return an error.  
> - **Avoid trusting the `Host` header or any forwarded headers** unless they come from a trusted proxy; build absolute URLs for outbound links from configuration rather than from the request (passage [4]).  
> 
> By normalizing and performing a strict equality check against a curated list, you prevent attackers from using visually similar or syntactically ambiguous hostnames to bypass your filter.

#### groq:openai/gpt-oss-20b — LLM-only (no passages)

> **Key points**
> 
> | What to check | Why it matters | How to do it |
> |---------------|----------------|--------------|
> | **Canonical hostname** (punycode) | Prevents “look‑alike” Unicode or mixed‑case names. | Convert the user‑supplied hostname to ASCII using the IDNA‑2008 algorithm (`idna` library in most languages). |
> | **Public‑suffix validation** | Stops “example.com.evil.com” or “sub.example.com” from being treated as the same domain. | Use the Mozilla Public Suffix List (PSL) to ensure the hostname’s *effective top‑level domain* (eTLD+1) matches an approved domain. |
> | **DNS resolution** | An attacker could register a different sub‑domain that resolves to the same IP. | Resolve the hostname to IP(s) (e.g., `getaddrinfo` or `dig`) and compare the resulting IP(s) against a whitelist of approved IP ranges or a hash of the expected certificate. |
> | **Certificate pinning (optional)** | Adds a second layer of assurance that the server is the intended one. | Verify the server’s TLS certificate chain against a known good fingerprint or public key. |
> 
> ---
> 
> ### Practical steps
> 
> 1. **Normalize the hostname**  
>    ```python
>    import idna
>    ascii_host = idna.encode(user_host).decode('ascii')
>    ```
>    This turns “exämple.com” → “xn--exmple-cua.com”.
> 
> 2. **Check against the PSL**  
>    ```python
>    from publicsuffix2 import PublicSuffixList
>    psl = PublicSuffixList()
>    eTLD_plus_one = psl.get_public_suffix(ascii_host)
>    if eTLD_plus_one not in approved_domains:
>        reject()
>    ```
> 
> 3. **Resolve and compare IPs**  
>    ```python
>    import socket
>    ips = socket.getaddrinfo(ascii_host, None, proto=socket.IPPROTO_TCP)
>    resolved_ips = {addr[4][0] for addr in ips}
>    if not resolved_ips & approved_ip_set:
>        reject()
>    ```
> 
> 4. **(Optional) Pin the TLS cert**  
>    ```python
>    import ssl
>    context = ssl.create_default_context()
>    context.check_hostname = False
>    context.verify_mode = ssl.CERT_REQUIRED
>    with socket.create_connection((ascii_host, 443)) as sock:
>        with context.wrap_socket(sock, server_hostname=ascii_host) as ssock:
>            cert = ssock.getpeercert(binary_form=True)
>            if not cert_fingerprint(cert) in approved_fingerprints:
>                reject()
>    ```
> 
> ---
> 
> ### Why this works
> 
> * **IDNA normalization** removes Unicode homograph tricks.  
> * **PSL filtering** ensures you’re only talking to the intended domain, not a sub‑domain of a malicious domain.  
> * **IP comparison** guarantees the hostname actually points to your partner’s infrastructure.  
> * **Certificate pinning** protects against man‑in‑the‑middle or DNS spoofing that still resolves to the same IP.
> 
> Implementing all three layers (hostname → PSL → IP → cert) gives you a robust defense against look‑alike domain attacks.

---

## owasp-13 — OWASP

**Question:** After a user proves who they are with a password-reset link and picks a new password, should we sign them in straight away? What else should happen at that step?

**Gold answer:** No. After setting the new password the user should log in through the usual mechanism; automatic login adds complexity to the authentication and session code and makes vulnerabilities more likely. The step should also ask for the new password twice, enforce the password policy, store the password securely, email the user that the password was reset (without the password), and invalidate existing sessions or offer to.

### Retrieved passages (given to every RAG answer)

**[1] OWASP | Forgot Password Cheat Sheet | Forgot Password Service > User Resets Password**

> Once the user has proved their identity by providing the token (sent via an email) or code (sent via SMS or other mechanisms), they should reset their password to a new secure one. In order to secure this step, the measures that should be taken are:
> 
> - The user should confirm the password they set by writing it twice.
> - Ensure that a secure password policy is in place, and is consistent with the rest of the application.
> - Update and store the password following secure practices.
> - Send the user an email informing them that their password has been reset (do not send the password in the email!).
> - Once they have set their new password, the user should then login through the usual mechanism. Don't automatically log the user in, as this introduces additional complexity to the authentication and session handling code, and increases the likelihood of introducing vulnerabilities.
> - Ask the user if they want to invalidate all of their existing sessions, or invalidate the sessions automatically.

**[2] OWASP | Email Validation and Verification in Identity Systems Cheat Sheet | Prevent Account Pre-Hijacking**

> Proof of mailbox control does not establish who chose a password already stored for that address. An attacker can register someone else's address and leave an attacker-chosen password on the unverified account. If the owner later signs in through an email sign-in link or one-time code, setting the existing account's email as verified can make that password usable. Better Auth's advisory documents this failure even when password sign-in was blocked until verification.
> 
> - Distinguish confirmation of the original registration from an independent email sign-in that encounters an existing, never-verified registration. Do not treat the independent proof of mailbox control as approval of that registration's password.
> - After validating the independent proof of mailbox control and before completing sign-in, invalidate the password and existing sessions from that pending registration. Remove its previously linked sign-in identities and additional recovery identifiers, revoke any other authentication tokens it holds (such as API keys), and cancel pending account changes and their confirmation tokens. Only then activate the account and issue the owner's session. Let the owner establish a new password through the authenticated password-management flow if needed. See OWASP's pre-account hijacking remediation and the USENIX study on pre-hijacked accounts.
> - Apply the same cleanup when the owner claims a never-verified registration through password reset. A new password alone leaves earlier sessions, linked identities and pending changes in place.
> - Keep enough account lifecycle state to distinguish a never-verified registration from an established account with an unverified email address, including a pending replacement address. Do not use that email's verification status alone as a reason to remove legitimate credentials or bypass the established account's authentication requirements.
> 
> For federated sign-in, follow secure account linking. For an established account affected by compromise, follow account recovery after suspected compromise.
> 
> Verify that claiming a pending registration through independent email sign-in leaves its earlier password, sessions and linked sign-in methods unusable, and rejects previously issued account-change confirmation tokens. Also check that ordinary registration confirmation and sign-in to established accounts preserve their intended authentication behavior.

**[3] OWASP | Forgot Password Cheat Sheet | Methods**

> In order to allow a user to request a password reset, you will need to have some way to identify the user, or a means to reach out to them through a side-channel.
> 
> This can be done through any of the following methods:
> 
> - URL tokens.
> - PINs
> - Offline methods
> - Security questions.
> 
> These methods can be used together to provide a greater degree of assurance that the user is who they claim to be. No matter what, you must ensure that a user always has a way to recover their account, even if that involves contacting the support team and proving their identity to staff.

**[4] OWASP | Multifactor Authentication Cheat Sheet | Implementing MFA > Failed Login Attempts**

> When a user enters their password, but fails to authenticate using a second factor, this could mean one of two things:
> 
> - The user has lost their second factor, or doesn't have it available (for example, they don't have their mobile phone, or have no signal).
> - The user's password has been compromised.
> 
> There are a number of steps that should be taken when this occurs:
> 
> - Prompt the user to try another form of MFA.
> - Allow the user to attempt to reset their MFA.
> - Notify the user of the failed login attempt, and encourage them to change their password if they don't recognize it.
>  - The notification should include the time, browser and geographic location of the login attempt.
>  - This should be displayed next time they login, and optionally emailed to them as well.

**[5] NIST | Report: Authentication Diary Study | Appendix C: Catalog of Participant Quotes on Authentication-Related Friction Points, Coping Strategies, and Habits**

> 2. Managing authentication elements > Passwords > Resetting passwords a) Managing authentication elements > Passwords > Resetting passwords >
> 
> There is a confusing time lag between the creation of a new password and that new password becoming valid
> 
> • “First I tried to login three times. Got locked out of my account. But then an administrator had to do something on there to clear that so that I could then try again and then were quite serious about my password. And once I requested to reset my password, the e-mail didn't get sent immediately. There was like a 20 minute lag. And I expected it to be sent right away. So I was like trying to login and request the request to reset it. Then I got locked out again. So I had to start over with requesting to the Admin that they clear that so that I could start again.” (P10) b) Managing authentication elements > Passwords > Resetting passwords >
> 
> Getting a password reset is time-consuming and effortful
> 
> • “[L]ast time I needed to sign something, I don't remember if it was a travel voucher, it was something I needed to sign. So the secretary emails me, tells me it's ready for my signature and e-approval. I put it off because I know I don't have time to deal with the password reset, I don't have time to do that right now, I will do it at the end of the day and then it's too late because you can't call because they are not there to reset the password for you. And so this drags out over the course of maybe a week or longer and then she in the meantime has taken the time to send me another reminder e-mail, and then I feel bad because I am wasting her time. But I just couldn't get it done because I couldn't remember the thing and I didn't have the time allocated to do the whole reset thing. And I know that sounds silly, because you're like, "How long can a phone call be?" But it takes time and especially when you have to wait for them to do. [...] Especially when you have to wait for them to generate the thing, and then you have to go downstairs and pick it up. I mean that's just a whole category on its own. [...] Because it has rippling effects. You know, it wasn't just affecting me, it's affecting people that I am calling. [...] It's affecting her trying to send me these reminder e-mails and whoever else is doing budgeting, I haven't signed for the thing yet. I mean it really has this kind of ripple in the pond effect.” (P11)

### Answers

#### lmstudio:google/gemma-4-e4b — RAG (with passages)

> After a user proves their identity by providing a token or code, when resetting their password to a new secure one, the following steps should be taken:
> 
> *   The user must confirm the password they set by writing it twice [1].
> *   A secure password policy must be in place and consistent with the rest of the application [1].
> *   The password update and storage must follow secure practices [1].
> *   The user should receive an email notification that their password has been reset, but the actual password must not be included in the email [1].
> *   The user should log in through the usual mechanism after setting the new password; automatic login is discouraged because it increases complexity and the likelihood of introducing vulnerabilities related to authentication and session handling code [1].
> *   It should be asked if the user wants to invalidate all existing sessions or if the sessions should be invalidated automatically [1].
> 
> The retrieved sources do not contain enough information regarding whether a direct sign-in is appropriate *after* these steps, but they strongly advise against automatic login after setting a new password [1].

#### lmstudio:google/gemma-4-e4b — LLM-only (no passages)

> **No, do not sign them in immediately.**
> 
> After a successful password reset, the following steps **must** occur:
> 
> 1. **Force Logout/Invalidate Sessions:** Immediately invalidate *all* existing sessions and tokens associated with that account (including any active sessions on other devices). This prevents an attacker who might have captured old credentials or session cookies from using them.
> 2. **Require Re-authentication:** Force the user to log in again immediately after setting the new password. This ensures they are using the newly established credential pair and confirms their current access context.
> 3. **Notification:** Send a confirmation notification (via email, SMS, etc.) detailing that the password was successfully changed and when/where it occurred.
> 
> **In summary: Reset $\rightarrow$ Invalidate Sessions $\rightarrow$ Force Re-login $\rightarrow$ Notify.**

#### lmstudio:qwen3.5-4b — RAG (with passages)

> No, users should not be automatically logged in immediately after setting their new password. Doing so introduces additional complexity to authentication and session handling code and increases the likelihood of introducing vulnerabilities [1].
> 
> At this stage, the following actions should occur:
> *   **Password Confirmation:** The user must confirm the new password by writing it twice [1].
> *   **Secure Storage:** Update and store the password following secure practices [1].
> *   **Notification:** Send an email informing the user that their password has been reset (without including the password itself) [1].
> *   **Session Management:** Ask the user if they want to invalidate all existing sessions, or configure the system to invalidate them automatically [1].
> *   **Manual Login:** Require the user to log in through the usual mechanism rather than auto-logging them in [1].
> 
> Additionally, if the email verification process involves a "never-verified" registration (e.g., an attacker-chosen address), the system should invalidate the password and existing sessions from that pending registration before completing sign-in. It must also remove previously linked sign-in identities, revoke authentication tokens (such as API keys), and cancel pending account changes [2].

#### lmstudio:qwen3.5-4b — LLM-only (no passages)

> **No, you should not sign the user in immediately.**
> 
> Immediately authenticating after a password change creates a critical security window where an attacker who intercepted the reset token could potentially use the new credentials before the system verifies the session's integrity. Additionally, signing them in without further checks risks allowing access if the new password is weak or if the device itself is compromised.
> 
> **What else should happen at this step:**
> 
> 1.  **Session Termination & Cleanup**: The original active sessions (including any lingering ones from before the reset) must be forcibly terminated to ensure no one else can use the old credentials.
> 2.  **Device Verification**: If Multi-Factor Authentication (MFA) is enabled, the user must complete the second factor (e.g., TOTP code, push notification, or hardware token) on a trusted device before any session is established.
> 3.  **Password Strength Validation**: The system must verify that the new password meets complexity requirements and has not been recently used in the last $N$ attempts to prevent brute-force attacks.
> 4.  **Session Establishment**: Only after successful MFA completion and password validation should a fresh, secure session be created for the user.

#### gemini:gemini-3.5-flash-lite — RAG (with passages)

> Based on the provided sources, you should not automatically log the user in straight away, as doing so introduces additional complexity to the authentication and session handling code and increases vulnerability risks [1]. Instead, the user should log in through the usual mechanism once their new password is set [1]. 
> 
> Additionally, the following measures should be taken during this step:
> * Have the user confirm the new password by writing it twice [1].
> * Ensure a secure password policy is in place that is consistent with the rest of the application [1].
> * Update and store the password using secure practices [1].
> * Send an email notifying the user that their password has been reset (do not include the password in the email) [1].
> * Ask the user if they want to invalidate all existing sessions, or invalidate them automatically [1].

#### gemini:gemini-3.5-flash-lite — LLM-only (no passages)

> **Yes**, sign the user in straight away to minimize friction, provided the session is handled securely. 
> 
> **What else must happen at that step:**
> 1. **Invalidate the token:** Immediately expire the used password-reset link/token so it cannot be reused.
> 2. **Revoke existing sessions:** Invalidate all existing active sessions and refresh tokens across all devices to lock out any potential attackers who may have triggered the reset.
> 3. **Notify the user:** Send an out-of-band notification (e.g., via email or SMS) alerting the user that their password was successfully changed.
> 4. **Enforce security hygiene:** Require Multi-Factor Authentication (MFA) if it was previously enabled, and log the event in the security audit trail.

#### groq:openai/gpt-oss-20b — RAG (with passages)

> - **Do not automatically log the user in** after they set a new password.  
>   *The OWASP Forgot‑Password Cheat Sheet explicitly advises against automatic login because it adds complexity to authentication and session handling and increases the risk of vulnerabilities* [1].
> 
> - **Notify the user that the password has been reset**.  
>   *Send an email confirming the change, but do not include the new password in the message* [1].
> 
> - **Prompt the user to log in manually** through the normal authentication flow.  
>   *This ensures that the session is created under the standard, audited process* [1].
> 
> - **Offer session‑management options**.  
>   *Ask whether the user wants to invalidate all existing sessions (or do it automatically) to prevent any session hijacking that might have occurred before the reset* [1].
> 
> - **Consider additional security checks** (if applicable).  
>   *If the account was previously unverified or had pending changes, perform the cleanup steps described in the pre‑account‑hijacking remediation guidance: invalidate old passwords, sessions, linked identities, and pending tokens before activating the account* [2].
> 
> - **Optional: notify the user of the failed MFA or other suspicious activity** if the reset was triggered by a security event, and encourage a password change if the user does not recognize the activity* [4].
> 
> In summary, after a user proves their identity via a password‑reset link and chooses a new password, the system should **not** sign them in automatically; instead, it should send a confirmation email, prompt for a manual login, offer session invalidation, and perform any necessary cleanup of old credentials or pending changes.

#### groq:openai/gpt-oss-20b — LLM-only (no passages)

> **Short answer:**  
> Yes – after a user clicks the password‑reset link, verifies the link, and submits a new password, you should automatically sign them in.  
> 
> **What else should happen at that step?**
> 
> | Action | Why it matters |
> |--------|----------------|
> | **Invalidate all existing sessions** | Prevents any session that might have been hijacked from continuing. |
> | **Generate a new session token** | Ensures the user gets a fresh, secure token tied to the new password. |
> | **Log the event** (timestamp, IP, device) | Provides auditability and helps detect abuse. |
> | **Send a notification email** (or push) | Alerts the user that their password was changed; they can flag if it wasn’t them. |
> | **Require re‑authentication for sensitive actions** | Even after reset, force MFA or a second factor before accessing high‑risk areas. |
> | **Enforce password‑strength and rotation policies** | Ensure the new password meets security requirements. |
> | **Optionally prompt for MFA setup** | If the account hasn’t yet enabled MFA, encourage it immediately. |
> 
> By combining automatic sign‑in with these safeguards, you give the user a seamless experience while maintaining strong security.

---

## owasp-14 — OWASP

**Question:** Can I stop other sites from framing my pages by putting an X-Frame-Options meta tag in the HTML head, instead of changing the web server configuration?

**Gold answer:** No. Meta tags that try to apply X-Frame-Options do not work; it must be sent as an HTTP response header. The same holds for the CSP frame-ancestors directive, which must also be an HTTP response header, not a meta tag.

### Retrieved passages (given to every RAG answer)

**[1] OWASP | Clickjacking Defense Cheat Sheet | Best-for-now Legacy Browser Frame Breaking Script**

> One way to defend against clickjacking is to include a "frame-breaker" script in each page that should not be framed. The following methodology will prevent a webpage from being framed even in legacy browsers, that do not support the X-Frame-Options-Header.
> 
> In the document HEAD element, add the following:
> 
> First apply an ID to the style element itself:
> 
> ```html
> <style id="antiClickjack">
>     body{display:none !important;}
> </style>
> ```
> 
> Then, delete that style by its ID immediately after in the script:
> 
> ```html
> <script type="text/javascript">
>     if (self === top) {
>         var antiClickjack = document.getElementById("antiClickjack");
>         antiClickjack.parentNode.removeChild(antiClickjack);
>     } else {
>         top.location = self.location;
>     }
> </script>
> ```
> 
> This way, everything can be in the document HEAD and you only need one method/taglib in your API.

**[2] OWASP | Clickjacking Defense Cheat Sheet | Defending with X-Frame-Options Response Headers > X-Frame-Options Header Types**

> There are three possible values for the X-Frame-Options header:
> 
> - **DENY**, which prevents any domain from framing the content. The "DENY" setting is recommended unless a specific need has been identified for framing.
> - **SAMEORIGIN**, which only allows the current site to frame the content.
> - **ALLOW-FROM uri**, which permits the specified 'uri' to frame this page. (e.g., `ALLOW-FROM http://www.example.com`).
>  - This is an obsolete directive that no longer works in modern browsers.
>  - Check limitations below because this will fail open if the browser does not support it.
>  - Other browsers support the new CSP frame-ancestors directive instead. A few support both.

**[3] OWASP | Clickjacking Defense Cheat Sheet | Defending with X-Frame-Options Response Headers**

> The `X-Frame-Options` HTTP response header can be used to indicate whether or not a browser should be allowed to render a page in a `<frame>` or `<iframe>`. Sites can use this to avoid Clickjacking attacks, by ensuring that their content is not embedded into other sites. Set the X-Frame-Options header for all responses containing HTML content. The possible values are "DENY", "SAMEORIGIN", or "ALLOW-FROM uri"

**[4] OWASP | HTTP Security Response Headers Cheat Sheet | Security Headers > X-Frame-Options**

> The `X-Frame-Options` HTTP response header can be used to indicate whether or not a browser should be allowed to render a page in a `<frame>`, `<iframe>`, `<embed>` or `<object>`. Sites can use this to avoid clickjacking attacks, by ensuring that their content is not embedded into other sites.
> 
> Content Security Policy (CSP) frame-ancestors directive obsoletes X-Frame-Options for supporting browsers (source).
> 
> X-Frame-Options header is only useful when the HTTP response where it is included has something to interact with (e.g. links, buttons). If the HTTP response is a redirect or an API returning JSON data, X-Frame-Options does not provide any security.

**[5] OWASP | Content Security Policy Cheat Sheet | Context > Defense against XSS > 5. Restricting Objects**

> And by restricting the HTML object tag, it also won't be possible for an attacker to inject malicious flash/Java/other legacy executables on the page.
> 
> Defense against framing attacks
> Attacks like clickjacking and some variants of browser side-channel attacks (xs-leaks) require a malicious website to load the target website in a frame.
> 
> Historically the `X-Frame-Options` header has been used for this, but it has been obsoleted by the `frame-ancestors` CSP directive.

### Answers

#### lmstudio:google/gemma-4-e4b — RAG (with passages)

> The retrieved sources do not contain enough information to answer this question. The passages discuss using the `X-Frame-Options` HTTP response header [3] or setting a "frame-breaker" script in the document HEAD for defense against clickjacking [1]. They also mention that Content Security Policy (CSP) with the `frame-ancestors` directive obsoletes `X-Frame-Options` for supporting browsers [2][5]. However, none of the passages specifically address using an `X-Frame-Options` *meta tag* within the HTML head as a replacement for changing web server configuration.

#### lmstudio:google/gemma-4-e4b — LLM-only (no passages)

> **No, it is not reliable.**
> 
> While adding `<meta http-equiv="X-Frame-Options" content="DENY">` to your HTML `<head>` is a client-side attempt, modern browsers and security best practices recommend using **HTTP response headers** (specifically `Content-Security-Policy: frame-ancestors 'none';`) set on the web server or via your application framework.
> 
> The meta tag can be easily bypassed or ignored by sophisticated attackers or certain browser implementations compared to a properly configured HTTP header.

#### lmstudio:qwen3.5-4b — RAG (with passages)

> No, you cannot effectively stop other sites from framing your pages using only an `X-Frame-Options` **meta tag** placed in the HTML head. The `X-Frame-Options` header must be set as an HTTP response header by the web server to function correctly [3][4].
> 
> Key distinctions regarding implementation and alternatives:
> *   **Header vs. Meta Tag:** The `X-Frame-Options` directive is an HTTP response header, not a meta tag. It requires configuration on the web server (e.g., Apache, Nginx) or application framework to be included in every response containing HTML content [3][4]. A meta tag alone will not prevent framing attacks because browsers do not treat it as an HTTP response header for this purpose [1].
> *   **Legacy Browser Fallback:** While the `X-Frame-Options` header is effective, it has been obsoleted by the Content Security Policy (CSP) `frame-ancestors` directive. However, legacy browsers that do not support CSP may still rely on `X-Frame-Options`. To defend against these legacy browsers without modifying server headers, a "frame-breaker" script can be included in the document HEAD [1].
> *   **Scope of Protection:** The header applies to all responses with HTML content; it provides no security for redirects or API responses returning JSON data [4].
> 
> **Recommended Controls:**
> *   Set `X-Frame-Options` as an HTTP response header (values: `DENY`, `SAMEORIGIN`, or `ALLOW-FROM uri`) via web server configuration [2][3].
> *   Implement the CSP `frame-ancestors` directive, which is the modern standard and obsoletes `X-Frame-Options` for supporting browsers [2][4].
> *   If legacy browser support is required alongside CSP, include a "frame-breaker" script in the HEAD element to dynamically remove the page content if it is being framed [1].

#### lmstudio:qwen3.5-4b — LLM-only (no passages)

> No, you cannot effectively prevent cross-site framing (XSS clickjacking) using only an `<meta>` tag. While the `X-Frame-Options` header is supported by browsers for this purpose, it **must** be sent via the HTTP response headers generated by your web server or application framework. A meta tag in the HTML head does not trigger the browser to send these security headers when rendering other sites' pages; therefore, it provides no protection against framing attacks.
> 
> To stop other sites from framing your content, you must configure your web server (e.g., Apache `mod_headers`, Nginx, IIS) or application framework to explicitly set the `X-Frame-Options` header (or its modern equivalents like `Content-Security-Policy`) for all responses.

#### gemini:gemini-3.5-flash-lite — RAG (with passages)

> The retrieved sources do not contain enough information to answer this question. 
> 
> Related information provided in the sources includes:
> - Using the `X-Frame-Options` HTTP response header to indicate whether a browser should render a page in a frame or iframe to avoid clickjacking [3].
> - The three possible values for the `X-Frame-Options` header: `DENY`, `SAMEORIGIN`, and `ALLOW-FROM uri` [2][3].
> - Using a legacy browser frame-breaking script placed within the document `HEAD` element to prevent a webpage from being framed [1].

#### gemini:gemini-3.5-flash-lite — LLM-only (no passages)

> **No.** 
> 
> The `X-Frame-Options` header **must** be sent as an HTTP response header by the web server. Putting it in an HTML `<meta>` tag (e.g., `<meta http-equiv="X-Frame-Options" ...>`) is **ignored** by modern web browsers and will not protect your site against clickjacking.

#### groq:openai/gpt-oss-20b — RAG (with passages)

> No.  
> The `X‑Frame‑Options` directive is an **HTTP response header**; it is not a meta element that can be placed in the HTML `<head>` [3][4]. Browsers only honor the header when it is sent by the server, so adding a meta tag will not prevent framing. To block framing you must configure the web server (or use a CSP `frame‑ancestors` directive) to send the header.

#### groq:openai/gpt-oss-20b — LLM-only (no passages)

> No.  
> `X‑Frame‑Options` is an **HTTP response header**, not an HTML meta tag. Browsers only honor it when it is sent by the server. A `<meta http-equiv="X-Frame-Options" …>` tag is ignored by all major browsers, so it will not prevent framing.  
> 
> To block framing you must set the header in the server configuration (or use the newer `Content‑Security‑Policy: frame‑ancestors …` directive).

---

## owasp-16 — OWASP

**Question:** Our reporting page lets users choose the sort column and ASC/DESC, which we stick into the SQL string. How do we make that safe, and how should the database account be set up in case an injection still gets through?

**Gold answer:** Bind parameters can't stand in for column names or keywords like ASC/DESC, so don't append the text the user sent. Map the user's choice to a small, fixed set of values your application owns, such as the literal ASC or DESC, and reject anything else. As defense in depth, give every application database account only the rights it needs: read-only access to the specific tables it reads, and never DBA or admin rights. That limits the damage if an injection does succeed.

### Retrieved passages (given to every RAG answer)

**[1] OWASP | SQL Injection Prevention Cheat Sheet | Primary Defenses > Allow-List Input Validation**

> Parameter markers represent data values, not table names, column names, or SQL keywords such as `ASC` and `DESC`; see the PDO parameter-marker limitations. Keep these structural choices fixed in code where possible. When users need to select among them, map their selection to a small set of application-owned values allowed for that query and reject anything else. In this example, `tableName` can only hold one of two fixed values, so it can be appended to the query:
> 
> ```java
> String tableName;
> switch(PARAM) {
>   case "room":
>     tableName = "roomTable";
>     break;
>   case "floor":
>     tableName = "floorTable";
>     break;
>   default:
>     throw new InputValidationException("unexpected table name");
> }
> ```
> 
> Map a requested sort direction the same way, to the literal `ASC` or `DESC`, rather than appending the supplied text.

**[2] OWASP | Laravel Cheat Sheet | SQL Injection > Column Name SQL Injection**

> You must never allow user input data to dictate column names referenced by your queries.
> 
> The following queries may be vulnerable to SQL injection:
> 
> ```php
> use App\Models\User;
> 
> User::where($request->input('colname'), 'somedata')->get();
> User::query()->orderBy($request->input('sortBy'))->get();
> ```
> 
> It is important to note that even though Laravel has some in-built features such as wrapping column names to protect against the above SQL injection vulnerabilities, some database engines (depending on versions and configurations) may still be vulnerable because binding column names is not supported by databases.
> 
> At the very least, this may result in a mass assignment vulnerability instead of a SQL injection because you may have expected a certain set of column values, but since they are not validated here, the user is free to use other columns as well.
> 
> Always validate user input for such situations like so:
> 
> ```php
> use App\Models\User;
> 
> $request->validate(['sortBy' => 'in:price,updated_at']);
> User::query()->orderBy($request->validated()['sortBy'])->get();
> ```

**[3] OWASP | SQL Injection Prevention Cheat Sheet | Introduction**

> A SQL injection attack occurs when untrusted data (usually strings) becomes part of a query's SQL syntax, modifying the logic of the SQL request.
> 
> The malicious data can come from various sources such as:
> 
> - an HTTP request (for example, from a malicious user);
> - an LDAP directory;
> - an incoming email;
> - a third party REST API service;
> - the database itself.
> 
> **Impact:** A successful SQL injection attack can, depending on database features and privileges, read data from the database, modify database data (insert/update/delete), execute administration operations on the database (such as shutdown the DBMS), recover the content of a given file existing on the DBMS file system or write files into the file system, and, in some cases, execute operating system commands.
> 
> **Resolution:** define the SQL structure separately from its data values, then bind those values through the database API:
> 
> - use parameterized queries for dynamic data values;
> - use fixed application-owned choices for dynamic table names, column names, sort order (`ASC`, `DESC`), etc.
> 
> These controls apply regardless of whether data comes from an HTTP request, another service, or previously stored data.
> 
> A related class of vulnerability affects object-relational mapping (ORM) frameworks, such as JPA/Hibernate, which have their own query language (JPQL/HQL). Applications using these frameworks might be vulnerable to injections of these query languages:
> 
> - JPQL injections (JPA);
> - HQL injections (Hibernate).
> 
> For other injection types, see the Injection Prevention Cheat Sheet.

**[4] OWASP | SQL Injection Prevention Cheat Sheet | Primary Defenses**

> The preferred patterns are:
> 
> - **parameterized queries** when including dynamic data in SQL requests;
> - for structural parts that cannot be parameterized (table names, column names, sort direction), map user choices to a **strict allow-list** of fixed, application-owned values.
> 
> Relying on manually escaping dynamic inputs is error-prone and is strongly discouraged.
> 
> Parameterized Queries
> Define the SQL structure separately from its data values and bind those values through the database API, as shown in the Basic SQL injection example. Concatenating untrusted values into the query before preparing it defeats this protection.
> 
> See the Query Parameterization Cheat Sheet for additional examples of parameterized queries in several languages, including Java, .NET, Ruby, PHP, Cold Fusion, Perl, and Rust. Other examples can be found at Bobby Tables.

**[5] OWASP | gRPC Security Cheat Sheet | Input Validation and Data Security > Prevent Injection Attacks**

> Validate user input carefully when used in database queries or system operations.
> 
> ```go
> // Go - Safe database query with parameterization
> func getUserByEmail(email string) (*User, error) {
>     if !isValidEmail(email) {
>         return nil, errors.New("invalid email format")
>     }
>     
>     query := "SELECT id, name, email FROM users WHERE email = ?"
>     row := db.QueryRow(query, email)
>     
>     var user User
>     err := row.Scan(&user.ID, &user.Name, &user.Email)
>     return &user, err
> }
> ```
> 
> Always use prepared statements for database operations to prevent SQL injection.

### Answers

#### lmstudio:google/gemma-4-e4b — RAG (with passages)

> To safely handle user-selected sort columns and directions when constructing an SQL query, you must use a strict allow-list approach for structural parts of the query [3][4].
> 
> *   **For dynamic column names:** You must never allow user input data to dictate column names referenced by your queries [2]. Instead, map the user's selection to a small set of application-owned values allowed for that query and reject anything else [1].
> *   **For sort direction (`ASC`/`DESC`):** Map the requested sort direction in the same manner, using only the literal `ASC` or `DESC`, rather than appending the supplied text [1].
> 
> General best practices for preventing SQL injection include:
> 
> *   Defining the SQL structure separately from its data values and binding those values through the database API [3][4].
> *   Using parameterized queries for dynamic data values, as this is the preferred pattern when including dynamic data in SQL requests [3][4].
> *   For structural parts that cannot be parameterized (like table names or column names), map user choices to a strict allow-list of fixed, application-owned values [1][4].
> 
> The retrieved sources do not contain specific information on how the database account should be set up in case an injection gets through. However, they note that the impact of a successful SQL injection attack can include reading or modifying data, executing administration operations, recovering file content, writing files, and potentially executing operating system commands [3].

#### lmstudio:google/gemma-4-e4b — LLM-only (no passages)

> This scenario describes a classic **SQL Injection (SQLi)** vulnerability.
> 
> Here is a concise and accurate remediation plan:
> 
> ### 1. Preventing Injection (The Primary Fix)
> 
> **Do not concatenate user input directly into your SQL string.** You must use **Parameterized Queries** (also known as Prepared Statements).
> 
> *   **How it works:** Instead of building the query with variables, you use placeholders (`?` or named parameters like `:column_name`). The database driver then sends the SQL structure and the user data *separately*. The database engine treats all provided data strictly as literal values, never as executable code.
> *   **Implementation Example (Conceptual):**
>     *   **Vulnerable:** `SELECT * FROM reports ORDER BY ${sortColumn} ${direction}`
>     *   **Secure:** Use parameters for the *values*, but **you must validate the column/direction names separately.**
> 
> #### Handling Dynamic Column Names and Directions (The Edge Case)
> 
> Parameterized queries only work for *data values*, not for structural elements like `ORDER BY` columns or keywords. For these, you must implement a strict allow-list validation:
> 
> 1.  **Column Name Validation:** Check the user-provided sort column against a predefined, hardcoded list of allowed columns (e.g., `allowed_columns = ['date', 'user_id', 'amount']`). If the input is not in this list, default to a safe column or throw an error.
> 2.  **Direction Validation:** Check the user-provided direction against a predefined set (`allowed_directions = ['ASC', 'DESC']`).
> 
> **Secure Structure Example (Conceptual):**
> 
> ```sql
> SELECT * FROM reports ORDER BY :validated_column_name :validated_direction
> -- The parameters are bound for values, but column/direction names are validated against allow-lists.
> ```
> 
> ### 2. Database Account Setup (Defense in Depth)
> 
> Even with perfect coding practices, defense-in-depth requires limiting the blast radius if an injection *does* occur or if a developer makes a mistake.
> 
> **Principle of Least Privilege (PoLP):** The database account used by your reporting application should only have the absolute minimum permissions required to perform its function.
> 
> 1.  **Read-Only Access:** The account **must not** have `DROP`, `ALTER`, `CREATE`, or `UPDATE` privileges on any table, especially system tables. It should only have `SELECT` permission on the necessary reporting tables.
> 2.  **Schema Restriction:** If possible, create a dedicated schema for reporting data and grant permissions only within that schema.
> 3.  **No Superuser Rights:** Never use an administrative or superuser account (like `root` or `sa`) for application connections.
> 
> By combining **Parameterized Queries with Allow-Listing** (preventing the injection) and **Least Privilege Database Accounts** (limiting the damage), you create a robust defense against SQL Injection.

#### lmstudio:qwen3.5-4b — RAG (with passages)

> To secure a reporting page where users select sort columns and direction (`ASC`/`DESC`) for use in SQL queries, you must avoid concatenating user input directly into the query string. Instead, follow these steps:
> 
> *   **Use Parameterized Queries**: Define the SQL structure separately from dynamic data values and bind those values through the database API using parameterized queries [3][4].
> *   **Implement Strict Allow-Lists for Structural Elements**: For parts of the query that cannot be fully parameterized (such as table names, column names, and sort direction), map user choices to a small set of fixed, application-owned values allowed for that specific query [1][4].
>     *   Do not allow users to dictate column names referenced by queries; always validate input against an allow-list (e.g., `in:price,updated_at`) before using it in the query structure [2].
>     *   Map requested sort directions explicitly to the literals `ASC` or `DESC`, rather than appending supplied text [1].
> *   **Validate Input**: Use application-level validation (such as a switch statement for table names or an allow-list validator for columns) to reject any input that does not match the expected fixed values, throwing an exception if invalid data is detected [1][2].
> 
> **Database Account Hardening:**
> The provided context states that even with these controls, relying on manually escaping dynamic inputs is error-prone and strongly discouraged. However, it **does not contain specific instructions or configurations** for how to set up the database account (e.g., least privilege principles, specific permissions) in case an injection still gets through.
> 
> *   The context notes that a successful SQL injection attack can execute administration operations on the database, such as shutting down the DBMS [3].
> *   It recommends defining the SQL structure separately from data values and binding them via the API regardless of the source of the data [3].

#### lmstudio:qwen3.5-4b — LLM-only (no passages)

> To secure your application against SQL injection immediately, **stop concatenating user input directly into SQL strings**. Instead, use parameterized queries (prepared statements) or an ORM. This ensures that user inputs are treated strictly as data values, never as executable code, regardless of the sort column chosen or direction selected.
> 
> If a vulnerability persists due to legacy constraints:
> 1.  **Preventive Controls**: Implement strict input validation (whitelist allowed columns and directions like `ASC`/`DESC`) before reaching the database layer.
> 2.  **Database Account Hardening**: Create a dedicated, low-privilege database user for reporting pages. Grant this account only the specific permissions required for that table (e.g., `SELECT` on the target table) and deny all administrative privileges (`DROP`, `ALTER`, `TRUNCATE`). This ensures that even if an injection succeeds, it is limited to reading data rather than destroying or modifying the database structure.

#### gemini:gemini-3.5-flash-lite — RAG (with passages)

> To make the reporting page safe when handling dynamic structural elements like sort columns and sort directions (`ASC`/`DESC`) that cannot be parameterized:
> 
> * **Use a Strict Allow-List:** Map user choices to a small set of fixed, application-owned values rather than directly appending the supplied text to the query [1][3][4]. Reject any unexpected input [1]. For example, in PHP/Laravel, validate that the sort input matches allowed columns (e.g., using `in:price,updated_at`) [2]. 
> * **Map Sort Directions:** Map requested sort directions to the literal `ASC` or `DESC` using an application-owned mapping or control structure rather than using user-supplied text directly [1][3].
> 
> Regarding the database account setup, the provided sources do not contain information on how the database account should be set up to mitigate an injection that gets through. However, the sources do note that the impact of a successful SQL injection (such as reading, modifying, or deleting data, executing admin operations, interacting with the file system, or executing OS commands) depends on database features and privileges [3].

#### gemini:gemini-3.5-flash-lite — LLM-only (no passages)

> **1. How to Make It Safe (Application Layer)**
> 
> Never concatenate user input directly into SQL strings for column names or directions (`ASC`/`DESC`). Instead, use a **whitelist approach**:
> 
> *   **Sort Columns:** Map the user's input to a hardcoded, safe list of valid column names in your application logic. If the input doesn't match the whitelist, default to a safe column.
> *   **Sort Direction:** Validate that the input strictly equals `ASC` or `DESC` (case-insensitive). Default to `ASC` for any other value.
> 
> *Example (Python/SQLAlchemy concept):*
> ```python
> ALLOWED_COLUMNS = {"date": "created_at", "name": "user_name", "amount": "total"}
> sort_col = ALLOWED_COLUMNS.get(user_input_col, "created_at") # Default fallback
> sort_dir = "DESC" if user_input_dir.upper() == "DESC" else "ASC"
> 
> # Safe to use because values are controlled by the whitelist
> query = f"SELECT * FROM reports ORDER BY {sort_col} {sort_dir}"
> ```
> *(Note: Parameterization (`?` or `%s`) cannot be used for column names or SQL keywords in standard database drivers, which is why whitelisting is mandatory).*
> 
> ---
> 
> **2. How to Set Up the Database Account (Defense-in-Depth)**
> 
> If an injection vulnerability bypasses your validation, limit the blast radius by following the **Principle of Least Privilege**:
> 
> *   **Read-Only Access:** The database account used by the reporting page should only have `SELECT` permissions on the specific tables or views required for reporting. 
> *   **No DDL/DML:** Strip all permissions for `INSERT`, `UPDATE`, `DELETE`, `DROP`, `ALTER`, etc.
> *   **Disable Dangerous Features:** Ensure the account cannot access administrative functions, execute system commands (e.g., `xp_cmdshell` in SQL Server), or read sensitive system tables.
> *   **Isolation:** Use a dedicated database user account solely for this reporting service, entirely separate from the account used by the core transactional application.

#### groq:openai/gpt-oss-20b — RAG (with passages)

> The retrieved sources do not contain enough information to answer this question. They explain that the safest approach is to map user‑supplied sort columns and directions to a strict allow‑list of application‑owned values and to use parameterized queries for all dynamic data [1][4]. However, the passages do not describe how to configure the database account or what privilege level to assign in the event that an injection still succeeds.

#### groq:openai/gpt-oss-20b — LLM-only (no passages)

> **1. Make the sort clause safe**
> 
> | Step | What to do | Why it works |
> |------|------------|--------------|
> | **Whitelist the column names** | Keep a hard‑coded list of allowed columns (e.g., `['name','date','status']`). Map the user’s choice to that list before building the query. | Only known, safe identifiers are ever used. |
> | **Whitelist the direction** | Accept only `"ASC"` or `"DESC"` (case‑insensitive). | Prevents arbitrary text from being injected. |
> | **Build the query with placeholders for data, not identifiers** | Example (Python/psycopg2):<br>`sql = f"SELECT * FROM reports ORDER BY {allowed_col} {allowed_dir}"`<br>Only the identifier part is interpolated after validation; the rest of the query uses parameters. | No user data ever goes into a parameter placeholder, so the DB engine can’t treat it as SQL. |
> | **Avoid string concatenation for the rest of the query** | Use parameterized queries for all other user inputs. | Keeps the rest of the statement safe. |
> 
> **2. Database account hardening (in case something slips through)**
> 
> | Principle | Implementation |
> |-----------|----------------|
> | **Least privilege** | Create a dedicated DB user (e.g., `reports_reader`) that has only `SELECT` rights on the `reports` table (and any other tables it needs). No `INSERT`, `UPDATE`, `DELETE`, `DROP`, etc. |
> | **Restrict schema access** | Grant the user only the specific schema(s) it needs. |
> | **Use row‑level security (RLS) if applicable** | If you need to filter rows per user, enable RLS and define policies. |
> | **Enable logging & alerting** | Log all queries from that user and set alerts for suspicious patterns (e.g., repeated failed logins, unusual query shapes). |
> | **Rotate credentials** | Use short‑lived credentials or a secrets manager to avoid long‑term exposure. |
> 
> **Quick checklist**
> 
> 1. Validate column → whitelist.  
> 2. Validate direction → whitelist.  
> 3. Build query with validated identifiers only.  
> 4. Parameterize all other inputs.  
> 5. Run under a DB user with only `SELECT` on the required tables.  
> 6. Log and monitor that user’s activity.  
> 
> Following these steps will make the sort clause safe and ensure that even if an injection slips through, the damage is limited to read‑only access.
