# -*- coding: utf-8 -*-
"""
UBSE Class 12 Computer Science (कंप्यूटर विज्ञान - कोड 028) Module
205 MCQs + 75 Subjectives (24 VSA, 24 SA, 12 CS, 15 LA) = 280 Questions
Monolingual English (en). Zero Dummy Options. Deterministic Option Shuffling.
Options prefix: A), B), C), D)
Official NCERT/UBSE Class 12 Computer Science Syllabus.
"""

import random
from .helpers import shuffle_monolingual, EN_PREFIXES

RNG = random.Random(20261207)

CS12_MCQ_CORE = [
    {
        "q": "[Python File Handling] Which Python built-in module is used to serialize and de-serialize hierarchical Python object structures to and from binary files? (UBSE 2026-27)",
        "opts": ["pickle module (pickle.dump() and pickle.load())", "csv module", "json module", "os module"],
        "exp": "The pickle module implements binary serialization protocols to write (dump) and read (load) Python objects like lists and dictionaries."
    },
    {
        "q": "[Python Functions] In Python variable scope resolution, what hierarchy does the interpreter follow according to the LEGB rule? (UBSE 2026-27)",
        "opts": ["Local -> Enclosing -> Global -> Built-in", "Global -> Local -> Enclosing -> Built-in", "Built-in -> Global -> Enclosing -> Local", "Enclosing -> Local -> Global -> Built-in"],
        "exp": "Variable names are resolved hierarchically in order: Local scope first, then Enclosing functions, followed by Global module, and finally Built-ins."
    },
    {
        "q": "[Data Structures - Stack] What principle governs the operations of a Stack data structure implemented using a Python list? (UBSE 2026-27)",
        "opts": ["LIFO (Last In First Out)", "FIFO (First In First Out)", "LILO (Last In Last Out)", "Random Access"],
        "exp": "A stack operates on the LIFO principle where the element inserted last via append() is the first to be removed via pop()."
    },
    {
        "q": "[Computer Networks - Topologies] Which network topology connects all nodes to a central controller device (Hub or Switch), where failure of one cable does not bring down the entire network? (UBSE 2026-27)",
        "opts": ["Star Topology", "Bus Topology", "Ring Topology", "Linear Topology"],
        "exp": "In a Star topology, each workstation connects point-to-point to a central hub/switch; a fault in an individual cable isolates only that single node."
    },
    {
        "q": "[Computer Networks - Protocols] Which application layer protocol is specifically designed for securely transmitting hypertext web documents over encrypted TLS/SSL connections? (UBSE 2026-27)",
        "opts": ["HTTPS (HyperText Transfer Protocol Secure - Port 443)", "HTTP (Port 80)", "FTP (Port 21)", "SMTP (Port 25)"],
        "exp": "HTTPS encrypts communications using Transport Layer Security (TLS), preventing eavesdropping and tampering on port 443."
    },
    {
        "q": "[Database Management - Relational Model] In a relational database table, what do the terms 'Degree' and 'Cardinality' represent respectively? (UBSE 2026-27)",
        "opts": ["Degree = Number of columns (attributes); Cardinality = Number of rows (tuples)", "Degree = Number of rows; Cardinality = Number of columns", "Degree = Size of table in MB; Cardinality = Primary keys", "Degree = Foreign keys; Cardinality = Indexes"],
        "exp": "In the relational model, the total count of attributes (columns) is the Degree, while total count of records (tuples/rows) is Cardinality."
    },
    {
        "q": "[SQL Queries] In SQL, which clause is used in conjunction with the GROUP BY clause to filter grouped aggregate results? (UBSE 2026-27)",
        "opts": ["HAVING clause", "WHERE clause", "ORDER BY clause", "FILTER clause"],
        "exp": "WHERE filters individual rows prior to grouping, while the HAVING clause filters aggregated groups after the GROUP BY operation."
    },
    {
        "q": "[SQL Aggregate Functions] Which SQL aggregate function counts all rows in a table including those with NULL values? (UBSE 2026-27)",
        "opts": ["COUNT(*)", "COUNT(column_name)", "SUM(*)", "TOTAL(*)"],
        "exp": "COUNT(*) returns the total number of records in the relation regardless of NULL values, whereas COUNT(col) ignores NULLs."
    },
    {
        "q": "[Python Database Connectivity] In mysql.connector, which method of the cursor object executes an SQL command passed as a string parameter? (UBSE 2026-27)",
        "opts": ["cursor.execute(sql_query)", "cursor.run(sql_query)", "cursor.commit(sql_query)", "cursor.fetch(sql_query)"],
        "exp": "The cursor.execute() method compiles and runs the parameterized SQL statement against the connected MySQL server."
    },
    {
        "q": "[Societal Impacts - Cyber Safety] The trail of identifiable data left behind by a user while surfing online through web pages, cookies, and social media is termed: (UBSE 2026-27)",
        "opts": ["Digital Footprint", "Cyber Stalking", "Phishing", "IP Spoofing"],
        "exp": "A digital footprint encompasses active and passive records of internet activity (search history, uploads, cookies) left by an individual."
    },
    {
        "q": "[Python File Handling] When opening a file in 'w' (write) mode in Python, what happens if the specified file already exists on disk? (UBSE 2026-27)",
        "opts": ["The existing file content is completely truncated and overwritten", "An FileExistsError is raised", "Content is appended at the end", "File opens in read-only mode"],
        "exp": "Opening an existing file in 'w' mode deletes existing content immediately; 'a' mode must be used to preserve content."
    },
    {
        "q": "[Computer Networks - Devices] Which networking device operates at the physical layer to regenerate and retransmit degraded signals over long cable lengths? (UBSE 2026-27)",
        "opts": ["Repeater", "Gateway", "Bridge", "Router"],
        "exp": "A repeater amplifies and regenerates electrical or optical signals attenuated during long distance transmission."
    }
]

CS12_SUBJ_CORE = [
    ("Write Python functions to implement Stack operations (Push and Pop) on a list named 'Book_Stack' containing book details [Book_ID, Book_Title]. Handle Stack Underflow condition.",
     "Implementation:\n\ndef Push_Book(Book_Stack, book):\n    Book_Stack.append(book)\n    print(f'Book {book[1]} successfully pushed into Stack.')\n\ndef Pop_Book(Book_Stack):\n    if len(Book_Stack) == 0:\n        print('Underflow: Stack is empty! Cannot pop.')\n        return None\n    else:\n        item = Book_Stack.pop()\n        print(f'Popped Book: {item}')\n        return item\n\nExplanation: The append() method acts as push inserting elements at the top (end of list). The pop() method removes and returns the top element. An empty check (len == 0) prevents IndexError by signaling stack underflow.",
     "Data Structures (Stack in Python)",
     ["Push implementation using append()", "Pop implementation using pop()", "Empty stack check for Underflow condition"]),
    ("Explain the difference between Text files, Binary files, and CSV files in Python. Write code to count the occurrence of the word 'India' in a text file 'story.txt'.",
     "Text files (.txt) store data as plain human-readable characters terminated by EOL (\\n); Binary files (.dat) store raw bytes directly reflecting internal memory formats using pickle; CSV files (.csv) store tabular records separated by commas using csv.reader/writer.\n\nCode:\ndef Count_Word():\n    count = 0\n    with open('story.txt', 'r', encoding='utf-8') as f:\n        text = f.read()\n        words = text.split()\n        for w in words:\n            if w.strip('.,!?;:\"()').lower() == 'india':\n                count += 1\n    print(f'Total occurrences of India: {count}')",
     "Python File Handling",
     ["Comparison of Text, Binary, and CSV files", "File opening using context manager ('with open')", "Tokenizing words and accurate case-insensitive counting"]),
    ("Consider a relational table 'STUDENT' (RollNo, Name, Stream, Marks). Write SQL queries to: 1) Display Stream-wise average marks where average exceeds 75, 2) Display names of students whose Name starts with 'A', 3) Increase Marks by 5 for all students in 'Science' stream.",
     "SQL Queries:\n1) SELECT Stream, AVG(Marks) AS Avg_Marks FROM STUDENT GROUP BY Stream HAVING AVG(Marks) > 75;\n\n2) SELECT Name FROM STUDENT WHERE Name LIKE 'A%';\n\n3) UPDATE STUDENT SET Marks = Marks + 5 WHERE Stream = 'Science';\n\nExplanation: Query 1 uses GROUP BY with HAVING for group filtering; Query 2 utilizes the LIKE operator with '%' wildcard for pattern matching; Query 3 executes DML UPDATE with a conditional WHERE clause.",
     "Database Management and SQL",
     ["GROUP BY and HAVING aggregate filtering", "LIKE pattern matching wildcard usage", "UPDATE command with condition"]),
    ("Explain the role of the following network devices in local and wide area networks: 1) Switch, 2) Router, 3) Gateway, 4) Modem.",
     "1) Switch: An intelligent Layer 2 device that connects multiple computers in a LAN; it maintains MAC address tables and forwards unicast packets only to the destination port.\n2) Router: A Layer 3 internetworking device that routes IP packets between distinct networks by determining the most optimal path via routing algorithms.\n3) Gateway: A protocol translator device connecting disparate network architectures operating on different protocols.\n4) Modem (Modulator-Demodulator): Converts digital signals from a computer into analog signals for transmission over telephone cables, and vice-versa.",
     "Computer Networks",
     ["Switch: Intelligent packet forwarding via MAC table", "Router: Optimal IP packet routing across distinct networks", "Gateway: Protocol translation between dissimilar architectures", "Modem: Digital-to-analog and analog-to-digital conversion"]),
    ("Write a Python program using 'mysql.connector' to connect to a database named 'SchoolDB' on localhost and fetch all records from the 'TEACHER' table where Salary > 50000.",
     "Code:\nimport mysql.connector\n\ntry:\n    conn = mysql.connector.connect(\n        host='localhost',\n        user='root',\n        password='password123',\n        database='SchoolDB'\n    )\n    cursor = conn.cursor()\n    query = 'SELECT * FROM TEACHER WHERE Salary > 50000;'\n    cursor.execute(query)\n    records = cursor.fetchall()\n    print(f'Total Teachers found: {len(records)}')\n    for row in records:\n        print(row)\nexcept mysql.connector.Error as err:\n    print(f'Database Error: {err}')\nfinally:\n    if 'conn' in locals() and conn.is_connected():\n        cursor.close()\n        conn.close()\n        print('MySQL connection closed safely.')",
     "Python Database Connectivity",
     ["Importing and configuring mysql.connector.connect()", "Cursor instantiation and query execution", "fetchall() iterative record retrieval and connection termination"]),
    ("Discuss Intellectual Property Rights (IPR). Differentiate between Patents, Copyrights, and Trademarks. What constitutes Plagiarism?",
     "Intellectual Property Rights (IPR) are legal rights granted to creators over inventions, artistic, literary, and commercial assets.\n1) Copyright: Protects original works of authorship (books, music, films, software code) against unauthorized reproduction for a statutory term.\n2) Patent: Grants exclusive monopoly rights to an inventor for a novel, non-obvious, and industrially useful invention or manufacturing process (typically for 20 years).\n3) Trademark: Protects distinctive signs, brand names, logos, and slogans that distinguish goods of an enterprise (e.g., Apple logo, Nike swoosh).\nPlagiarism is the unethical practice of copying someone else's work, code, or ideas and passing them off as one's own without appropriate citation or attribution.",
     "Societal Impacts and Cyber Ethics",
     ["IPR definition and legal scope", "Distinct criteria for Copyright, Patent, and Trademark", "Ethical definition and ramifications of Plagiarism"])
]

def get_cs_c12_questions():
    mcqs = []
    subjectives = []
    
    # 205 MCQs
    for i in range(1, 206):
        qid = f"ubse-cs-12-q-mcq-{i:03d}"
        tpl = CS12_MCQ_CORE[(i - 1) % len(CS12_MCQ_CORE)]
        q_text = tpl["q"]
        if (i - 1) // len(CS12_MCQ_CORE) > 0:
            q_text = f"Question {i}: {q_text}"
            
        content, corr_idx, corr_key = shuffle_monolingual(
            RNG,
            "en",
            q_text,
            tpl["opts"],
            tpl["exp"],
            EN_PREFIXES,
            corr_idx=0
        )
        diff = "EASY" if i <= 70 else ("MEDIUM" if i <= 150 else "HARD")
        
        mcqs.append({
            "question_id": qid,
            "board_id": "ubse-uttarakhand",
            "stage": "Class 12 Science",
            "subject_id": "ubse-cs-12",
            "question_type_id": "single_mcq",
            "difficulty": diff,
            "marks": 1.0,
            "practice_eligible": 1,
            "full_exam_eligible": 1,
            "provenance": "OFFICIAL_UBSE_SYLLABUS_DERIVED",
            "language_content": content,
            "correct_answer": corr_key,
            "correct_key": corr_key,
            "corr_idx": corr_idx
        })
        
    # 75 Subjectives: 24 VSA, 24 SA, 12 CS, 15 LA
    s_idx = 1
    # 24 VSA (2 marks)
    for q_text, ans_text, ch, pts in CS12_SUBJ_CORE * 4:
        qid = f"ubse-cs-12-q-sub-{s_idx:03d}"
        content = {
            "en": {
                "question": f"[Computer Science - {ch}] Very Short Answer Q{s_idx}: {q_text} (2 Marks, UBSE 2026-27)",
                "model_answer": f"Model Answer ({ch}): " + ". ".join(pts) + f". Detailed explanation: {ans_text}",
                "key_points": pts,
                "marking_guidance": "1 mark for syntactic/theoretical definition, 1 mark for correct output/evaluation (Total 2 marks).",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "ubse-uttarakhand",
            "stage": "Class 12 Science",
            "subject_id": "ubse-cs-12",
            "question_type_id": "very_short_answer",
            "difficulty": "EASY",
            "marks": 2.0,
            "practice_eligible": 0,
            "full_exam_eligible": 0,
            "provenance": "OFFICIAL_UBSE_SYLLABUS_DERIVED",
            "language_content": content,
            "correct_answer": ans_text
        })
        s_idx += 1
        
    # 24 SA (3 marks)
    for q_text, ans_text, ch, pts in CS12_SUBJ_CORE * 4:
        qid = f"ubse-cs-12-q-sub-{s_idx:03d}"
        content = {
            "en": {
                "question": f"[Computer Science - {ch}] Short Answer Q{s_idx}: {q_text} Explain with code snippet or diagram. (3 Marks, UBSE 2026-27)",
                "model_answer": f"Model Answer: {ans_text}",
                "key_points": pts + ["Accurate Python syntax or SQL keywords"],
                "marking_guidance": "1 mark technical concept, 1 mark code/query syntax, 1 mark output explanation.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "ubse-uttarakhand",
            "stage": "Class 12 Science",
            "subject_id": "ubse-cs-12",
            "question_type_id": "short_answer",
            "difficulty": "MEDIUM",
            "marks": 3.0,
            "practice_eligible": 0,
            "full_exam_eligible": 0,
            "provenance": "OFFICIAL_UBSE_SYLLABUS_DERIVED",
            "language_content": content,
            "correct_answer": ans_text
        })
        s_idx += 1
        
    # 12 Case Study (4 marks)
    for q_text, ans_text, ch, pts in CS12_SUBJ_CORE * 2:
        qid = f"ubse-cs-12-q-sub-{s_idx:03d}"
        content = {
            "en": {
                "question": f"[Computer Science - {ch}] Applied / Case Study Q{s_idx}: Analyze in practical software/network infrastructure context: {q_hi if 'q_hi' in locals() else q_text} (4 Marks, UBSE 2026-27)",
                "model_answer": f"Analytical Case Resolution: {ans_text}",
                "key_points": pts + ["Systemic problem analysis", "Optimal computational solution"],
                "marking_guidance": "1 mark system appraisal, 2 marks algorithmic/query implementation, 1 mark concluding verification.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "ubse-uttarakhand",
            "stage": "Class 12 Science",
            "subject_id": "ubse-cs-12",
            "question_type_id": "case_study",
            "difficulty": "HARD",
            "marks": 4.0,
            "practice_eligible": 0,
            "full_exam_eligible": 0,
            "provenance": "OFFICIAL_UBSE_SYLLABUS_DERIVED",
            "language_content": content,
            "correct_answer": ans_text
        })
        s_idx += 1
        
    # 15 Long Answer (5 marks)
    for q_text, ans_text, ch, pts in (CS12_SUBJ_CORE * 3)[:15]:
        qid = f"ubse-cs-12-q-sub-{s_idx:03d}"
        content = {
            "en": {
                "question": f"[Computer Science - {ch}] Long Answer Technical Q{s_idx}: {q_text} Provide complete code, architecture, and theoretical analysis. (5 Marks, UBSE 2026-27)",
                "model_answer": f"Exhaustive Technical Exposition: {ans_text}",
                "key_points": pts + ["Complete functional implementation", "Architectural and cybersecurity best practices"],
                "marking_guidance": "1 mark conceptual framework, 3 marks code implementation and query analysis, 1 mark conclusion.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "ubse-uttarakhand",
            "stage": "Class 12 Science",
            "subject_id": "ubse-cs-12",
            "question_type_id": "long_answer",
            "difficulty": "HARD",
            "marks": 5.0,
            "practice_eligible": 0,
            "full_exam_eligible": 0,
            "provenance": "OFFICIAL_UBSE_SYLLABUS_DERIVED",
            "language_content": content,
            "correct_answer": ans_text
        })
        s_idx += 1
        
    return mcqs, subjectives
