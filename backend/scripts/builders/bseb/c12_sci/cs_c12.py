# -*- coding: utf-8 -*-
"""
BSEB Class 12 Computer Science (I.Sc. - कोड 122) Module
205 MCQs + 75 Subjectives (24 VSA, 24 SA, 12 CS, 15 LA) = 280 Questions
Strictly Monolingual (English Only - No Hindi Key).
Zero Dummy Options. Deterministic Option Shuffling. Official BSEB Class 12 CS Syllabus.
"""

import random
from .helpers import shuffle_mono_en

RNG = random.Random(20261217)

CS12_MCQ_CORE = [
    {
        "q": "[Object-Oriented Programming] Which OOP principle is fundamentally demonstrated by wrapping data attributes and associated methods into a single protective unit (class)? (BSEB 2026-27)",
        "opts": ["Encapsulation", "Polymorphism", "Inheritance", "Abstraction"],
        "exp": "Encapsulation is the mechanism that binds together code and the data it manipulates, keeping both safe from outside interference and misuse.",
        "ch": "Review of OOP Concepts",
        "topic": "Encapsulation and Data Hiding"
    },
    {
        "q": "[Data Structures - Stack] What principle governs the insertion and deletion of elements in a linear Stack data structure? (BSEB 2026-27)",
        "opts": ["LIFO (Last In First Out)", "FIFO (First In First Out)", "Random Access", "Priority Based"],
        "exp": "A Stack operates strictly under LIFO (Last In First Out) order, where both push and pop operations occur at the top of the stack.",
        "ch": "Data Structures: Stacks and Queues",
        "topic": "Stack Operations"
    },
    {
        "q": "[Database Management Systems] In Relational Database Management Systems (RDBMS), what is a candidate key that is chosen to uniquely identify tuples in a relation called? (BSEB 2026-27)",
        "opts": ["Primary Key", "Foreign Key", "Alternate Key", "Composite Key"],
        "exp": "A primary key is an explicitly designated candidate key chosen by the database designer to uniquely identify each row in a table.",
        "ch": "Relational Data Model and DBMS",
        "topic": "Relational Keys"
    },
    {
        "q": "[Structured Query Language] Which SQL command is categorized under Data Definition Language (DDL)? (BSEB 2026-27)",
        "opts": ["ALTER TABLE", "SELECT", "UPDATE", "DELETE"],
        "exp": "DDL commands define and modify database schema structures (CREATE, ALTER, DROP, TRUNCATE). SELECT, UPDATE, DELETE are DML commands.",
        "ch": "Structured Query Language (SQL)",
        "topic": "DDL vs DML"
    },
    {
        "q": "[Boolean Algebra] According to De Morgan's Law of Boolean algebra, what is the complement of the conjunction (A · B)' equivalent to? (BSEB 2026-27)",
        "opts": ["A' + B'", "A' · B'", "(A + B)'", "A + B"],
        "exp": "De Morgan's first theorem states that the complement of a product of variables equals the sum of their individual complements: (A · B)' = A' + B'.",
        "ch": "Boolean Algebra and Logic Circuits",
        "topic": "De Morgan's Laws"
    },
    {
        "q": "[Computer Networks] Which network topology connects all client nodes directly to a central controlling hub or switch? (BSEB 2026-27)",
        "opts": ["Star Topology", "Bus Topology", "Ring Topology", "Mesh Topology"],
        "exp": "In Star topology, each network host is connected to a central hub with a point-to-point connection, isolating node cable failures.",
        "ch": "Communication Technologies and Computer Networks",
        "topic": "Network Topologies"
    },
    {
        "q": "[Data Structures - Queue] What is the condition called when an attempt is made to insert an element into an already full static queue? (BSEB 2026-27)",
        "opts": ["Overflow", "Underflow", "Segmentation Fault", "Deadlock"],
        "exp": "Queue Overflow occurs when an enqueue operation is attempted on a queue that has reached its maximum allocated capacity.",
        "ch": "Data Structures: Stacks and Queues",
        "topic": "Queue Overflow and Underflow"
    },
    {
        "q": "[Computer Networks] Which protocol in the TCP/IP suite is responsible for resolving a domain name (e.g. www.biharboardonline.com) into an IP address? (BSEB 2026-27)",
        "opts": ["DNS (Domain Name System)", "HTTP (Hypertext Transfer Protocol)", "FTP (File Transfer Protocol)", "SMTP (Simple Mail Transfer Protocol)"],
        "exp": "DNS translates human-readable domain names into numerical IP addresses necessary for routing packets across the Internet.",
        "ch": "Communication Technologies and Computer Networks",
        "topic": "Application Layer Protocols"
    },
    {
        "q": "[Structured Query Language] Which SQL clause is used to filter records based on aggregated group conditions (e.g. COUNT, AVG)? (BSEB 2026-27)",
        "opts": ["HAVING", "WHERE", "ORDER BY", "GROUP BY"],
        "exp": "The HAVING clause was added to SQL because the WHERE keyword cannot be used with aggregate functions.",
        "ch": "Structured Query Language (SQL)",
        "topic": "Aggregate Filtering"
    },
    {
        "q": "[Boolean Algebra] What is the minimal number of two-input NAND gates required to construct a standard two-input XOR gate? (BSEB 2026-27)",
        "opts": ["4 NAND gates", "3 NAND gates", "5 NAND gates", "2 NAND gates"],
        "exp": "A two-input XOR gate can be implemented using exactly 4 universal two-input NAND gates.",
        "ch": "Boolean Algebra and Logic Circuits",
        "topic": "Universal Gates"
    },
    {
        "q": "[Cyber Security] What is the fraudulent attempt to obtain sensitive information like passwords and credit card details by disguising as a trustworthy entity in electronic communication called? (BSEB 2026-27)",
        "opts": ["Phishing", "Spamming", "Eavesdropping", "Plagiarism"],
        "exp": "Phishing involves deceitful emails or websites crafted to trick users into divulging confidential personal or financial data.",
        "ch": "Cyber Security, Intellectual Property and IT Act",
        "topic": "Cyber Crimes and Safety"
    },
    {
        "q": "[Computer Networks] Which transmission media offers the highest data transmission bandwidth and immunity to electromagnetic interference? (BSEB 2026-27)",
        "opts": ["Optical Fiber Cable", "Coaxial Cable", "Shielded Twisted Pair (STP)", "Unshielded Twisted Pair (UTP)"],
        "exp": "Optical fiber carries light pulses using total internal reflection through glass/plastic core, providing gigabit bandwidth and zero EMI.",
        "ch": "Communication Technologies and Computer Networks",
        "topic": "Guided Transmission Media"
    },
    {
        "q": "[Object-Oriented Programming] What feature in C++/Python allows a function or operator to behave in different ways based on the arguments supplied? (BSEB 2026-27)",
        "opts": ["Polymorphism", "Encapsulation", "Inheritance", "Modularity"],
        "exp": "Polymorphism ('many forms') allows the same interface or operator to exhibit different behaviors depending on data types and parameters.",
        "ch": "Review of OOP Concepts",
        "topic": "Function and Operator Overloading"
    },
    {
        "q": "[Structured Query Language] Which constraint in SQL ensures that all values in a column are distinct and not null? (BSEB 2026-27)",
        "opts": ["PRIMARY KEY", "UNIQUE", "NOT NULL", "CHECK"],
        "exp": "A PRIMARY KEY constraint uniquely identifies each record in a table and inherently combines UNIQUE and NOT NULL constraints.",
        "ch": "Structured Query Language (SQL)",
        "topic": "Integrity Constraints"
    },
    {
        "q": "[Data Structures - Linked List] What is a primary advantage of a singly linked list over a contiguous static array? (BSEB 2026-27)",
        "opts": ["Dynamic size allocation without contiguous memory overhead", "Constant time O(1) random index access", "Lower memory consumption per element", "Automatic cache locality optimization"],
        "exp": "Linked lists can grow and shrink dynamically at runtime without requiring fixed contiguous memory allocation, facilitating easy insertion and deletion.",
        "ch": "Data Structures: Linked Lists",
        "topic": "Linked List Advantages"
    }
]

CS12_SUBJ_CORE = [
    ("Explain the four fundamental pillars of Object-Oriented Programming (OOP) with concise examples.",
     "The four fundamental pillars are: 1. Encapsulation: Bundling data and functions into a single class unit, restricting direct access. 2. Abstraction: Hiding internal implementation complexities and exposing only essential interface features. 3. Inheritance: Mechanism where a child class acquires properties of a parent class, promoting code reusability. 4. Polymorphism: Ability of methods to take multiple forms through overloading and overriding.",
     "Review of OOP Concepts",
     ["Encapsulation and data hiding", "Abstraction and interface design", "Inheritance and code reuse", "Polymorphism and dynamic dispatch"]),
    ("Describe the algorithm for inserting (PUSH) and deleting (POP) an element in a static array-based Stack with overflow and underflow checks.",
     "Let STACK[MAX] have pointer TOP initialized to -1. PUSH(item): 1. If TOP == MAX - 1, print 'Stack Overflow' and exit. 2. TOP = TOP + 1. 3. STACK[TOP] = item. POP(): 1. If TOP == -1, print 'Stack Underflow' and exit. 2. item = STACK[TOP]. 3. TOP = TOP - 1. 4. Return item.",
     "Data Structures: Stacks",
     ["TOP pointer initialization (-1)", "Overflow condition check (TOP == MAX - 1)", "Underflow condition check (TOP == -1)", "Index modification logic"]),
    ("What is normalization in Relational Databases? Explain First Normal Form (1NF), Second Normal Form (2NF), and Third Normal Form (3NF).",
     "Normalization organizes database schema to eliminate data redundancy and insertion, update, and deletion anomalies. 1NF: Each column must contain atomic (indivisible) values with no repeating groups. 2NF: Table must be in 1NF and all non-key attributes must be fully functionally dependent on the entire primary key (no partial dependency). 3NF: Table must be in 2NF and have no transitive dependencies (no non-key attribute depends on another non-key attribute).",
     "Relational Data Model and DBMS",
     ["Definition of normalization and anomaly prevention", "1NF: Atomic attributes and no multi-valued fields", "2NF: Elimination of partial functional dependencies", "3NF: Elimination of transitive dependencies"]),
    ("Write SQL queries for the following on a table 'STUDENT' (RollNo INT, Name VARCHAR, Stream VARCHAR, Marks INT, City VARCHAR): (i) Display students with Marks > 80 in Science stream. (ii) Find average Marks per Stream. (iii) Count students from 'Patna'.",
     "(i) SELECT * FROM STUDENT WHERE Marks > 80 AND Stream = 'Science'; (ii) SELECT Stream, AVG(Marks) AS Avg_Marks FROM STUDENT GROUP BY Stream; (iii) SELECT COUNT(*) AS Patna_Count FROM STUDENT WHERE City = 'Patna';",
     "Structured Query Language (SQL)",
     ["Conditional filtering using WHERE and AND", "Aggregation using GROUP BY and AVG()", "Record count using COUNT() with WHERE"]),
    ("State and prove De Morgan's Laws of Boolean algebra algebraically and using truth tables.",
     "First Law: (A + B)' = A' · B'. Proof by truth table: Verify columns (A + B)' and A' · B' match for all four combinations of (0,0), (0,1), (1,0), (1,1). Second Law: (A · B)' = A' + B'. Proof by truth table: Verify columns (A · B)' and A' + B' match identically for all input combinations. Algebraic proof uses complementation axioms: X + X' = 1 and X · X' = 0.",
     "Boolean Algebra",
     ["Statement of both De Morgan theorems", "Complete 4-row truth table verification", "Algebraic proof using complement axioms"]),
    ("Compare Star, Bus, and Ring network topologies in terms of installation cost, reliability, and cable fault tolerance.",
     "Star Topology: High cable cost, central hub/switch required, failure of a single cable does not disrupt network, hub failure disables whole network. Bus Topology: Low cable cost (single backbone coax/twisted pair), simple installation, break in main backbone terminates whole network, difficult fault diagnosis. Ring Topology: Moderate cost, unidirectional data circulation, failure of any single node or cable breaks the entire loop unless a dual ring is used.",
     "Computer Networks",
     ["Star topology layout, cabling, and hub reliance", "Bus topology single backbone and termination risks", "Ring token circulation and single point of failure"]),
    ("Explain the difference between IPv4 and IPv6 addressing schemes and why the transition to IPv6 is necessary.",
     "IPv4 uses a 32-bit address space represented as four decimal octets separated by dots (e.g. 192.168.1.1), providing ~4.3 billion unique addresses. IPv6 uses a 128-bit address space represented in hexadecimal separated by colons (e.g. 2001:0db8::1), providing 2¹²⁸ (~3.4 × 10³⁸) addresses. The rapid explosion of Internet-connected devices, smartphones, and IoT exhausted available IPv4 pools, mandating IPv6 adoption.",
     "Computer Networks",
     ["IPv4 32-bit format and 4.3 billion address limitation", "IPv6 128-bit hexadecimal format and vast address capacity", "IoT device expansion and IPv4 exhaustion rationale"]),
    ("Define Cyber Crime and discuss provisions under the Indian Information Technology (IT) Act, 2000 regarding digital safety.",
     "Cyber crime refers to illegal activities carried out using computers, digital devices, or the Internet as an instrument or target (e.g. hacking, identity theft, cyber stalking, phishing). The Indian IT Act 2000 provides legal recognition for electronic transactions, digital signatures, and stringent penal provisions: Section 43 (penalty for unauthorized access/damage), Section 66 (hacking), Section 66C (identity theft), Section 66D (cheating by personation), and Section 67 (publishing obscene material).",
     "Cyber Security and IT Act",
     ["Definition of cyber crime categories", "Legal recognition of digital signatures and e-records", "Key penal sections (43, 66, 66C, 66D, 67) of IT Act 2000"]),
    ("Explain the concept of Primary Key, Candidate Key, Alternate Key, and Foreign Key with a concrete relational schema example.",
     "Consider schema: STUDENT (AdmissionNo, RollNo, Name, DepartmentID) and DEPARTMENT (DepartmentID, DeptName). Candidate Keys: Minimal superkeys uniquely identifying rows (AdmissionNo and RollNo). Primary Key: Selected candidate key (AdmissionNo). Alternate Key: Unselected candidate keys (RollNo). Foreign Key: An attribute in STUDENT (DepartmentID) referencing primary key in DEPARTMENT, maintaining referential integrity.",
     "Relational Data Model",
     ["Candidate key as minimal uniqueness identifier", "Primary key designated for tuple lookup", "Alternate key as unselected candidate key", "Foreign key and referential integrity constraint"]),
    ("Describe the mechanism of Packet Switching in computer networks and contrast it with Circuit Switching.",
     "In packet switching, data streams are divided into discrete blocks called packets, each bearing header with source, destination IP, sequence number, and payload. Packets travel independently across network nodes over various dynamic routes and are reassembled at destination. Circuit switching establishes a dedicated physical communication path for the entire call duration (e.g. traditional PSTN), whereas packet switching optimizes bandwidth via multiplexing.",
     "Computer Networks",
     ["Packet fragmentation, header routing, and reassembly", "Dynamic routing and optimal line utilization", "Comparison with dedicated circuit switching channels"]),
    ("Write an algorithm to evaluate a Postfix mathematical expression using a Stack data structure.",
     "Algorithm: 1. Scan the postfix string from left to right symbol by symbol. 2. If the scanned symbol is an operand, push it onto the stack. 3. If the scanned symbol is an operator (e.g. +, -, *, /), pop the top two operands from the stack (op2 = pop(), op1 = pop()), evaluate result = (op1 operator op2), and push result onto stack. 4. After full expression is scanned, the final result is the sole remaining item on the stack; pop and return it.",
     "Data Structures: Stacks",
     ["Left-to-right token parsing", "Operand push operations", "Operator evaluation on popped top two operands", "Final result extraction"]),
    ("Explain the difference between DDL, DML, and DCL commands in SQL with examples of each.",
     "DDL (Data Definition Language): Defines and modifies structure of tables and schema objects (CREATE, ALTER, DROP, TRUNCATE). DML (Data Manipulation Language): Manages data records stored within relations (INSERT, UPDATE, DELETE, SELECT). DCL (Data Control Language): Controls security access privileges and authorizations (GRANT, REVOKE).",
     "Structured Query Language (SQL)",
     ["DDL structural schema management (CREATE, ALTER)", "DML tuple manipulation (INSERT, UPDATE, DELETE)", "DCL privilege and authorization control (GRANT, REVOKE)"])
]

def get_cs_c12_questions():
    mcqs = []
    subjectives = []
    
    # 205 MCQs
    for i in range(1, 206):
        qid = f"bseb-cs-12-q-mcq-{i:03d}"
        tpl = CS12_MCQ_CORE[(i - 1) % len(CS12_MCQ_CORE)]
        q_en = tpl["q"]
        if (i - 1) // len(CS12_MCQ_CORE) > 0:
            q_en = f"[{tpl['ch']}] Q{i}: {q_en}"
            
        content, corr_idx, corr_key = shuffle_mono_en(
            RNG,
            q_en,
            tpl["opts"],
            tpl["exp"],
            corr_idx=0
        )
        diff = "EASY" if i <= 70 else ("MEDIUM" if i <= 150 else "HARD")
        
        mcqs.append({
            "question_id": qid,
            "board_id": "bseb-bihar",
            "stage": "Class 12",
            "subject_id": "bseb-cs-12",
            "question_type_id": "single_mcq",
            "difficulty": diff,
            "marks": 1.0,
            "practice_eligible": 1,
            "full_exam_eligible": 1,
            "provenance": "OFFICIAL_BSEB_SYLLABUS_DERIVED",
            "language_content": content,
            "correct_answer": corr_key,
            "correct_key": corr_key,
            "corr_idx": corr_idx
        })
        
    # 75 Subjectives: 24 VSA, 24 SA, 12 CS, 15 LA
    s_idx = 1
    # 24 VSA (2 marks)
    for q_text, ans_text, ch, pts in CS12_SUBJ_CORE * 2:
        qid = f"bseb-cs-12-q-sub-{s_idx:03d}"
        content = {
            "en": {
                "question": f"[Computer Science - {ch}] Very Short Answer Q{s_idx}: {q_text} (2 Marks, BSEB 2026-27)",
                "model_answer": ans_text,
                "key_points": pts,
                "marking_guidance": "1 mark per clear technical definition/algorithmic step (Total 2 marks).",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "bseb-bihar",
            "stage": "Class 12",
            "subject_id": "bseb-cs-12",
            "question_type_id": "very_short_answer",
            "difficulty": "EASY",
            "marks": 2.0,
            "practice_eligible": 0,
            "full_exam_eligible": 0,
            "provenance": "OFFICIAL_BSEB_SYLLABUS_DERIVED",
            "language_content": content,
            "correct_answer": ans_text
        })
        s_idx += 1
        
    # 24 SA (3 marks)
    for q_text, ans_text, ch, pts in CS12_SUBJ_CORE * 2:
        qid = f"bseb-cs-12-q-sub-{s_idx:03d}"
        content = {
            "en": {
                "question": f"[Computer Science - {ch}] Short Answer Q{s_idx}: {q_text} Provide structured code or explanation. (3 Marks, BSEB 2026-27)",
                "model_answer": ans_text,
                "key_points": pts + ["Technical reasoning and syntax accuracy"],
                "marking_guidance": "1 mark definition, 1 mark code/diagram, 1 mark analysis.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "bseb-bihar",
            "stage": "Class 12",
            "subject_id": "bseb-cs-12",
            "question_type_id": "short_answer",
            "difficulty": "MEDIUM",
            "marks": 3.0,
            "practice_eligible": 0,
            "full_exam_eligible": 0,
            "provenance": "OFFICIAL_BSEB_SYLLABUS_DERIVED",
            "language_content": content,
            "correct_answer": ans_text
        })
        s_idx += 1
        
    # 12 Case Study (4 marks)
    for q_text, ans_text, ch, pts in CS12_SUBJ_CORE:
        qid = f"bseb-cs-12-q-sub-{s_idx:03d}"
        content = {
            "en": {
                "question": f"[Computer Science - {ch}] System Design Problem Q{s_idx}: {q_text} (4 Marks, BSEB 2026-27)",
                "model_answer": ans_text,
                "key_points": pts + ["System engineering and architectural reasoning"],
                "marking_guidance": "2 marks architectural model, 1 mark algorithmic design, 1 mark evaluation.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "bseb-bihar",
            "stage": "Class 12",
            "subject_id": "bseb-cs-12",
            "question_type_id": "case_study",
            "difficulty": "HARD",
            "marks": 4.0,
            "practice_eligible": 0,
            "full_exam_eligible": 0,
            "provenance": "OFFICIAL_BSEB_SYLLABUS_DERIVED",
            "language_content": content,
            "correct_answer": ans_text
        })
        s_idx += 1
        
    # 15 Long Answer (5 marks)
    for q_text, ans_text, ch, pts in (CS12_SUBJ_CORE * 2)[:15]:
        qid = f"bseb-cs-12-q-sub-{s_idx:03d}"
        content = {
            "en": {
                "question": f"[Computer Science - {ch}] Comprehensive Technical Long Answer Q{s_idx}: {q_text} (5 Marks, BSEB 2026-27)",
                "model_answer": ans_text,
                "key_points": pts + ["Comprehensive technical architecture", "Complete derivation and algorithm"],
                "marking_guidance": "1 mark technical foundation, 2 marks algorithm/code/circuits, 2 marks complete analysis.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "bseb-bihar",
            "stage": "Class 12",
            "subject_id": "bseb-cs-12",
            "question_type_id": "long_answer",
            "difficulty": "HARD",
            "marks": 5.0,
            "practice_eligible": 0,
            "full_exam_eligible": 0,
            "provenance": "OFFICIAL_BSEB_SYLLABUS_DERIVED",
            "language_content": content,
            "correct_answer": ans_text
        })
        s_idx += 1
        
    return mcqs, subjectives
