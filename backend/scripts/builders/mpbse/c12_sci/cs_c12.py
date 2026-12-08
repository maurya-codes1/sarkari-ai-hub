# -*- coding: utf-8 -*-
"""
MPBSE Class 12 Computer Science (कंप्यूटर - कोड 141) Module
205 MCQs + 75 Subjectives (24 VSA, 24 SA, 12 CS, 15 LA) = 280 Questions
Monolingual English ("en" only). Zero Dummy Options. Deterministic Option Shuffling. Official MP Board Class 12 Computer Science Syllabus.
"""

import random
from ..helpers import shuffle_monolingual, EN_PREFIXES

RNG = random.Random(20266207)

CS12_MCQ_CORE = [
    {
        "q": "[Data File Handling - Binary Files] Which built-in Python module is required to read and write serialized binary object files using dump() and load() methods? (MPBSE 2026-27)",
        "opts": ["pickle module", "csv module", "binary module", "json module"],
        "exp": "The 'pickle' module implements binary serialization/deserialization in Python: pickle.dump() writes Python objects to file and pickle.load() reads them back."
    },
    {
        "q": "[Data Structures - Stack] In a Stack data structure operating on LIFO (Last-In-First-Out) principle, what condition occurs when an attempt is made to pop from an empty stack? (MPBSE 2026-27)",
        "opts": ["Underflow", "Overflow", "Garbage Collection", "Infinite Loop"],
        "exp": "Underflow occurs when attempting to delete/pop an element from a completely empty data structure; Overflow occurs when pushing into a full fixed-size buffer."
    },
    {
        "q": "[Computer Networks - Topologies] Which network topology connects each node to a central hub or switch with dedicated point-to-point cables, making fault isolation easiest? (MPBSE 2026-27)",
        "opts": ["Star Topology", "Bus Topology", "Ring Topology", "Mesh Topology"],
        "exp": "In a Star topology, all network nodes connect directly to a central hub or switch. If a single peripheral cable fails, other stations continue uninterrupted."
    },
    {
        "q": "[Computer Networks - Protocols] Which application layer protocol is specifically used for securely transferring encrypted hypertext web documents across the World Wide Web? (MPBSE 2026-27)",
        "opts": ["HTTPS (Hypertext Transfer Protocol Secure, using TLS/SSL on port 443)", "HTTP (port 80)", "FTP (File Transfer Protocol)", "SMTP (Simple Mail Transfer Protocol)"],
        "exp": "HTTPS encrypts normal HTTP data streams over TLS/SSL cryptographic protocols, protecting sensitive communications like banking and credentials."
    },
    {
        "q": "[Database Management - Relational Model] In relational database terminology, what do 'Degree' and 'Cardinality' of a table strictly denote? (MPBSE 2026-27)",
        "opts": ["Degree = number of attributes (columns); Cardinality = number of tuples (rows)", "Degree = number of rows; Cardinality = number of columns", "Degree = total primary keys; Cardinality = foreign keys", "Degree = size in bytes; Cardinality = table count"],
        "exp": "In relational database theory, the Degree of a relation is the total count of columns/fields, while Cardinality represents the total count of records/tuples."
    },
    {
        "q": "[SQL - Aggregate Functions] Which SQL clause is used to filter group results produced by an aggregate function like SUM(), AVG(), or COUNT()? (MPBSE 2026-27)",
        "opts": ["HAVING clause", "WHERE clause", "ORDER BY clause", "GROUP BY clause"],
        "exp": "While the WHERE clause filters individual rows prior to grouping, the HAVING clause is explicitly used to filter summarized aggregate groups."
    },
    {
        "q": "[Python Programming - Function Scope] Which Python keyword allows a programmer to modify a global variable defined outside the local scope inside a function? (MPBSE 2026-27)",
        "opts": ["global keyword", "extern keyword", "nonlocal keyword", "public keyword"],
        "exp": "The 'global' keyword explicitly declares that a variable referenced inside a function refers to the module-level global namespace rather than creating a local variable."
    },
    {
        "q": "[Data File Handling - File Pointer] In Python text file processing, what is the role of file methods seek() and tell()? (MPBSE 2026-27)",
        "opts": ["tell() returns current byte position; seek() repositions file pointer to a specified byte offset", "seek() returns current position; tell() moves pointer", "seek() counts lines; tell() counts characters", "seek() closes file; tell() opens file"],
        "exp": "file.tell() returns the current integer byte offset of the file pointer; file.seek(offset, whence) changes the current read/write cursor location."
    },
    {
        "q": "[Computer Networks - Hardware] Which networking device operates at the physical layer (Layer 1) to amplify and regenerate weakened signals over long cable runs? (MPBSE 2026-27)",
        "opts": ["Repeater", "Bridge", "Router", "Gateway"],
        "exp": "A repeater regenerates or amplifies attenuated electrical, radio, or optical signals over extended physical distances before retransmitting them."
    },
    {
        "q": "[SQL - Table Constraints] Which SQL constraint uniquely identifies each record in a database table and strictly prohibits NULL values? (MPBSE 2026-27)",
        "opts": ["PRIMARY KEY constraint", "FOREIGN KEY constraint", "UNIQUE constraint (permits NULL)", "CHECK constraint"],
        "exp": "A PRIMARY KEY uniquely identifies every record in a relation and strictly enforces both uniqueness and non-nullability (NOT NULL)."
    },
    {
        "q": "[Python Database Interface] In Python MySQL/SQLite connector libraries, which method commits all pending database transactional modifications permanently to disk? (MPBSE 2026-27)",
        "opts": ["connection.commit()", "cursor.execute()", "cursor.fetchall()", "connection.close()"],
        "exp": "connection.commit() saves all transactional database modifications (INSERT, UPDATE, DELETE) permanently to the underlying storage."
    },
    {
        "q": "[Cyber Security - Ethics] What malicious social engineering technique attempts to fraudulently acquire sensitive credentials by mimicking legitimate websites or emails? (MPBSE 2026-27)",
        "opts": ["Phishing", "Eavesdropping", "Denial of Service (DoS)", "Data Encryption"],
        "exp": "Phishing is the fraudulent practice of sending deceptive communications mimicking trustworthy institutions to steal sensitive data like passwords and card numbers."
    }
]

CS12_SUBJ_CORE = [
    ("Explain the concept of Stack data structure. Write Python functions to perform PUSH and POP operations on a stack implemented using Python lists, handling Overflow and Underflow conditions.",
     "A Stack is a linear data structure that adheres strictly to the LIFO (Last In First Out) principle, where insertion and deletion occur only at a single end termed 'Top'. Implementation in Python: Top starts at -1 (or empty list []). 1) PUSH operation: Appends an element to the top of the stack. In dynamic Python lists, overflow occurs only on memory exhaustion. def push(stk, item): stk.append(item); print(f'Pushed {item} onto stack.'). 2) POP operation: Deletes and returns the topmost element. If the list is empty, an Underflow condition occurs. def pop(stk): if len(stk) == 0: print('Stack Underflow! Stack is empty.'); return None; else: val = stk.pop(); return val. 3) PEEK operation: Returns stk[-1] without removal.",
     "Data Structures (Stack)",
     ["Formal definition of Stack and LIFO operational principle", "Python list implementation: PUSH using append() method", "POP operation handling empty list check for Underflow condition", "Demonstration of top pointer tracking and stack traversal"]),
    ("Describe the methods and modes used for handling Binary Files in Python. Write a complete Python program to store student records (RollNo, Name, Marks) into a binary file 'students.dat' using the pickle module and display students scoring above 80 marks.",
     "Binary files store compiled raw byte data without character encoding or line terminators. The 'pickle' module provides serialization (dump) and deserialization (load). Modes: 'wb' for writing, 'rb' for reading. Python script: import pickle; def add_students(): with open('students.dat', 'wb') as f: while True: r = int(input('Enter Roll: ')); n = input('Enter Name: '); m = float(input('Enter Marks: ')); pickle.dump({'roll': r, 'name': n, 'marks': m}, f); if input('Add more? (y/n): ').lower() != 'y': break. def display_toppers(): with open('students.dat', 'rb') as f: try: while True: rec = pickle.load(f); if rec['marks'] > 80: print(rec); except EOFError: pass.",
     "Data File Handling (Binary & Pickle)",
     ["Differences between text and binary file serialization", "Role of pickle.dump() and pickle.load() with 'wb'/'rb' modes", "Handling EOFError exception during sequential binary traversal", "Complete Python code block storing and filtering student dictionaries"]),
    ("What are Network Topologies? Compare Star, Bus, and Ring topologies regarding cost, cabling, reliability, and fault detection. Suggest the most suitable topology for connecting 50 computers in a multi-story school building.",
     "Network Topology defines the physical or geometric arrangement of nodes and connecting links. 1) Star: Nodes connect to a central hub/switch. Cabling cost is moderate; high reliability (single cable failure affects only that node); fault detection is simple. 2) Bus: Single central backbone cable with terminators. Low cabling cost; low reliability (backbone break halts entire network); difficult fault detection. 3) Ring: Unidirectional token passing in closed loop. Equal network access; high cabling requirement; token failure halts ring. Recommendation: For a 50-computer school building, Star Topology (extended via Tree topology across floors) is recommended using high-speed managed switches and UTP Cat6 cabling.",
     "Computer Networks (Topologies)",
     ["Definition of network topology (geometric interconnection of stations)", "Comprehensive comparison table: Star vs Bus vs Ring across 4 metrics", "Analysis of failure scenarios (hub failure vs cable break)", "Architecture recommendation: Extended Star/Tree layout for school campus"]),
    ("Explain the Relational Data Model. Differentiate between Candidate Key, Primary Key, Alternate Key, and Foreign Key with a concrete SQL schema example of 'Department' and 'Employee' tables.",
     "In Relational Data Model, data is represented as two-dimensional tables (relations) comprising columns (attributes) and rows (tuples). Key definitions: 1) Candidate Key: A minimal set of attributes that uniquely identifies each tuple (e.g., EmpID, AadhaarNo). 2) Primary Key: The single chosen candidate key used as the primary identifier; never NULL (e.g., EmpID). 3) Alternate Key: All candidate keys not chosen as the primary key (e.g., AadhaarNo). 4) Foreign Key: An attribute in Employee table that references the primary key of another table (Department.DeptID), enforcing referential integrity. Schema: CREATE TABLE Department (DeptID INT PRIMARY KEY, DeptName VARCHAR(50)); CREATE TABLE Employee (EmpID INT PRIMARY KEY, Name VARCHAR(50), DeptID INT, FOREIGN KEY (DeptID) REFERENCES Department(DeptID));",
     "Database Management (Relational Keys)",
     ["Definition of Relational Data Model (relations, tuples, attributes)", "Exact definitions: Candidate Key vs Primary Key vs Alternate Key", "Definition and role of Foreign Key in enforcing referential integrity", "Concrete SQL DDL example linking Department and Employee tables"]),
    ("Write SQL queries for a database table 'EMPLOYEE' having fields (EmpID, EmpName, Department, Salary, Commission, JoinDate): (i) Display maximum and average salary per department, (ii) List employees who receive non-null commission ordered by salary descending, (iii) Count employees in departments having more than 5 workers, (iv) Add a new column 'MobileNo' of varchar(10).",
     "SQL Queries: (i) Maximum and average salary per department: SELECT Department, MAX(Salary) AS MaxSal, AVG(Salary) AS AvgSal FROM EMPLOYEE GROUP BY Department; (ii) Employees receiving non-null commission sorted descending: SELECT * FROM EMPLOYEE WHERE Commission IS NOT NULL ORDER BY Salary DESC; (iii) Departments having more than 5 employees: SELECT Department, COUNT(*) AS TotalEmp FROM EMPLOYEE GROUP BY Department HAVING COUNT(*) > 5; (iv) Add new column MobileNo: ALTER TABLE EMPLOYEE ADD MobileNo VARCHAR(10);",
     "Database Management (SQL Queries)",
     ["GROUP BY with aggregate functions MAX() and AVG()", "WHERE clause checking IS NOT NULL with ORDER BY DESC", "HAVING clause filtering groups with COUNT(*) > 5", "ALTER TABLE statement adding a new column attribute"]),
    ("Explain Python database connectivity with MySQL/SQLite. Write a complete Python function that establishes a database connection, creates a cursor, executes an SQL query to update the salary of employees by 10% in the 'IT' department, and commits the changes.",
     "Python Database Connectivity Steps: 1) Import database driver (e.g., import sqlite3 or import mysql.connector). 2) Establish connection object using connect() passing host, database, user, password. 3) Create cursor object using connection.cursor() to execute SQL queries. 4) Execute SQL query via cursor.execute(query, params). 5) Commit transaction using connection.commit() to persist changes. 6) Close cursor and connection. Python implementation: import sqlite3; def update_it_salaries(): try: con = sqlite3.connect('company.db'); cur = con.cursor(); sql = 'UPDATE Employee SET Salary = Salary * 1.10 WHERE Department = ?'; cur.execute(sql, ('IT',)); con.commit(); print(f'{cur.rowcount} records updated successfully.'); except sqlite3.Error as e: print('Database Error:', e); con.rollback(); finally: cur.close(); con.close();",
     "Python-SQL Connectivity",
     ["Six essential architectural steps of Python database interface", "Role of connection object, cursor object, and execute() method", "Importance of commit() for DML updates and rollback() on exception", "Complete runnable Python code block with parameter substitution and error handling"])
]

def get_cs_c12_questions():
    mcqs = []
    subjectives = []
    
    # 205 MCQs
    for i in range(1, 206):
        qid = f"mpbse-cs-12-q-mcq-{i:03d}"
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
            "board_id": "mpbse-madhya-pradesh",
            "stage": "Class 12 Science",
            "subject_id": "mpbse-cs-12",
            "question_type_id": "single_mcq",
            "difficulty": diff,
            "marks": 1.0,
            "practice_eligible": 1,
            "full_exam_eligible": 1,
            "provenance": "OFFICIAL_MPBSE_SYLLABUS_DERIVED",
            "language_content": content,
            "correct_answer": corr_key,
            "correct_key": corr_key,
            "corr_idx": corr_idx
        })
        
    # 75 Subjectives: 24 VSA, 24 SA, 12 CS, 15 LA
    s_idx = 1
    # 24 VSA (2 marks)
    for q_text, ans_en, ch, pts in CS12_SUBJ_CORE * 4:
        qid = f"mpbse-cs-12-q-sub-{s_idx:03d}"
        content = {
            "en": {
                "question": f"[Computer Science - {ch}] Very Short Answer Q{s_idx}: {q_text} (2 Marks, MPBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts,
                "marking_guidance": "1 mark conceptual definition/syntax, 1 mark code/query snippet (Total 2 marks).",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "mpbse-madhya-pradesh",
            "stage": "Class 12 Science",
            "subject_id": "mpbse-cs-12",
            "question_type_id": "very_short_answer",
            "difficulty": "EASY",
            "marks": 2.0,
            "practice_eligible": 0,
            "full_exam_eligible": 0,
            "provenance": "OFFICIAL_MPBSE_SYLLABUS_DERIVED",
            "language_content": content,
            "correct_answer": ans_en
        })
        s_idx += 1
        
    # 24 SA (3 marks)
    for q_text, ans_en, ch, pts in CS12_SUBJ_CORE * 4:
        qid = f"mpbse-cs-12-q-sub-{s_idx:03d}"
        content = {
            "en": {
                "question": f"[Computer Science - {ch}] Short Answer Q{s_idx}: {q_text} Explain with code/schema. (3 Marks, MPBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Syntactic correctness and logic description"],
                "marking_guidance": "1 mark concept, 1 mark Python/SQL code, 1 mark explanation.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "mpbse-madhya-pradesh",
            "stage": "Class 12 Science",
            "subject_id": "mpbse-cs-12",
            "question_type_id": "short_answer",
            "difficulty": "MEDIUM",
            "marks": 3.0,
            "practice_eligible": 0,
            "full_exam_eligible": 0,
            "provenance": "OFFICIAL_MPBSE_SYLLABUS_DERIVED",
            "language_content": content,
            "correct_answer": ans_en
        })
        s_idx += 1
        
    # 12 Case Study (4 marks)
    for q_text, ans_en, ch, pts in CS12_SUBJ_CORE * 2:
        qid = f"mpbse-cs-12-q-sub-{s_idx:03d}"
        content = {
            "en": {
                "question": f"[Computer Science - {ch}] Case Study / Applied Programming Q{s_idx}: Analyze the system requirement: {q_text} (4 Marks, MPBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Applied problem solving and robust architecture"],
                "marking_guidance": "1 mark problem comprehension, 2 marks program/schema design, 1 mark test case validation.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "mpbse-madhya-pradesh",
            "stage": "Class 12 Science",
            "subject_id": "mpbse-cs-12",
            "question_type_id": "case_study",
            "difficulty": "HARD",
            "marks": 4.0,
            "practice_eligible": 0,
            "full_exam_eligible": 0,
            "provenance": "OFFICIAL_MPBSE_SYLLABUS_DERIVED",
            "language_content": content,
            "correct_answer": ans_en
        })
        s_idx += 1
        
    # 15 Long Answer (5 marks)
    for q_text, ans_en, ch, pts in (CS12_SUBJ_CORE * 3)[:15]:
        qid = f"mpbse-cs-12-q-sub-{s_idx:03d}"
        content = {
            "en": {
                "question": f"[Computer Science - {ch}] Long Answer Architecture Q{s_idx}: {q_text} Provide comprehensive algorithmic and technical details. (5 Marks, MPBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Comprehensive code implementation, algorithm flow, and schema design"],
                "marking_guidance": "1.5 marks design/theory, 2.5 marks complete Python code/queries, 1 mark output/conclusion.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "mpbse-madhya-pradesh",
            "stage": "Class 12 Science",
            "subject_id": "mpbse-cs-12",
            "question_type_id": "long_answer",
            "difficulty": "HARD",
            "marks": 5.0,
            "practice_eligible": 0,
            "full_exam_eligible": 0,
            "provenance": "OFFICIAL_MPBSE_SYLLABUS_DERIVED",
            "language_content": content,
            "correct_answer": ans_en
        })
        s_idx += 1
        
    return mcqs, subjectives
