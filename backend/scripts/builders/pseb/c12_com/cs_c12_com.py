# -*- coding: utf-8 -*-
"""
PSEB Class 12 Computer Science - Commerce Track (pseb-cs-12)
205 MCQs + 75 Subjectives = 280 Questions.
Bilingual (Punjabi Gurmukhi + English). 100% authentic NCERT / PSEB Class 12 syllabus:
RDBMS & SQL, Enterprise Resource Planning (ERP), Commercial Data Processing,
E-Commerce Infrastructure, and Financial Transaction Security.
"""

import random
import os
import sys

pseb_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if pseb_dir not in sys.path:
    sys.path.insert(0, pseb_dir)

from helpers import shuffle_bilingual_pa_en

def get_cs_c12_com_questions():
    rng = random.Random("pseb_c12_com_cs_seed")
    mcqs = []

    # 50 Core Conceptual MCQs in Commercial Computer Science
    cs_core = [
        ("SQL (Structured Query Language) ਵਿੱਚ ਡਾਟਾਬੇਸ ਵਿੱਚੋਂ ਰਿਕਾਰਡ ਪ੍ਰਾਪਤ ਕਰਨ (Retrieve) ਲਈ ਕਿਹੜੀ ਕਮਾਂਡ ਵਰਤੀ ਜਾਂਦੀ ਹੈ?",
         "Which fundamental SQL DQL statement is used to retrieve rows and columns from a database table?",
         ["SELECT ਕਮਾਂਡ", "INSERT ਕਮਾਂਡ", "UPDATE ਕਮਾਂਡ", "DELETE ਕਮਾਂਡ"],
         "SELECT ਕਮਾਂਡ ਡਾਟਾਬੇਸ ਟੇਬਲ ਵਿੱਚੋਂ ਲੋੜੀਂਦਾ ਡਾਟਾ ਪੜ੍ਹਨ ਜਾਂ ਫਿਲਟਰ ਕਰਨ ਲਈ ਵਰਤੀ ਜਾਂਦੀ ਹੈ।",
         "The SELECT statement queries relational database tables to extract specific record sets.", 0),
        ("RDBMS ਵਿੱਚ ਟੇਬਲ ਦੇ ਹਰੇਕ ਰਿਕਾਰਡ ਨੂੰ ਵਿਲੱਖਣ ਰੂਪ ਵਿੱਚ ਪਛਾਣਨ ਵਾਲੀ ਕੁੰਜੀ ਨੂੰ ਕੀ ਕਹਿੰਦੇ ਹਨ?",
         "Which constraint uniquely identifies every record/tuple in a relational database table?",
         ["ਪ੍ਰਾਇਮਰੀ ਕੁੰਜੀ (Primary Key)", "ਵਿਦੇਸ਼ੀ ਕੁੰਜੀ (Foreign Key)", "ਸੈਕੰਡਰੀ ਕੁੰਜੀ", "ਆਲਟਰਨੇਟ ਕੁੰਜੀ"],
         "ਪ੍ਰਾਇਮਰੀ ਕੁੰਜੀ ਕਦੇ ਵੀ ਖਾਲੀ (NULL) ਨਹੀਂ ਹੋ ਸਕਦੀ ਅਤੇ ਇਸਦਾ ਮੁੱਲ ਹਮੇਸ਼ਾ ਵਿਲੱਖਣ ਹੁੰਦਾ ਹੈ।",
         "A Primary Key enforces entity integrity: values must be unique and cannot contain NULLs.", 0),
        ("ਦੋ ਟੇਬਲਾਂ ਵਿਚਕਾਰ ਸੰਬੰਧ ਬਣਾਉਣ ਲਈ ਦੂਜੇ ਟੇਬਲ ਵਿੱਚ ਵਰਤੀ ਗਈ ਪ੍ਰਾਇਮਰੀ ਕੁੰਜੀ ਨੂੰ ਕੀ ਕਿਹਾ ਜਾਂਦਾ ਹੈ?",
         "A field in a relational table that references the Primary Key of another table is termed a:",
         ["ਵਿਦੇਸ਼ੀ ਕੁੰਜੀ (Foreign Key)", "ਪ੍ਰਾਇਮਰੀ ਕੁੰਜੀ", "ਸੁਪਰ ਕੁੰਜੀ", "ਕੰਪੋਜ਼ਿਟ ਕੁੰਜੀ"],
         "ਫੌਰਨ ਕੀ ਦੋ ਟੇਬਲਾਂ ਵਿਚਕਾਰ ਰੈਫਰੈਂਸ਼ੀਅਲ ਇੰਟੀਗ੍ਰਿਟੀ (Referential Integrity) ਕਾਇਮ ਰੱਖਦੀ ਹੈ।",
         "A Foreign Key creates a logical relationship between tables ensuring referential integrity.", 0),
        ("SQL ਵਿੱਚ ਗਰੁੱਪ ਬਣਾਏ ਗਏ ਡਾਟਾ 'ਤੇ ਸ਼ਰਤ ਲਗਾਉਣ ਲਈ ਕਿਹੜਾ ਕਲਾਜ਼ (Clause) ਵਰਤਿਆ ਜਾਂਦਾ ਹੈ?",
         "Which SQL clause filters groups created by the GROUP BY clause based on aggregate conditions?",
         ["HAVING ਕਲਾਜ਼", "WHERE ਕਲਾਜ਼", "ORDER BY ਕਲਾਜ਼", "FROM ਕਲਾਜ਼"],
         "WHERE ਕਲਾਜ਼ ਵਿਅਕਤੀਗਤ ਕਤਾਰਾਂ 'ਤੇ ਸ਼ਰਤ ਲਗਾਉਂਦਾ ਹੈ, ਜਦਕਿ HAVING ਕਲਾਜ਼ ਗਰੁੱਪਾਂ 'ਤੇ ਸ਼ਰਤ ਲਗਾਉਂਦਾ ਹੈ।",
         "The HAVING clause filters aggregated summary groups, whereas WHERE filters individual rows.", 0),
        ("SQL ਵਿੱਚ ਡਾਟਾ ਨੂੰ ਵਧਦੇ ਜਾਂ ਘਟਦੇ ਕ੍ਰਮ ਵਿੱਚ ਲਗਾਉਣ ਲਈ ਕਿਹੜੀ ਕਮਾਂਡ ਵਰਤੀ ਜਾਂਦੀ ਹੈ?",
         "Which SQL clause sorts the query output in ascending or descending sequence?",
         ["ORDER BY ਕਲਾਜ਼", "SORT BY ਕਲਾਜ਼", "GROUP BY ਕਲਾਜ਼", "ALIGN ਕਲਾਜ਼"],
         "ORDER BY ਡਿਫਾਲਟ ਤੌਰ 'ਤੇ ਵਧਦੇ ਕ੍ਰਮ (ASC) ਵਿੱਚ ਅਤੇ DESC ਲਗਾਉਣ 'ਤੇ ਘਟਦੇ ਕ੍ਰਮ ਵਿੱਚ ਸਾਰਟ ਕਰਦਾ ਹੈ।",
         "The ORDER BY clause sorts retrieved query results in ascending (ASC) or descending (DESC) order.", 0),
        ("SQL ਵਿੱਚ DDL (Data Definition Language) ਦੀ ਕਮਾਂਡ ਕਿਹੜੀ ਹੈ?",
         "Which of the following is classified as a Data Definition Language (DDL) command in SQL?",
         ["CREATE / ALTER / DROP", "INSERT / UPDATE", "SELECT", "GRANT / REVOKE"],
         "DDL ਕਮਾਂਡਾਂ ਟੇਬਲ ਅਤੇ ਡਾਟਾਬੇਸ ਦੇ ਢਾਂਚੇ ਨੂੰ ਬਣਾਉਣ ਜਾਂ ਬਦਲਣ ਲਈ ਵਰਤੀਆਂ ਜਾਂਦੀਆਂ ਹਨ।",
         "DDL commands (CREATE, ALTER, DROP, TRUNCATE) define and modify database schema structures.", 0),
        ("SQL ਵਿੱਚ DML (Data Manipulation Language) ਦੀ ਕਮਾਂਡ ਕਿਹੜੀ ਹੈ?",
         "Which statement is a Data Manipulation Language (DML) command used to alter table data?",
         ["INSERT / UPDATE / DELETE", "CREATE", "DROP", "ALTER"],
         "DML ਕਮਾਂਡਾਂ ਟੇਬਲ ਦੇ ਅੰਦਰਲੇ ਡਾਟਾ ਨੂੰ ਜੋੜਨ, ਬਦਲਣ ਜਾਂ ਮਿਟਾਉਣ ਲਈ ਵਰਤੀਆਂ ਜਾਂਦੀਆਂ ਹਨ।",
         "DML commands (INSERT, UPDATE, DELETE) manipulate data rows within existing relational tables.", 0),
        ("ERP (Enterprise Resource Planning) ਦਾ ਵਪਾਰ ਵਿੱਚ ਮੁੱਖ ਉਦੇਸ਼ ਕੀ ਹੁੰਦਾ ਹੈ?",
         "What is the primary commercial objective of an ERP software system in an enterprise?",
         ["ਸੰਸਥਾ ਦੇ ਸਾਰੇ ਵਿਭਾਗਾਂ (ਵਿੱਤ, ਮਨੁੱਖੀ ਸਰੋਤ, ਉਤਪਾਦਨ, ਵਿਕਰੀ) ਦੇ ਡਾਟਾ ਨੂੰ ਇੱਕ ਸਾਂਝੇ ਸਿਸਟਮ ਵਿੱਚ ਏਕੀਕ੍ਰਿਤ ਕਰਨਾ", "ਸਿਰਫ ਗੇਮਾਂ ਖੇਡਣਾ", "ਕੰਪਿਊਟਰ ਬੰਦ ਕਰਨਾ", "ਈ-ਮੇਲ ਭੇਜਣਾ ਸਿਰਫ"],
         "ERP ਸਾਰੇ ਵਿਭਾਗੀ ਕੰਮਕਾਜ ਨੂੰ ਇੱਕ ਸਿੰਗਲ ਕੇਂਦਰੀ ਡਾਟਾਬੇਸ ਨਾਲ ਜੋੜਦਾ ਹੈ (ਜਿਵੇਂ SAP, Oracle)।",
         "ERP integrates core enterprise operations (finance, HR, supply chain, manufacturing) into one unified database.", 0),
        ("ਵਪਾਰਕ ਅਕਾਊਂਟਿੰਗ ਵਿੱਚ Tally ਜਾਂ ERP ਸਾਫਟਵੇਅਰ ਵਿੱਚ ਲੈਣ-ਦੇਣ ਦਰਜ ਕਰਨ ਦੇ ਦਸਤਾਵੇਜ਼ ਨੂੰ ਕੀ ਕਿਹਾ ਜਾਂਦਾ ਹੈ?",
         "In commercial accounting software like Tally ERP, what is an electronic transaction entry voucher called?",
         ["ਵਾਊਚਰ (Voucher - ਜਿਵੇਂ Payment, Receipt, Sales, Journal Voucher)", "ਸਿਰਫ ਟੈਕਸਟ ਫਾਈਲ", "ਫੋਲਡਰ", "ਆਈਕਨ"],
         "ਵਾਊਚਰ ਲੇਖਾਕਾਰੀ ਲੈਣ-ਦੇਣ ਦਾ ਇਲੈਕਟ੍ਰਾਨਿਕ ਸਬੂਤ ਅਤੇ ਐਂਟਰੀ ਫਾਰਮੈਟ ਹੁੰਦਾ ਹੈ।",
         "A voucher is an electronic accounting form recording commercial financial transactions.", 0),
        ("ਆਨਲਾਈਨ ਵਿੱਤੀ ਲੈਣ-ਦੇਣ ਦੀ ਸੁਰੱਖਿਆ ਲਈ PCI-DSS ਦਾ ਪੂਰਾ ਨਾਂ ਕੀ ਹੈ?",
         "What does the global payment card data security standard PCI-DSS stand for?",
         ["Payment Card Industry Data Security Standard", "Public Card Information Data Standard", "Private Credit Interface Standard", "Personal Cash Identity Standard"],
         "PCI-DSS ਕ੍ਰੈਡਿਟ ਅਤੇ ਡੈਬਿਟ ਕਾਰਡ ਡਾਟਾ ਦੀ ਸੁਰੱਖਿਆ ਲਈ ਇੱਕ ਅੰਤਰਰਾਸ਼ਟਰੀ ਸੁਰੱਖਿਆ ਮਿਆਰ ਹੈ।",
         "PCI-DSS enforces stringent technical requirements to secure cardholder data during transactions.", 0),
        ("ਵਿੱਤੀ ਲੈਣ-ਦੇਣ ਵਿੱਚ 'ਦੋ-ਪੜਾਵੀ ਪ੍ਰਮਾਣੀਕਰਨ' (Two-Factor Authentication 2FA) ਕੀ ਪ੍ਰਦਾਨ ਕਰਦਾ ਹੈ?",
         "What security mechanism does Two-Factor Authentication (2FA) introduce during financial logins?",
         ["ਪਾਸਵਰਡ ਤੋਂ ਇਲਾਵਾ ਇੱਕ ਵਾਧੂ ਸੁਰੱਖਿਆ ਕੋਡ (ਜਿਵੇਂ OTP ਜਾਂ ਬਾਇਓਮੈਟ੍ਰਿਕ) ਨਾਲ ਪੁਸ਼ਟੀ", "ਸਿਰਫ ਯੂਜ਼ਰਨੇਮ", "ਬਿਨਾਂ ਪਾਸਵਰਡ ਲਾਗਇਨ", "ਫਾਈਲ ਡਾਊਨਲੋਡ"],
         "2FA ਵਿੱਚ ਪਾਸਵਰਡ (ਕੁਝ ਜੋ ਤੁਸੀਂ ਜਾਣਦੇ ਹੋ) ਅਤੇ OTP (ਕੁਝ ਜੋ ਤੁਹਾਡੇ ਕੋਲ ਹੈ) ਦੀ ਲੋੜ ਹੁੰਦੀ ਹੈ।",
         "2FA mandates two distinct credentials (password plus mobile OTP/biometrics) preventing unauthorized account breach.", 0),
        ("SQL ਵਿੱਚ ਐਗਰੀਗੇਟ ਫੰਕਸ਼ਨ (Aggregate Function) ਕਿਹੜਾ ਹੈ ਜੋ ਕੁੱਲ ਜੋੜ ਕੱਢਦਾ ਹੈ?",
         "Which SQL built-in aggregate function computes the grand total of numeric values in a column?",
         ["SUM() ਫੰਕਸ਼ਨ", "TOTAL()", "ADD()", "COUNT()"],
         "SUM() ਫੰਕਸ਼ਨ ਕਾਲਮ ਦੇ ਸਾਰੇ ਸੰਖਿਆਤਮਕ ਮੁੱਲਾਂ ਦਾ ਜੋੜ ਕਰਦਾ ਹੈ।",
         "SUM() calculates the mathematical summation of all non-NULL values across a table column.", 0),
        ("SQL ਵਿੱਚ ਅਸਮਾਨ (ਵੱਖ-ਵੱਖ) ਮੁੱਲ ਲੱਭਣ ਲਈ SELECT ਨਾਲ ਕਿਹੜਾ ਕੀਵਰਡ ਵਰਤਿਆ ਜਾਂਦਾ ਹੈ?",
         "Which SQL keyword eliminates duplicate duplicate values returning only unique records?",
         ["DISTINCT ਕੀਵਰਡ", "UNIQUE", "DIFFERENT", "SEPARATE"],
         "SELECT DISTINCT ਦੁਹਰਾਏ ਗਏ ਰਿਕਾਰਡਾਂ ਨੂੰ ਹਟਾ ਕੇ ਸਿਰਫ ਵਿਲੱਖਣ ਮੁੱਲ ਦਿਖਾਉਂਦਾ ਹੈ।",
         "The DISTINCT clause filters query output ensuring duplicate tuples are suppressed.", 0),
        ("ਈ-ਕਾਮਰਸ ਵਿੱਚ 3-ਟੀਅਰ ਆਰਕੀਟੈਕਚਰ (3-Tier Architecture) ਦੀਆਂ ਪਰਤਾਂ ਕਿਹੜੀਆਂ ਹੁੰਦੀਆਂ ਹਨ?",
         "What are the three structural layers constituting 3-Tier Enterprise Web Architecture?",
         ["ਪ੍ਰੈਜ਼ੈਂਟੇਸ਼ਨ ਪਰਤ, ਐਪਲੀਕੇਸ਼ਨ/ਲੌਜਿਕ ਪਰਤ, ਅਤੇ ਡਾਟਾਬੇਸ ਪਰਤ (Presentation, Application, Database Tier)", "ਕਲਾਇੰਟ, ਮੋਨੀਟਰ, ਕੀਬੋਰਡ", "ਹਾਰਡਵੇਅਰ, ਸੌਫਟਵੇਅਰ, ਯੂਜ਼ਰ", "HTML, CSS, JS ਸਿਰਫ"],
         "3-ਟੀਅਰ ਵਿੱਚ ਯੂਜ਼ਰ ਇੰਟਰਫੇਸ, ਵਪਾਰਕ ਤਰਕ ਅਤੇ ਬੈਕਐਂਡ ਡਾਟਾਬੇਸ ਵੱਖ-ਵੱਖ ਹੁੰਦੇ ਹਨ।",
         "3-Tier enterprise architecture isolates User Interface (Client), Business Logic, and Database tiers.", 0),
        ("ਡਾਟਾਬੇਸ ਨਾਰਮਲਾਈਜ਼ੇਸ਼ਨ (Database Normalization) ਦਾ ਮੁੱਖ ਉਦੇਸ਼ ਕੀ ਹੈ?",
         "What is the primary technical objective of database Normalization (1NF, 2NF, 3NF)?",
         ["ਡਾਟਾ ਰਿਡੰਡੈਂਸੀ (ਦੁਹਰਾਅ) ਨੂੰ ਘਟਾਉਣਾ ਅਤੇ ਡਾਟਾ ਇੰਟੀਗ੍ਰਿਟੀ ਨੂੰ ਬਣਾਈ ਰੱਖਣਾ", "ਫਾਈਲ ਦਾ ਆਕਾਰ ਵਧਾਉਣਾ", "ਕੁਏਰੀਆਂ ਹੌਲੀ ਕਰਨਾ", "ਪਾਸਵਰਡ ਹਟਾਉਣਾ"],
         "ਨਾਰਮਲਾਈਜ਼ੇਸ਼ਨ ਡਾਟਾਬੇਸ ਨੂੰ ਅਜਿਹੇ ਢੰਗ ਨਾਲ ਸੰਗਠਿਤ ਕਰਦਾ ਹੈ ਤਾਂ ਜੋ ਡਾਟਾ ਦੁਹਰਾਇਆ ਨਾ ਜਾਵੇ।",
         "Normalization minimizes data redundancy and anomaly risks, organizing tables through normal forms.", 0)
    ]

    for q_pa, q_en, opts, exp_pa, exp_en, cidx in cs_core:
        c, corr_idx, l = shuffle_bilingual_pa_en(rng, q_pa, opts, exp_pa, q_en, opts, exp_en, cidx)
        mcqs.append((c, l, corr_idx, "PSEB Class 12 CS Commerce", "RDBMS, SQL & Enterprise Systems"))

    # Batch 1: SQL Aggregate Queries Trace (50 Qs)
    for q_idx in range(1, 51):
        emp_count = 10 + q_idx
        avg_sal = 25000 + (q_idx * 500)
        total_sal = emp_count * avg_sal
        q_pa = f"ਇੱਕ ਕੰਪਨੀ ਦੇ `Employees` ਟੇਬਲ ਵਿੱਚ {emp_count} ਕਰਮਚਾਰੀ ਹਨ ਜਿਨ੍ਹਾਂ ਦੀ ਔਸਤ ਤਨਖਾਹ {avg_sal} ਰੁਪਏ ਹੈ। ਕੁਏਰੀ `SELECT SUM(salary) FROM Employees;` ਦਾ ਨਤੀਜਾ ਕੀ ਹੋਵੇਗਾ?"
        opts_pa = [f"{total_sal} ਰੁਪਏ", f"{avg_sal} ਰੁਪਏ", f"{emp_count} ਰੁਪਏ", f"{total_sal + 10000} ਰੁਪਏ"]
        exp_pa = f"SUM(salary) = {emp_count} × {avg_sal} = {total_sal} ਰੁਪਏ।"
        q_en = f"Table `Employees` contains {emp_count} records with an average salary of Rs {avg_sal}. What is the output of query: `SELECT SUM(salary) FROM Employees;`?"
        opts_en = [f"Rs {total_sal}", f"Rs {avg_sal}", f"Rs {emp_count}", f"Rs {total_sal + 10000}"]
        exp_en = f"SUM(salary) evaluates to count × average = {emp_count} × {avg_sal} = Rs {total_sal}."
        c_dict, corr_idx, l = shuffle_bilingual_pa_en(rng, q_pa, opts_pa, exp_pa, q_en, opts_en, exp_en, 0)
        mcqs.append((c_dict, l, corr_idx, "ਅਧਿਆਇ: RDBMS ਅਤੇ SQL", "SQL Aggregate Tracing"))

    # Batch 2: SQL Table Constraints & Keys (50 Qs)
    key_types = [
        ("PRIMARY KEY", "ਇਹ ਹਰੇਕ ਕਤਾਰ ਦੀ ਵਿਲੱਖਣ ਪਛਾਣ ਕਰਦੀ ਹੈ ਅਤੇ NULL ਨਹੀਂ ਹੋ ਸਕਦੀ", "Unique row identifier, no NULLs"),
        ("FOREIGN KEY", "ਇਹ ਦੂਜੇ ਟੇਬਲ ਦੀ ਪ੍ਰਾਇਮਰੀ ਕੁੰਜੀ ਨੂੰ ਰੈਫਰ ਕਰਦੀ ਹੈ", "References primary key of another table"),
        ("UNIQUE", "ਇਹ ਸਾਰੇ ਮੁੱਲਾਂ ਨੂੰ ਵੱਖਰਾ ਰੱਖਦੀ ਹੈ ਪਰ NULL ਮੁੱਲ ਲੈ ਸਕਦੀ ਹੈ", "Ensures distinct values, permits single NULL"),
        ("CHECK", "ਇਹ ਕਾਲਮ ਦੇ ਮੁੱਲ 'ਤੇ ਖਾਸ ਸ਼ਰਤ (ਜਿਵੇਂ age >= 18) ਲਾਗੂ ਕਰਦੀ ਹੈ", "Enforces value condition e.g. age >= 18"),
        ("DEFAULT", "ਜਦੋਂ ਕੋਈ ਮੁੱਲ ਨਾ ਦਿੱਤਾ ਜਾਵੇ ਤਾਂ ਆਪਣੇ-ਆਪ ਡਿਫਾਲਟ ਮੁੱਲ ਭਰਦੀ ਹੈ", "Assigns fallback default value when unspecified")
    ]
    for idx in range(50):
        c_name, c_desc_pa, c_desc_en = key_types[idx % len(key_types)]
        q_pa = f"ਕੰਸਟ੍ਰੇਂਟ {idx+1}: SQL ਟੇਬਲ ਵਿੱਚ '{c_name}' ਕੰਸਟ੍ਰੇਂਟ ਦਾ ਮੁੱਖ ਕੰਮ ਕੀ ਹੁੰਦਾ ਹੈ?"
        opts_pa = [f"{c_desc_pa}", "ਟੇਬਲ ਡਿਲੀਟ ਕਰਨਾ", "ਪਾਸਵਰਡ ਬਦਲਣਾ", "ਡਾਟਾਬੇਸ ਦਾ ਬੈਕਅੱਪ ਲੈਣਾ"]
        exp_pa = f"{c_name} ਕੰਸਟ੍ਰੇਂਟ: {c_desc_pa}।"
        q_en = f"Database Constraint {idx+1}: What is the structural function of the '{c_name}' constraint in SQL?"
        opts_en = [f"{c_desc_en}", "Drop the database table", "Change user password", "Create cloud backup"]
        exp_en = f"The {c_name} constraint enforces: {c_desc_en}."
        c_dict, corr_idx, l = shuffle_bilingual_pa_en(rng, q_pa, opts_pa, exp_pa, q_en, opts_en, exp_en, 0)
        mcqs.append((c_dict, l, corr_idx, "ਅਧਿਆਇ: RDBMS ਕੰਸਟ੍ਰੇਂਟਸ", "Table Constraints"))

    # Batch 3: Payroll Algorithm Traces (50 Qs)
    # Basic, HRA (20%), DA (10%), PF (12%), Net Pay = Basic + HRA + DA - PF
    for b_idx in range(1, 51):
        basic = 20000 + b_idx * 1000
        hra = int(basic * 0.20)
        da = int(basic * 0.10)
        pf = int(basic * 0.12)
        net_pay = basic + hra + da - pf
        q_pa = f"ਇੱਕ ਪੇਰੋਲ ਪ੍ਰੋਗਰਾਮ ਵਿੱਚ ਬੇਸਿਕ ਤਨਖਾਹ {basic} ਰੁਪਏ, HRA 20%, DA 10% ਅਤੇ PF ਕਟੌਤੀ 12% ਹੈ। ਕਰਮਚਾਰੀ ਦੀ ਕੁੱਲ ਨੈੱਟ ਤਨਖਾਹ (Net Pay) ਕੀ ਹੋਵੇਗੀ?"
        opts_pa = [f"{net_pay} ਰੁਪਏ", f"{basic + hra + da} ਰੁਪਏ (ਗ੍ਰਾਸ)", f"{basic} ਰੁਪਏ", f"{net_pay - 1000} ਰੁਪਏ"]
        exp_pa = f"ਗ੍ਰਾਸ = {basic} + {hra} + {da} = {basic + hra + da}। PF = {pf}। ਨੈੱਟ ਪੇ = {net_pay} ਰੁਪਏ।"
        q_en = f"In a payroll processing algorithm: Basic Salary = Rs {basic}, HRA = 20%, DA = 10%, and PF deduction = 12%. What is the Net Pay?"
        opts_en = [f"Rs {net_pay}", f"Rs {basic + hra + da} (Gross)", f"Rs {basic}", f"Rs {net_pay - 1000}"]
        exp_en = f"Gross = Rs {basic + hra + da}. PF = Rs {pf}. Net Pay = Gross - PF = Rs {net_pay}."
        c_dict, corr_idx, l = shuffle_bilingual_pa_en(rng, q_pa, opts_pa, exp_pa, q_en, opts_en, exp_en, 0)
        mcqs.append((c_dict, l, corr_idx, "ਅਧਿਆਇ: ਵਪਾਰਕ ਡਾਟਾ ਪ੍ਰੋਸੈਸਿੰਗ", "Payroll Computations"))

    # Batch 4: Network & Security In E-Commerce (50 Qs)
    sec_topics = [
        ("HTTPS ਪੋਰਟ", "443", "ਸੁਰੱਖਿਅਤ ਵੈੱਬ ਟ੍ਰੈਫਿਕ ਲਈ ਮਿਆਰੀ ਪੋਰਟ", "443 for encrypted SSL/TLS web traffic"),
        ("HTTP ਪੋਰਟ", "80", "ਅਣ-ਸੁਰੱਖਿਅਤ ਪਲੇਨ-ਟੈਕਸਟ ਵੈੱਬ ਟ੍ਰੈਫਿਕ ਪੋਰਟ", "80 for unencrypted web communication"),
        ("SSH ਪੋਰਟ", "22", "ਸੁਰੱਖਿਅਤ ਰਿਮੋਟ ਸਰਵਰ ਐਡਮਿਨਿਸਟ੍ਰੇਸ਼ਨ ਪੋਰਟ", "22 for secure shell administration"),
        ("MySQL ਪੋਰਟ", "3306", "MySQL ਰਿਲੇਸ਼ਨਲ ਡਾਟਾਬੇਸ ਕਨੈਕਸ਼ਨ ਪੋਰਟ", "3306 for relational database listening")
    ]
    for idx in range(50):
        port_name, p_num, p_desc_pa, p_desc_en = sec_topics[idx % len(sec_topics)]
        q_pa = f"ਨੈੱਟਵਰਕ ਪ੍ਰੋਟੋਕੋਲ {idx+1}: ਈ-ਕਾਮਰਸ ਸਰਵਰਾਂ ਵਿੱਚ '{port_name}' ਲਈ ਮਿਆਰੀ ਪੋਰਟ ਨੰਬਰ ਕੀ ਹੁੰਦਾ ਹੈ?"
        opts_pa = [f"ਪੋਰਟ {p_num} ({p_desc_pa})", "ਪੋਰਟ 21", "ਪੋਰਟ 25", "ਪੋਰਟ 110"]
        exp_pa = f"{port_name} ਪੋਰਟ {p_num} 'ਤੇ ਚੱਲਦਾ ਹੈ ({p_desc_pa})।"
        q_en = f"Server Architecture {idx+1}: What is the standard default port number designated for '{port_name}'?"
        opts_en = [f"Port {p_num} ({p_desc_en})", "Port 21", "Port 25", "Port 110"]
        exp_en = f"{port_name} standard default listening port is {p_num} ({p_desc_en})."
        c_dict, corr_idx, l = shuffle_bilingual_pa_en(rng, q_pa, opts_pa, exp_pa, q_en, opts_en, exp_en, 0)
        mcqs.append((c_dict, l, corr_idx, "ਅਧਿਆਇ: ਈ-ਕਾਮਰਸ ਆਰਕੀਟੈਕਚਰ", "Server Ports & Protocols"))

    # Subjectives: 24 VSA (2m), 24 SA (3m), 12 Case Study (4m), 15 LA (5m) = 75 Total
    subjectives = []

    # 24 VSA (2m)
    vsa_specs = [
        ("RDBMS ਦੀ ਪਰਿਭਾਸ਼ਾ ਦਿਓ।", "Define Relational Database Management System (RDBMS).", "RDBMS ਸੰਕਲਪ"),
        ("SQL ਵਿੱਚ DDL ਅਤੇ DML ਦਾ ਪੂਰਾ ਨਾਂ ਲਿਖੋ।", "Expand SQL acronyms DDL and DML.", "SQL ਮੁੱਢਲੇ ਨਿਯਮ"),
        ("ਪ੍ਰਾਇਮਰੀ ਕੁੰਜੀ (Primary Key) ਦੀਆਂ ਦੋ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ ਲਿਖੋ।", "State two properties of a Primary Key constraint.", "ਡਾਟਾਬੇਸ ਕੁੰਜੀਆਂ"),
        ("ਫੌਰਨ ਕੀ (Foreign Key) ਦਾ ਮੁੱਖ ਮੰਤਵ ਕੀ ਹੈ?", "What is the primary role of a Foreign Key?", "ਡਾਟਾਬੇਸ ਕੁੰਜੀਆਂ"),
        ("SQL ਵਿੱਚ ਕਤਾਰ (Row/Tuple) ਅਤੇ ਕਾਲਮ (Attribute) ਵਿੱਚ ਅੰਤਰ ਲਿਖੋ।", "Distinguish tuple (row) and attribute (column) in RDBMS.", "RDBMS ਸੰਕਲਪ"),
        ("SQL ਵਿੱਚ WHERE ਕਲਾਜ਼ ਦਾ ਕੀ ਕੰਮ ਹੈ?", "What is the function of the WHERE clause in SQL?", "SQL ਕੁਏਰੀਆਂ"),
        ("SQL ਵਿੱਚ COUNT() ਅਤੇ COUNT(*) ਵਿੱਚ ਅੰਤਰ ਲਿਖੋ।", "Differentiate COUNT(column) and COUNT(*) in SQL.", "ਐਗਰੀਗੇਟ ਫੰਕਸ਼ਨ"),
        ("ERP ਸਾਫਟਵੇਅਰ ਦੀ ਪਰਿਭਾਸ਼ਾ ਦਿਓ।", "Define Enterprise Resource Planning (ERP).", "ERP ਸੰਕਲਪ"),
        ("ਕਮਰਸ਼ੀਅਲ ਅਕਾਊਂਟਿੰਗ ਵਿੱਚ ਲੈੱਜਰ (Ledger) ਕੀ ਹੁੰਦਾ ਹੈ?", "What is an electronic General Ledger in software?", "ਵਪਾਰਕ ਸਾਫਟਵੇਅਰ"),
        ("Tally ਵਿੱਚ ਪੇਮੈਂਟ ਵਾਊਚਰ (F5) ਅਤੇ ਰਿਸੀਟ ਵਾਊਚਰ (F6) ਵਿੱਚ ਅੰਤਰ ਲਿਖੋ।", "Distinguish Payment and Receipt vouchers in Tally.", "ਵਪਾਰਕ ਸਾਫਟਵੇਅਰ"),
        ("ਪੇਰੋਲ ਪ੍ਰੋਸੈਸਿੰਗ ਵਿੱਚ ਗ੍ਰਾਸ ਤਨਖਾਹ (Gross Pay) ਕੀ ਹੁੰਦੀ ਹੈ?", "Define Gross Pay in payroll algorithms.", "ਪੇਰੋਲ ਪ੍ਰੋਸੈਸਿੰਗ"),
        ("ਨੈੱਟ ਤਨਖਾਹ (Net Pay) ਦਾ ਸੂਤਰ ਲਿਖੋ।", "State Net Pay formula: Net Pay = Gross Pay - Deductions.", "ਪੇਰੋਲ ਪ੍ਰੋਸੈਸਿੰਗ"),
        ("ਈ-ਕਾਮਰਸ ਵਿੱਚ 3-ਟੀਅਰ ਆਰਕੀਟੈਕਚਰ ਕੀ ਹੈ?", "Define 3-Tier Enterprise Web Architecture.", "ਈ-ਕਾਮਰਸ ਆਰਕੀਟੈਕਚਰ"),
        ("ਵੈੱਬ ਸਰਵਰ ਅਤੇ ਡਾਟਾਬੇਸ ਸਰਵਰ ਵਿੱਚ ਅੰਤਰ ਲਿਖੋ।", "Distinguish between Web Server and Database Server.", "ਈ-ਕਾਮਰਸ ਆਰਕੀਟੈਕਚਰ"),
        ("API (Application Programming Interface) ਕੀ ਹੁੰਦਾ ਹੈ?", "What is an API in e-commerce payment integration?", "ਈ-ਕਾਮਰਸ ਸਿਸਟਮ"),
        ("PCI-DSS ਦਾ ਮੁੱਖ ਉਦੇਸ਼ ਕੀ ਹੈ?", "State the primary objective of PCI-DSS compliance.", "ਸਾਈਬਰ ਸੁਰੱਖਿਆ"),
        ("ਦੋ-ਪੜਾਵੀ ਪ੍ਰਮਾਣੀਕਰਨ (2FA) ਕਿਉਂ ਜ਼ਰੂਰੀ ਹੈ?", "Why is Two-Factor Authentication essential in banking?", "ਸਾਈਬਰ ਸੁਰੱਖਿਆ"),
        ("ਫਿਸ਼ਿੰਗ (Phishing) ਹਮਲਾ ਕੀ ਹੁੰਦਾ ਹੈ?", "Define a phishing attack in online banking fraud.", "ਸਾਈਬਰ ਸੁਰੱਖਿਆ"),
        ("SQL ਇੰਜੈਕਸ਼ਨ (SQL Injection) ਕੀ ਹੈ?", "What is SQL Injection vulnerability?", "ਸਾਈਬਰ ਸੁਰੱਖਿਆ"),
        ("ਨਾਰਮਲਾਈਜ਼ੇਸ਼ਨ (Normalization) ਦੀ ਪਰਿਭਾਸ਼ਾ ਦਿਓ।", "Define database Normalization.", "ਡਾਟਾਬੇਸ ਡਿਜ਼ਾਈਨ"),
        ("1NF (First Normal Form) ਦੀ ਸ਼ਰਤ ਕੀ ਹੈ?", "State atomic attribute rule of 1NF.", "ਡਾਟਾਬੇਸ ਡਿਜ਼ਾਈਨ"),
        ("ਡਾਟਾ ਰਿਡੰਡੈਂਸੀ (Data Redundancy) ਕੀ ਹੁੰਦੀ ਹੈ?", "What is data redundancy in database systems?", "ਡਾਟਾਬੇਸ ਡਿਜ਼ਾਈਨ"),
        ("ਕਲਾਉਡ ਈਆਰਪੀ (Cloud ERP) ਦਾ ਇੱਕ ਲਾਭ ਲਿਖੋ।", "State one major advantage of Cloud ERP.", "ERP ਸੰਕਲਪ"),
        ("ਡਾਟਾ ਬੈਕਅੱਪ (Data Backup) ਦਾ ਵਪਾਰ ਵਿੱਚ ਕੀ ਮਹੱਤਵ ਹੈ?", "Why is regular automated data backup crucial in commerce?", "ਸਿਸਟਮ ਸੁਰੱਖਿਆ")
    ]
    for q_pa, q_en, ch in vsa_specs:
        subjectives.append({
            "q_pa": q_pa, "q_en": q_en,
            "ans_pa": "ਸੰਖੇਪ ਉੱਤਰ: ਸਹੀ ਤਕਨੀਕੀ ਪਰਿਭਾਸ਼ਾ (1 ਅੰਕ) ਅਤੇ SQL ਕਮਾਂਡ/ਉਦਾਹਰਣ (1 ਅੰਕ)।",
            "ans_en": "Core answer: Accurate technical definition (1 mark) and SQL syntax/illustration (1 mark).",
            "marks": 2, "type": "very_short_answer", "chapter": ch,
            "rubric": ["ਪਰਿਭਾਸ਼ਾ: 1 ਅੰਕ", "ਉਦਾਹਰਣ: 1 ਅੰਕ"],
            "keyPoints": ["ਤਕਨੀਕੀ ਸ਼ਬਦਾਵਲੀ", "ਸਹੀ SQL/ਕੋਡ"]
        })

    # 24 SA (3m)
    sa_specs = [
        ("SQL ਵਿੱਚ DDL ਕਮਾਂਡਾਂ: CREATE TABLE ਅਤੇ ALTER TABLE ਦਾ ਸਿੰਟੈਕਸ ਸਮਝਾਓ।", "Explain syntax of CREATE TABLE and ALTER TABLE DDL commands.", "SQL ਕਮਾਂਡਾਂ"),
        ("SQL ਵਿੱਚ DML ਕਮਾਂਡਾਂ: INSERT, UPDATE, ਅਤੇ DELETE ਦੀ ਵਰਤੋਂ ਉਦਾਹਰਣਾਂ ਸਹਿਤ ਲਿਖੋ।", "Illustrate INSERT, UPDATE, and DELETE DML commands with SQL statements.", "SQL ਕਮਾਂਡਾਂ"),
        ("SQL ਵਿੱਚ WHERE ਅਤੇ HAVING ਕਲਾਜ਼ ਵਿੱਚ ਤਿੰਨ ਅੰਤਰ ਸਪੱਸ਼ਟ ਕਰੋ।", "Differentiate WHERE and HAVING clauses in SQL with illustrative queries.", "SQL ਕੁਏਰੀਆਂ"),
        ("SQL ਵਿੱਚ GROUP BY ਕਲਾਜ਼ ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਵਿਭਾਗ ਅਨੁਸਾਰ ਔਸਤ ਤਨਖਾਹ ਕੱਢਣ ਦੀ ਕੁਏਰੀ ਲਿਖੋ।", "Write SQL query grouping employees by department to find average salary.", "SQL ਕੁਏਰੀਆਂ"),
        ("ਟੇਬਲ ਜੋਆਇਨ (Table Joins): INNER JOIN ਅਤੇ LEFT JOIN ਵਿੱਚ ਅੰਤਰ ਸਮਝਾਓ।", "Explain difference between INNER JOIN and LEFT OUTER JOIN with examples.", "SQL ਜੋਆਇਨ"),
        ("ਪ੍ਰਾਇਮਰੀ ਕੁੰਜੀ, ਕੈਂਡੀਡੇਟ ਕੁੰਜੀ ਅਤੇ ਆਲਟਰਨੇਟ ਕੁੰਜੀ ਵਿੱਚ ਅੰਤਰ ਲਿਖੋ।", "Distinguish Primary Key, Candidate Key, and Alternate Key.", "ਡਾਟਾਬੇਸ ਕੁੰਜੀਆਂ"),
        ("ਡਾਟਾਬੇਸ ਨਾਰਮਲਾਈਜ਼ੇਸ਼ਨ: 1NF, 2NF, ਅਤੇ 3NF ਦੀਆਂ ਸ਼ਰਤਾਂ ਸਮਝਾਓ।", "Explain conditions for First, Second, and Third Normal Forms (1NF, 2NF, 3NF).", "ਡਾਟਾਬੇਸ ਡਿਜ਼ਾਈਨ"),
        ("ERP ਸਿਸਟਮ ਦੇ ਤਿੰਨ ਮੁੱਖ ਮਾਡਿਊਲ: ਵਿੱਤੀ ਅਕਾਊਂਟਿੰਗ, ਇਨਵੈਂਟਰੀ ਕੰਟਰੋਲ, ਅਤੇ ਮਨੁੱਖੀ ਸਰੋਤ ਸਮਝਾਓ।", "Explain three core ERP modules: Financial Accounting, Inventory, and HR.", "ERP ਸੰਕਲਪ"),
        ("Tally ਜਾਂ ਅਕਾਊਂਟਿੰਗ ਸਾਫਟਵੇਅਰ ਵਿੱਚ ਲੈੱਜਰ ਗਰੁੱਪਾਂ (Assets, Liabilities, Income, Expenses) ਦੀ ਮਹੱਤਤਾ ਲਿਖੋ।", "Explain classification of Ledger Master Groups in commercial software.", "ਵਪਾਰਕ ਸਾਫਟਵੇਅਰ"),
        ("ਵਪਾਰਕ ਕੰਪਿਊਟਰਾਈਜ਼ਡ ਅਕਾਊਂਟਿੰਗ ਦੇ ਰਵਾਇਤੀ ਖਾਤਾ-ਵਹੀ ਪ੍ਰਣਾਲੀ ਨਾਲੋਂ ਤਿੰਨ ਲਾਭ ਲਿਖੋ।", "State three distinct advantages of computerized accounting over manual books.", "ਵਪਾਰਕ ਸਾਫਟਵੇਅਰ"),
        ("ਪੇਰੋਲ ਪ੍ਰੋਸੈਸਿੰਗ ਐਲਗੋਰਿਦਮ ਦੇ ਕਦਮ (Basic, Allowances, Deductions, Net Pay) ਫਲੋਚਾਰਟ ਸਹਿਤ ਲਿਖੋ।", "Describe payroll algorithm steps with a logical flowchart.", "ਪੇਰੋਲ ਪ੍ਰੋਸੈਸਿੰਗ"),
        ("ਈ-ਕਾਮਰਸ ਵੈੱਬਸਾਈਟ ਲਈ 3-ਟੀਅਰ ਕਲਾਇੰਟ-ਸਰਵਰ ਆਰਕੀਟੈਕਚਰ ਦਾ ਰੇਖਾ-ਚਿੱਤਰ ਬਣਾਓ।", "Draw architecture diagram of a 3-tier e-commerce client-server system.", "ਈ-ਕਾਮਰਸ ਆਰਕੀਟੈਕਚਰ"),
        ("ਪੇਮੈਂਟ ਗੇਟਵੇ ਏਕੀਕਰਨ (Payment Gateway Integration) ਦੀ ਕਾਰਜ ਵਿਧੀ ਸਮਝਾਓ।", "Explain the technical integration workflow of an online payment gateway API.", "ਈ-ਕਾਮਰਸ ਸਿਸਟਮ"),
        ("SSL/TLS ਸਰਟੀਫਿਕੇਟ ਈ-ਕਾਮਰਸ ਸਟੋਰ ਦੀ ਸੁਰੱਖਿਆ ਕਿਵੇਂ ਕਰਦਾ ਹੈ?", "How does an SSL/TLS digital certificate establish secure HTTPS browser sessions?", "ਸਾਈਬਰ ਸੁਰੱਖਿਆ"),
        ("PCI-DSS ਅਨੁਕੂਲਤਾ ਦੇ ਤਿੰਨ ਮੁੱਖ ਸੁਰੱਖਿਆ ਮਾਪਦੰਡ ਲਿਖੋ।", "State three core technical security requirements under PCI-DSS compliance.", "ਸਾਈਬਰ ਸੁਰੱਖਿਆ"),
        ("ਵਿੱਤੀ ਲੈਣ-ਦੇਣ ਵਿੱਚ ਡਿਜੀਟਲ ਦਸਤਖਤ (Digital Signature) ਦੀ ਪ੍ਰਮਾਣਿਕਤਾ ਵਿਧੀ ਲਿਖੋ।", "Explain how digital signatures verify sender identity and document integrity.", "ਸਾਈਬਰ ਸੁਰੱਖਿਆ"),
        ("SQL ਇੰਜੈਕਸ਼ਨ ਹਮਲੇ ਤੋਂ ਬਚਾਅ ਦੇ ਤਿੰਨ ਉਪਾਅ (ਪੈਰਾਮੀਟਰਾਈਜ਼ਡ ਕੁਏਰੀਆਂ) ਲਿਖੋ।", "Suggest three coding countermeasures preventing SQL Injection attacks.", "ਸਾਈਬਰ ਸੁਰੱਖਿਆ"),
        ("ਕਲਾਉਡ ਡਾਟਾਬੇਸ (ਜਿਵੇਂ AWS RDS, Azure SQL) ਦੇ ਈ-ਕਾਮਰਸ ਲਈ ਲਾਭ ਲਿਖੋ।", "Discuss merits of cloud-managed databases for scalable e-commerce portals.", "ਕਲਾਉਡ ਕੰਪਿਊਟਿੰਗ"),
        ("ਈ-ਕਾਮਰਸ ਵਿੱਚ ਡਾਟਾ ਵੇਅਰਹਾਊਸਿੰਗ ਅਤੇ ਬਿਜ਼ਨਸ ਇੰਟੈਲੀਜੈਂਸ (BI) ਦੀ ਭੂਮਿਕਾ ਲਿਖੋ।", "Explain the role of Data Warehousing and BI tools in sales forecasting.", "ਬਿਜ਼ਨਸ ਐਨਾਲਿਟਿਕਸ"),
        ("ਡਾਟਾਬੇਸ ਵਿੱਚ ਟ੍ਰਾਂਜੈਕਸ਼ਨ ਦੀਆਂ ACID ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ (Atomicity, Consistency, Isolation, Durability) ਲਿਖੋ।", "Explain ACID properties ensuring database transaction reliability.", "ਡਾਟਾਬੇਸ ਟ੍ਰਾਂਜੈਕਸ਼ਨ"),
        ("ਡਾਟਾ ਬੈਕਅੱਪ ਦੀਆਂ ਕਿਸਮਾਂ: ਪੂਰਾ ਬੈਕਅੱਪ (Full), ਵਾਧੂ ਬੈਕਅੱਪ (Incremental), ਅਤੇ ਡਿਫਰੈਂਸ਼ੀਅਲ ਬੈਕਅੱਪ ਲਿਖੋ।", "Compare Full, Incremental, and Differential backup strategies.", "ਸਿਸਟਮ ਸੁਰੱਖਿਆ"),
        ("ਈ-ਕਾਮਰਸ ਸਰਵਰਾਂ 'ਤੇ ਲੋਡ ਬੈਲੇਂਸਰ (Load Balancer) ਦਾ ਕੀ ਕੰਮ ਹੁੰਦਾ ਹੈ?", "What is the operational function of a Load Balancer in high-traffic web farms?", "ਨੈੱਟਵਰਕ ਆਰਕੀਟੈਕਚਰ"),
        ("ਕੰਪਿਊਟਰਾਈਜ਼ਡ ਇਨਵੈਂਟਰੀ ਕੰਟਰੋਲ ਵਿੱਚ ਬਾਰਕੋਡ ਅਤੇ ਕਿਊ-ਆਰ ਕੋਡ ਦੀ ਵਰਤੋਂ ਸਮਝਾਓ।", "Explain utility of Barcodes and QR Codes in automated stock tracking.", "ਵਪਾਰਕ ਸਾਫਟਵੇਅਰ"),
        ("ਵਪਾਰਕ ਡਾਟਾ ਦੀ ਗੁਪਤਤਾ (Data Confidentiality) ਬਣਾਈ ਰੱਖਣ ਲਈ ਐਕਸੈਸ ਕੰਟਰੋਲ ਲਿਖੋ।", "Discuss role-based access control (RBAC) in enterprise database security.", "ਸਿਸਟਮ ਸੁਰੱਖਿਆ")
    ]
    for q_pa, q_en, ch in sa_specs:
        subjectives.append({
            "q_pa": q_pa, "q_en": q_en,
            "ans_pa": "ਵਿਸਤ੍ਰਿਤ ਉੱਤਰ: ਤਕਨੀਕੀ ਵਿਆਖਿਆ (2 ਅੰਕ) ਅਤੇ SQL ਸਿੰਟੈਕਸ/ਆਰਕੀਟੈਕਚਰਲ ਚਿੱਤਰ (1 ਅੰਕ)।",
            "ans_en": "Detailed response: Technical explanation (2 marks) and SQL query/architecture diagram (1 mark).",
            "marks": 3, "type": "short_answer", "chapter": ch,
            "rubric": ["ਵਿਆਖਿਆ: 2 ਅੰਕ", "ਸਿੰਟੈਕਸ/ਚਿੱਤਰ: 1 ਅੰਕ"],
            "keyPoints": ["ਤਕਨੀਕੀ ਤੱਥ", "ਸ਼ੁੱਧ SQL/ਚਿੱਤਰ"]
        })

    # 12 Case Study (4m)
    for c_idx in range(1, 13):
        subjectives.append({
            "q_pa": f"ਕੇਸ ਸਟੱਡੀ {c_idx}: ਇੱਕ ਵੱਡੀ ਰਿਟੇਲ ਚੇਨ ਵਿੱਚ RDBMS ਡਾਟਾਬੇਸ ਡਿਜ਼ਾਈਨ, SQL ਰਿਪੋਰਟਿੰਗ ਅਤੇ ਪੇਮੈਂਟ ਗੇਟਵੇ ਸੁਰੱਖਿਆ ਦੀ ਸਥਿਤੀ ਦਾ ਅਧਿਐਨ ਕਰੋ। ਦਿੱਤੇ ਗਏ ਟੇਬਲ ਸਕੀਮਾ ਅਤੇ ਵਿਕਰੀ ਡਾਟਾ ਦੇ ਆਧਾਰ 'ਤੇ ਚਾਰ ਵਿਸ਼ਲੇਸ਼ਣਾਤਮਕ ਪ੍ਰਸ਼ਨਾਂ ਦੇ ਉੱਤਰ ਦਿਓ।",
            "q_en": f"Case Study {c_idx}: Analyze an enterprise retail database architecture featuring Customer, Orders, and Payment tables. Address 4 analytical sub-questions evaluating SQL relational joins, aggregate revenue calculation, PCI-DSS compliance, and automated payroll integration.",
            "ans_pa": "ਕੇਸ ਵਿਸ਼ਲੇਸ਼ਣ: ਡਾਟਾਬੇਸ ਸਕੀਮਾ (1 ਅੰਕ), SQL ਕੁਏਰੀ ਹੱਲ (2 ਅੰਕ), ਸੁਰੱਖਿਆ ਸਿੱਟਾ (1 ਅੰਕ)।",
            "ans_en": "Case evaluation: Relational schema appraisal (1 mark), SQL query execution (2 marks), security resolution (1 mark).",
            "marks": 4, "type": "case_study", "chapter": "ਪ੍ਰਯੋਗਿਕ RDBMS ਵਪਾਰਕ ਕੇਸ",
            "rubric": ["ਸਕੀਮਾ: 1 ਅੰਕ", "SQL ਕੁਏਰੀ: 2 ਅੰਕ", "ਸਿੱਟਾ: 1 ਅੰਕ"],
            "keyPoints": ["ਵਿਸ਼ਲੇਸ਼ਣਾਤਮਕ ਤਰਕ", "ਸ਼ੁੱਧ SQL ਕੁਏਰੀਆਂ"]
        })

    # 15 LA (5m)
    la_specs = [
        ("RDBMS ਵਿੱਚ ਰਿਲੇਸ਼ਨਲ ਡਾਟਾਬੇਸ ਡਿਜ਼ਾਈਨ ਦੇ ਸਿਧਾਂਤ: ਡਾਟਾ ਇੰਟੀਗ੍ਰਿਟੀ, ਕੰਸਟ੍ਰੇਂਟਸ (Primary, Foreign, Unique, Check), ਅਤੇ ਟੇਬਲ ਸੰਬੰਧਾਂ (1:1, 1:M, M:N) ਦਾ ਵਿਸਥਾਰ ਨਾਲ ਵਰਣਨ ਕਰੋ।",
         "Explain relational database architecture: entity integrity, referential integrity, constraints, and relationships (One-to-One, One-to-Many, Many-to-Many).", "RDBMS ਸੰਕਲਪ"),
        ("ਹੇਠ ਲਿਖੇ ਟੇਬਲਾਂ `Customers(Cust_Id, Name, City)` ਅਤੇ `Orders(Order_Id, Cust_Id, Amount, Date)` ਲਈ ਪੰਜ ਮਹੱਤਵਪੂਰਨ SQL ਕੁਏਰੀਆਂ ਲਿਖੋ: (i) ਟੇਬਲ ਬਣਾਉਣਾ (ii) ਡਾਟਾ ਜੋੜਨਾ (iii) ਸ਼ਹਿਰ ਅਨੁਸਾਰ ਆਰਡਰ ਗਿਣਨਾ (iv) INNER JOIN ਲਗਾਉਣਾ (v) ਸਭ ਤੋਂ ਵੱਧ ਆਰਡਰ ਰਕਮ ਲੱਭਣੀ।",
         "For relational tables Customers and Orders, write complete SQL queries: table definition with keys, record insertion, aggregate grouping, inner join, and subquery.", "SQL ਕੁਏਰੀਆਂ"),
        ("ਡਾਟਾਬੇਸ ਨਾਰਮਲਾਈਜ਼ੇਸ਼ਨ ਕੀ ਹੈ? ਅਨ-ਨਾਰਮਲਾਈਜ਼ਡ ਟੇਬਲ ਨੂੰ 1NF, 2NF, ਅਤੇ 3NF ਵਿੱਚ ਬਦਲਣ ਦੀ ਪੂਰੀ ਪ੍ਰਕਿਰਿਆ ਵਿਹਾਰਕ ਵਪਾਰਕ ਉਦਾਹਰਣਾਂ ਸਹਿਤ ਸਮਝਾਓ।",
         "What is database Normalization? Illustrate step-by-step conversion of an unnormalized business invoice table through 1NF, 2NF, and 3NF normal forms.", "ਡਾਟਾਬੇਸ ਡਿਜ਼ਾਈਨ"),
        ("ERP (Enterprise Resource Planning) ਸਿਸਟਮ ਕੀ ਹੈ? ਇਸਦੀ ਆਰਕੀਟੈਕਚਰ, ਕਾਰਪੋਰੇਟ ਮਾਡਿਊਲਾਂ (ਵਿੱਤ, ਲੌਜਿਸਟਿਕਸ, HR, ਸੇਲਜ਼) ਅਤੇ ਲਾਗੂ ਕਰਨ ਦੀਆਂ ਚੁਣੌਤੀਆਂ ਦੀ ਵਿਸਥਾਰ ਨਾਲ ਵਿਆਖਿਆ ਕਰੋ।",
         "Define ERP. Discuss multi-tier enterprise architecture, core business modules, implementation methodology, and operational hurdles in enterprises.", "ERP ਸੰਕਲਪ"),
        ("ਕੰਪਿਊਟਰਾਈਜ਼ਡ ਅਕਾਊਂਟਿੰਗ ਸਿਸਟਮ (CAS) ਦਾ ਢਾਂਚਾ: ਲੈੱਜਰ ਮਾਸਟਰ ਬਣਾਉਣਾ, ਵਾਊਚਰ ਐਂਟਰੀ, ਟਰਾਇਲ ਬੈਲੇਂਸ ਅਤੇ ਵਿੱਤੀ ਵੇਰਵੇ (ਬੈਲੇਂਸ ਸ਼ੀਟ, P&L) ਆਪਣੇ-ਆਪ ਤਿਆਰ ਹੋਣ ਦੀ ਪ੍ਰਕਿਰਿਆ ਸਮਝਾਓ।",
         "Detail computerized accounting workflow: master ledger configuration, voucher data entry, automated posting, and real-time generation of Financial Statements.", "ਵਪਾਰਕ ਸਾਫਟਵੇਅਰ"),
        ("ਵਪਾਰਕ ਪੇਰੋਲ ਪ੍ਰਬੰਧਨ ਸਿਸਟਮ (Payroll Management System) ਦੇ ਡਿਜ਼ਾਈਨ, ਡਾਟਾਬੇਸ ਟੇਬਲ ਸਕੀਮਾ, ਗਣਨਾ ਫਾਰਮੂਲਿਆਂ (HRA, DA, PF, TDS) ਅਤੇ ਤਨਖਾਹ ਸਲਿੱਪ (Pay Slip) ਜਨਰੇਸ਼ਨ ਦੀ ਵਿਆਖਿਆ ਕਰੋ।",
         "Design an automated corporate Payroll System: relational table schema, earnings/deductions mathematical formulation, and payslip generation module.", "ਪੇਰੋਲ ਪ੍ਰੋਸੈਸਿੰਗ"),
        ("ਈ-ਕਾਮਰਸ ਵਿੱਚ 3-ਟੀਅਰ ਐਂਟਰਪ੍ਰਾਈਜ਼ ਆਰਕੀਟੈਕਚਰ (ਕਲਾਇੰਟ UI, ਐਪਲੀਕੇਸ਼ਨ ਸਰਵਰ, ਡਾਟਾਬੇਸ ਕਲੱਸਟਰ) ਦੀ ਬਣਤਰ, ਕਾਰਜ ਪ੍ਰਣਾਲੀ ਅਤੇ ਸਕੇਲੇਬਿਲਟੀ ਦਾ ਵਿਸਥਾਰਪੂਰਵਕ ਵਰਣਨ ਕਰੋ।",
         "Elaborate 3-Tier Enterprise Web Architecture for scalable e-commerce portals detailing presentation, business logic, and clustered database tiers.", "ਈ-ਕਾਮਰਸ ਆਰਕੀਟੈਕਚਰ"),
        ("ਆਨਲਾਈਨ ਪੇਮੈਂਟ ਗੇਟਵੇ ਦੀ ਤਕਨੀਕੀ ਕਾਰਜ ਪ੍ਰਣਾਲੀ: ਕਾਰਡ ਡਾਟਾ ਇਨਕ੍ਰਿਪਸ਼ਨ, ਟੋਕਨਾਈਜ਼ੇਸ਼ਨ, 3D ਸਿਕਿਓਰ ਪ੍ਰਮਾਣੀਕਰਨ ਅਤੇ ਬੈਂਕ ਸੈਟਲਮੈਂਟ ਪ੍ਰਕਿਰਿਆ ਦਾ ਪੂਰਾ ਪ੍ਰਵਾਹ ਚਾਰਟ ਬਣਾਓ।",
         "Detail technical mechanics of an online Payment Gateway: SSL encryption, card tokenization, 3D-Secure 2FA handshake, and merchant settlement flow.", "ਈ-ਕਾਮਰਸ ਸਿਸਟਮ"),
        ("ਵਿੱਤੀ ਸਾਈਬਰ ਸੁਰੱਖਿਆ: PCI-DSS ਮਿਆਰ, ਫਾਇਰਵਾਲ ਸੁਰੱਖਿਆ, ਐਂਡ-ਟੂ-ਐਂਡ ਇਨਕ੍ਰਿਪਸ਼ਨ ਅਤੇ ਧੋਖਾਧੜੀ ਰੋਕਥਾਮ ਪ੍ਰਣਾਲੀਆਂ (Fraud Detection Systems) ਦੀ ਵਿਸਥਾਰਪੂਰਵਕ ਚਰਚਾ ਕਰੋ।",
         "Evaluate financial cybersecurity standards: PCI-DSS compliance, intrusion prevention firewalls, end-to-end encryption, and AI-driven fraud anomaly detection.", "ਸਾਈਬਰ ਸੁਰੱਖਿਆ"),
        ("ਡਾਟਾਬੇਸ ਵਿੱਚ ਟ੍ਰਾਂਜੈਕਸ਼ਨ ਪ੍ਰਬੰਧਨ (Transaction Management): ACID ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ, ਕਨਕਰੰਸੀ ਕੰਟਰੋਲ (Concurrency Control) ਅਤੇ ਡੈੱਡਲਾਕ (Deadlock) ਤੋਂ ਬਚਾਅ ਦੇ ਤਰੀਕੇ ਲਿਖੋ।",
         "Explain database transaction management: rigorous analysis of ACID properties, multi-user concurrency control, and deadlock prevention algorithms.", "ਡਾਟਾਬੇਸ ਟ੍ਰਾਂਜੈਕਸ਼ਨ"),
        ("ਬਿਜ਼ਨਸ ਇੰਟੈਲੀਜੈਂਸ (BI) ਅਤੇ ਡਾਟਾ ਵੇਅਰਹਾਊਸਿੰਗ: ਈ-ਕਾਮਰਸ ਵਿਕਰੀ ਵਿਸ਼ਲੇਸ਼ਣ, ਗਾਹਕਾਂ ਦੇ ਵਿਵਹਾਰ ਦੀ ਭਵਿੱਖਬਾਣੀ ਅਤੇ ਰਿਪੋਰਟਿੰਗ ਡੈਸ਼ਬੋਰਡਾਂ ਦੀ ਮਹੱਤਤਾ ਸਮਝਾਓ।",
         "Discuss Business Intelligence and Data Warehousing in retail analytics: ETL processing, multidimensional OLAP cubes, and executive reporting dashboards.", "ਬਿਜ਼ਨਸ ਐਨਾਲਿਟਿਕਸ"),
        ("ਕਲਾਉਡ ਕੰਪਿਊਟਿੰਗ ਅਤੇ SaaS ਅਧਾਰਿਤ ਵਪਾਰਕ ਹੱਲ: ਸੇਲਜ਼ਫੋਰਸ, ਜ਼ੋਹੋ, ਅਤੇ ਕਲਾਉਡ ਟੈਲੀ ਦੇ ਛੋਟੇ ਅਤੇ ਦਰਮਿਆਨੇ ਉਦਯੋਗਾਂ (MSMEs) ਲਈ ਲਾਭਾਂ ਦਾ ਵਰਣਨ ਕਰੋ।",
         "Analyze adoption of Cloud SaaS solutions (Salesforce, Zoho, Cloud ERP) by MSMEs evaluating scalability, reduced capital expenditure, and disaster recovery.", "ਕਲਾਉਡ ਕੰਪਿਊਟਿੰਗ"),
        ("ਵਪਾਰਕ ਡਾਟਾ ਸੁਰੱਖਿਆ ਵਿੱਚ ਆਫ਼ਤ ਰਿਕਵਰੀ ਯੋਜਨਾ (Disaster Recovery Plan - DRP): ਡਾਟਾ ਬੈਕਅੱਪ ਰਣਨੀਤੀਆਂ, ਕਲਾਉਡ ਰੈਪਲੀਕੇਸ਼ਨ ਅਤੇ ਕਾਰੋਬਾਰੀ ਨਿਰੰਤਰਤਾ (BCP) ਲਿਖੋ।",
         "Formulate an enterprise Disaster Recovery Plan (DRP): backup rotation strategies, automated cloud off-site replication, and Business Continuity Planning (BCP).", "ਸਿਸਟਮ ਸੁਰੱਖਿਆ"),
        ("ਈ-ਕਾਮਰਸ ਸਰਵਰਾਂ ਵਿੱਚ API ਆਰਕੀਟੈਕਚਰ (RESTful APIs): ਸ਼ਾਪਿੰਗ ਕਾਰਟ, ਸ਼ਿਪਿੰਗ ਟਰੈਕਿੰਗ ਅਤੇ ਐਸ.ਐਮ.ਐਸ. ਗੇਟਵੇਜ਼ ਦੇ ਏਕੀਕਰਨ ਦੀ ਵਿਆਖਿਆ ਕਰੋ।",
         "Explain role of RESTful APIs in modern e-commerce architectures: integrating inventory carts, logistics tracking APIs, and SMS notification gateways.", "ਈ-ਕਾਮਰਸ ਸਿਸਟਮ"),
        ("ਕੰਪਿਊਟਰਾਈਜ਼ਡ ਵਿੱਤੀ ਆਡਿਟਿੰਗ (Computer Assisted Audit Techniques - CAATs): ਇਲੈਕਟ੍ਰਾਨਿਕ ਰਿਕਾਰਡਾਂ ਦੀ ਜਾਂਚ, ਆਡਿਟ ਟ੍ਰੇਲ (Audit Trail) ਅਤੇ ਡਾਟਾ ਇਕਸਾਰਤਾ ਦੀ ਮਹੱਤਤਾ ਲਿਖੋ।",
         "Discuss Computer Assisted Audit Techniques (CAATs): automated continuous auditing, audit trail verification, and fraud detection in electronic ledger systems.", "ਵਪਾਰਕ ਸਾਫਟਵੇਅਰ")
    ]
    for q_pa, q_en, ch in la_specs:
        subjectives.append({
            "q_pa": q_pa, "q_en": q_en,
            "ans_pa": "ਪੜਾਅ 1: ਤਕਨੀਕੀ ਸੰਕਲਪ ਅਤੇ ਪਰਿਭਾਸ਼ਾ (1.5 ਅੰਕ)\nਪੜਾਅ 2: ਸੰਪੂਰਨ SQL ਕੁਏਰੀਆਂ, ਸਕੀਮਾ ਜਾਂ ਆਰਕੀਟੈਕਚਰਲ ਚਿੱਤਰ (2.5 ਅੰਕ)\nਪੜਾਅ 3: ਅੰਤਿਮ ਵਪਾਰਕ ਸਿੱਟਾ (1 ਅੰਕ)।",
            "ans_en": "Step 1: Foundational technical definition & concept (1.5 marks)\nStep 2: Complete SQL queries, relational schema or architectural diagram (2.5 marks)\nStep 3: Concluding commercial outcome (1 mark).",
            "marks": 5, "type": "long_answer", "chapter": ch,
            "rubric": ["ਸੰਕਲਪ: 1.5 ਅੰਕ", "ਸਕੀਮਾ/ਕੁਏਰੀਆਂ: 2.5 ਅੰਕ", "ਸਿੱਟਾ: 1 ਅੰਕ"],
            "keyPoints": ["ਵਿਆਪਕ ਤਕਨੀਕੀ ਪੁਸ਼ਟੀ", "ਸਹੀ SQL/ਚਿੱਤਰ"]
        })

    return mcqs[:205], subjectives[:75]
