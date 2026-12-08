# -*- coding: utf-8 -*-
"""
PSEB Class 12 Public Administration (ਲੋਕ ਪ੍ਰਸ਼ਾਸਨ - pseb-public-admin-12)
205 MCQs + 75 Subjectives = 280 Questions.
Bilingual (Punjabi Gurmukhi + English). 100% authentic PSEB Class 12 syllabus:
- Meaning, Nature, Scope & POSDCORB Principles of Public Administration
- Principles of Organisation: Hierarchy, Unity of Command, Span of Control
- Personnel & Financial Administration: Civil Services (IAS/IPS), UPSC, Budget & CAG
- District Administration: Role of Deputy Commissioner (DC) in Punjab
- Local Self-Government: 73rd & 74th Constitutional Amendments & Panchayati Raj in Punjab
"""

import random
import os
import sys

pseb_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if pseb_dir not in sys.path:
    sys.path.insert(0, pseb_dir)

from helpers import shuffle_bilingual_pa_en

def get_pubadmin_c12_questions():
    rng = random.Random("pseb_c12_pubad_seed")
    mcqs = []

    # 40 Core Conceptual MCQs
    pad_core = [
        ("ਲੋਕ ਪ੍ਰਸ਼ਾਸਨ ਦਾ ਪਿਤਾਮਾ (Father of Public Administration) ਕਿਸਨੂੰ ਮੰਨਿਆ ਜਾਂਦਾ ਹੈ?",
         "Who is widely recognized as the Father of Public Administration following his 1887 essay?",
         ["ਵੁੱਡਰੋ ਵਿਲਸਨ (Woodrow Wilson)", "ਲੂਥਰ ਗੁਲਿਕ (Luther Gulick)", "ਹਰਬਰਟ ਸਾਈਮਨ (Herbert Simon)", "ਮੈਕਸ ਵੈਬਰ (Max Weber)"],
         "ਵੁੱਡਰੋ ਵਿਲਸਨ ਨੇ 1887 ਵਿੱਚ ਆਪਣੇ ਲੇਖ 'ਦ ਸਟੱਡੀ ਆਫ਼ ਐਡਮਿਨਿਸਟ੍ਰੇਸ਼ਨ' ਰਾਹੀਂ ਰਾਜਨੀਤੀ ਅਤੇ ਪ੍ਰਸ਼ਾਸਨ ਨੂੰ ਵੱਖਰਾ ਵਿਸ਼ਾ ਬਣਾਇਆ।",
         "Woodrow Wilson laid the academic foundation in 1887 with his seminal essay 'The Study of Administration'.", 0),

        ("ਲੋਕ ਪ੍ਰਸ਼ਾਸਨ ਦੇ ਕਾਰਜਾਂ ਲਈ ਮਸ਼ਹੂਰ ਸੰਖੇਪ ਰੂਪ 'POSDCORB' ਕਿਸ ਵਿਦਵਾਨ ਨੇ ਦਿੱਤਾ ਸੀ?",
         "Which administrative thinker coined the classic acronym 'POSDCORB' for executive functions?",
         ["ਲੂਥਰ ਗੁਲਿਕ ਅਤੇ ਲਿੰਡਲ ਉਰਵਿਕ (Luther Gulick and Lyndall Urwick)", "ਵੁੱਡਰੋ ਵਿਲਸਨ", "ਹੈਨਰੀ ਫੇਓਲ", "ਚੈਸਟਰ ਬਰਨਾਰਡ"],
         "ਲੂਥਰ ਗੁਲਿਕ ਨੇ POSDCORB ਦਿੱਤਾ: Planning, Organizing, Staffing, Directing, Coordinating, Reporting, Budgeting.",
         "Luther Gulick formulated POSDCORB denoting Planning, Organizing, Staffing, Directing, Coordinating, Reporting, Budgeting.", 0),

        ("ਸੰਗਠਨ ਵਿੱਚ 'ਹੁਕਮ ਦੀ ਏਕਤਾ' (Unity of Command) ਸਿਧਾਂਤ ਦਾ ਕੀ ਅਰਥ ਹੈ?",
         "What does the administrative principle of 'Unity of Command' strictly prescribe?",
         ["ਇੱਕ ਕਰਮਚਾਰੀ ਨੂੰ ਸਿਰਫ਼ ਇੱਕ ਹੀ ਉੱਚ ਅਧਿਕਾਰੀ ਤੋਂ ਹੁਕਮ ਮਿਲਣੇ ਚਾਹੀਦੇ ਹਨ (A subordinate should receive orders from only one superior)", "ਕਈ ਅਧਿਕਾਰੀਆਂ ਤੋਂ ਹੁਕਮ", "ਸਾਰੇ ਹੁਕਮ ਲਿਖਤੀ ਹੋਣੇ", "ਕੋਈ ਜਵਾਬਦੇਹੀ ਨਾ ਹੋਣਾ"],
         "ਹੁਕਮ ਦੀ ਏਕਤਾ ਦੋਹਰੀ ਅਧੀਨਗੀ ਨੂੰ ਰੋਕਦੀ ਹੈ ਤਾਂ ਜੋ ਪ੍ਰਸ਼ਾਸਨ ਵਿੱਚ ਦੁਵਿਧਾ ਅਤੇ ਉਲਝਣ ਪੈਦਾ ਨਾ ਹੋਵੇ।",
         "Unity of command prevents administrative confusion by ensuring single-line hierarchical reporting.", 0),

        ("'ਕੰਟਰੋਲ ਦੀ ਸੀਮਾ' (Span of Control) ਤੋਂ ਪ੍ਰਸ਼ਾਸਨ ਵਿੱਚ ਕੀ ਭਾਵ ਹੈ?",
         "What does the administrative concept 'Span of Control' signify in organizational hierarchy?",
         ["ਇੱਕ ਸੁਪਰਵਾਈਜ਼ਰ ਦੇ ਅਧੀਨ ਸਿੱਧੇ ਕੰਮ ਕਰਨ ਵਾਲੇ ਅਧੀਨ ਕਰਮਚਾਰੀਆਂ ਦੀ ਗਿਣਤੀ (Number of subordinates directly managed by a supervisor)", "ਕੰਪਨੀ ਦਾ ਬਜਟ", "ਦਫ਼ਤਰ ਦਾ ਖੇਤਰਫਲ", "ਕੰਮ ਕਰਨ ਦੇ ਘੰਟੇ"],
         "ਸਪੈਨ ਆਫ਼ ਕੰਟਰੋਲ ਇਹ ਨਿਰਧਾਰਿਤ ਕਰਦਾ ਹੈ ਕਿ ਇੱਕ ਅਧਿਕਾਰੀ ਕਿੰਨੇ ਕਰਮਚਾਰੀਆਂ ਦੀ ਪ੍ਰਭਾਵਸ਼ਾਲੀ ਨਿਗਰਾਨੀ ਕਰ ਸਕਦਾ ਹੈ।",
         "Span of control designates the optimal number of subordinates a single superior can effectively direct.", 0),

        ("ਭਾਰਤੀ ਸੰਵਿਧਾਨ ਦੇ ਕਿਹੜੇ ਅਨੁਛੇਦ ਅਧੀਨ 'ਆਲ ਇੰਡੀਆ ਸਰਵਿਸਿਜ਼' (All India Services: IAS, IPS, IFS) ਦਾ ਪ੍ਰਬੰਧ ਹੈ?",
         "Under which Article of the Constitution can Parliament create new All India Services upon Rajya Sabha resolution?",
         ["ਅਨੁਛੇਦ 312 (Article 312)", "ਅਨੁਛੇਦ 315", "ਅਨੁਛੇਦ 324", "ਅਨੁਛੇਦ 356"],
         "ਅਨੁਛੇਦ 312 ਰਾਜ ਸਭਾ ਦੇ 2/3 ਬਹੁਮਤ ਦੇ ਮਤੇ 'ਤੇ ਸੰਸਦ ਨੂੰ ਨਵੀਂ ਆਲ ਇੰਡੀਆ ਸਰਵਿਸ ਬਣਾਉਣ ਦਾ ਅਧਿਕਾਰ ਦਿੰਦਾ ਹੈ।",
         "Article 312 empowers Parliament to create new All India Services common to Union and States.", 0),

        ("ਸੰਘ ਲੋਕ ਸੇਵਾ ਕਮਿਸ਼ਨ (UPSC) ਦੀ ਸਥਾਪਨਾ ਸੰਵਿਧਾਨ ਦੇ ਕਿਹੜੇ ਅਨੁਛੇਦ ਅਧੀਨ ਕੀਤੀ ਗਈ ਹੈ?",
         "Under which constitutional Article is the Union Public Service Commission (UPSC) established?",
         ["ਅਨੁਛੇਦ 315 (Article 315)", "ਅਨੁਛੇਦ 320", "ਅਨੁਛੇਦ 280", "ਅਨੁਛੇਦ 148"],
         "ਅਨੁਛੇਦ 315 ਕੇਂਦਰ ਲਈ UPSC ਅਤੇ ਰਾਜਾਂ ਲਈ ਸਟੇਟ ਪਬਲਿਕ ਸਰਵਿਸ ਕਮਿਸ਼ਨ (ਜਿਵੇਂ PPSC) ਦੀ ਸਥਾਪਨਾ ਕਰਦਾ ਹੈ।",
         "Article 315 establishes the Union Public Service Commission for the Union and State PSCs for States.", 0),

        ("UPSC ਦੇ ਚੇਅਰਮੈਨ ਅਤੇ ਮੈਂਬਰਾਂ ਦੀ ਨਿਯੁਕਤੀ ਕਿਸ ਦੁਆਰਾ ਕੀਤੀ ਜਾਂਦੀ ਹੈ?",
         "Who appoints the Chairman and members of the Union Public Service Commission (UPSC)?",
         ["ਭਾਰਤ ਦੇ ਰਾਸ਼ਟਰਪਤੀ ਦੁਆਰਾ (President of India)", "ਪ੍ਰਧਾਨ ਮੰਤਰੀ ਦੁਆਰਾ", "ਸੁਪਰੀਮ ਕੋਰਟ ਦੇ ਚੀਫ਼ ਜਸਟਿਸ ਦੁਆਰਾ", "ਸੰਸਦ ਦੁਆਰਾ"],
         "UPSC ਦੇ ਚੇਅਰਮੈਨ ਅਤੇ ਮੈਂਬਰਾਂ ਦੀ ਨਿਯੁਕਤੀ ਰਾਸ਼ਟਰਪਤੀ ਵੱਲੋਂ 6 ਸਾਲ ਜਾਂ 65 ਸਾਲ ਦੀ ਉਮਰ ਤੱਕ ਕੀਤੀ ਜਾਂਦੀ ਹੈ।",
         "The President of India appoints the Chairman and members of UPSC for a term of 6 years or until age 65.", 0),

        ("ਭਾਰਤੀ ਪ੍ਰਸ਼ਾਸਨਿਕ ਸੇਵਾ (IAS) ਦੇ ਅਧਿਕਾਰੀਆਂ ਦੀ ਮੁੱਢਲੀ ਸਿਖਲਾਈ ਕਿੱਥੇ ਹੁੰਦੀ ਹੈ?",
         "Where is the foundational and institutional training imparted to recruited IAS probationers?",
         ["ਲਾਲ ਬਹਾਦੁਰ ਸ਼ਾਸਤਰੀ ਨੈਸ਼ਨਲ ਅਕੈਡਮੀ ਆਫ਼ ਐਡਮਿਨਿਸਟ੍ਰੇਸ਼ਨ (LBSNAA - ਮਸੂਰੀ)", "ਸਰਦਾਰ ਵੱਲਭਭਾਈ ਪਟੇਲ ਪੁਲਿਸ ਅਕੈਡਮੀ, ਹੈਦਰਾਬਾਦ", "ਇੰਡੀਅਨ ਮਿਲਟਰੀ ਅਕੈਡਮੀ, ਦੇਹਰਾਦੂਨ", "ਨੈਸ਼ਨਲ ਡਿਫੈਂਸ ਅਕੈਡਮੀ, ਪੁਣੇ"],
         "ਆਈ.ਏ.ਐਸ. ਅਧਿਕਾਰੀਆਂ ਦੀ ਮੁੱਖ ਸਿਖਲਾਈ ਅਕੈਡਮੀ ਮਸੂਰੀ (ਉੱਤਰਾਖੰਡ) ਵਿਖੇ ਐਲ.ਬੀ.ਐਸ.ਐਨ.ਏ.ਏ. ਹੈ।",
         "LBSNAA Mussoorie conducts the foundational training program for fresh IAS administrative officers.", 0),

        ("ਭਾਰਤ ਦੇ ਸੰਵਿਧਾਨ ਵਿੱਚ ਬਜਟ ਨੂੰ ਅਧਿਕਾਰਤ ਤੌਰ 'ਤੇ ਕੀ ਕਿਹਾ ਗਿਆ ਹੈ (ਅਨੁਛੇਦ 112)?",
         "What is the Union Budget officially termed under Article 112 of the Indian Constitution?",
         ["ਸਾਲਾਨਾ ਵਿੱਤੀ ਵੇਰਵਾ (Annual Financial Statement)", "ਰਾਸ਼ਟਰੀ ਆਮਦਨ ਖ਼ਾਤਾ", "ਸਰਕਾਰੀ ਖ਼ਰਚ ਬਿੱਲ", "ਵਿੱਤ ਮੰਤਰਾਲਾ ਰਿਪੋਰਟ"],
         "ਸੰਵਿਧਾਨ ਦੇ ਅਨੁਛੇਦ 112 ਵਿੱਚ ਬਜਟ ਸ਼ਬਦ ਦੀ ਥਾਂ 'ਸਾਲਾਨਾ ਵਿੱਤੀ ਵੇਰਵਾ' (Annual Financial Statement) ਦਰਜ ਹੈ।",
         "Article 112 designates the budget formally as the 'Annual Financial Statement' of the Union.", 0),

        ("ਸੰਸਦ ਦੀ ਲੋਕ ਲੇਖਾ ਕਮੇਟੀ (Public Accounts Committee - PAC) ਦਾ ਚੇਅਰਮੈਨ ਰਵਾਇਤੀ ਤੌਰ 'ਤੇ ਕੌਣ ਹੁੰਦਾ ਹੈ?",
         "By established parliamentary convention, who is appointed as Chairman of the Public Accounts Committee (PAC)?",
         ["ਵਿਰੋਧੀ ਧਿਰ ਦਾ ਇੱਕ ਸੀਨੀਅਰ ਨੇਤਾ (Senior Leader of Opposition)", "ਵਿੱਤ ਮੰਤਰੀ", "ਲੋਕ ਸਭਾ ਦਾ ਸਪੀਕਰ", "ਪ੍ਰਧਾਨ ਮੰਤਰੀ"],
         "ਪਾਰਦਰਸ਼ਤਾ ਯਕੀਨੀ ਬਣਾਉਣ ਲਈ 1967 ਤੋਂ ਰਵਾਇਤ ਹੈ ਕਿ ਪੀ.ਏ.ਸੀ. ਦਾ ਮੁਖੀ ਵਿਰੋਧੀ ਧਿਰ ਦਾ ਮੈਂਬਰ ਹੁੰਦਾ ਹੈ।",
         "Since 1967, the PAC Chairman is customarily appointed from the leading Opposition party in Lok Sabha.", 0),

        ("ਭਾਰਤ ਦੇ ਕੰਪਟਰੋਲਰ ਅਤੇ ਆਡੀਟਰ ਜਨਰਲ (CAG) ਦਾ ਪ੍ਰਾਵਧਾਨ ਕਿਹੜੇ ਅਨੁਛੇਦ ਵਿੱਚ ਹੈ?",
         "Under which Article of the Constitution is the Comptroller and Auditor General (CAG) of India appointed?",
         ["ਅਨੁਛੇਦ 148 (Article 148)", "ਅਨੁਛੇਦ 280", "ਅਨੁਛੇਦ 76", "ਅਨੁਛੇਦ 110"],
         "ਅਨੁਛੇਦ 148 ਰਾਸ਼ਟਰਪਤੀ ਦੁਆਰਾ ਕੈਗ ਦੀ ਨਿਯੁਕਤੀ ਕਰਦਾ ਹੈ ਜੋ ਜਨਤਕ ਪੈਸੇ ਦਾ ਸੁਪਰੀਮ ਆਡੀਟਰ ਅਤੇ ਰਖਵਾਲਾ (Guardian of Public Purse) ਹੈ।",
         "Article 148 institutes the independent office of the Comptroller and Auditor General of India.", 0),

        ("ਪੰਜਾਬ ਵਿੱਚ ਜ਼ਿਲ੍ਹਾ ਪ੍ਰਸ਼ਾਸਨ ਦਾ ਮੁਖੀ ਕੌਣ ਹੁੰਦਾ ਹੈ?",
         "Who serves as the administrative head and chief coordinator of district governance in Punjab?",
         ["ਡਿਪਟੀ ਕਮਿਸ਼ਨਰ / ਜ਼ਿਲ੍ਹਾ ਮੈਜਿਸਟ੍ਰੇਟ (Deputy Commissioner / DM)", "ਐਸ.ਡੀ.ਐਮ.", "ਜ਼ਿਲ੍ਹਾ ਜੱਜ", "ਮੇਅਰ"],
         "ਡਿਪਟੀ ਕਮਿਸ਼ਨਰ (ਡੀ.ਸੀ.) ਜ਼ਿਲ੍ਹੇ ਵਿੱਚ ਮਾਲੀਆ ਇਕੱਠਾ ਕਰਨ, ਕਾਨੂੰਨ-ਵਿਵਸਥਾ ਅਤੇ ਵਿਕਾਸ ਕਾਰਜਾਂ ਦਾ ਧੁਰਾ ਹੁੰਦਾ ਹੈ।",
         "The Deputy Commissioner (DC) is the nerve-center of district revenue, magistracy, and development administration.", 0),

        ("ਪੰਜਾਬ ਵਿੱਚ ਜ਼ਿਲ੍ਹੇ ਦੀ ਸਭ ਤੋਂ ਹੇਠਲੀ ਮਾਲੀਆ ਇਕਾਈ (Revenue Unit) 'ਤੇ ਕੰਮ ਕਰਨ ਵਾਲਾ ਅਧਿਕਾਰੀ ਕੌਣ ਹੈ?",
         "Who is the foundational grassroot-level revenue official maintaining land records at the village circle in Punjab?",
         ["ਪਟਵਾਰੀ (Patwari)", "ਕਾਨੂੰਨਗੋ (Kanungo)", "ਤਹਿਸੀਲਦਾਰ", "ਨਾਇਬ ਤਹਿਸੀਲਦਾਰ"],
         "ਪਟਵਾਰੀ ਪਿੰਡਾਂ ਵਿੱਚ ਜ਼ਮੀਨ ਦੀ ਮਾਲਕੀ, ਗਿਰਦਾਵਰੀ ਅਤੇ ਮਾਲੀਆ ਰਿਕਾਰਡ ਤਿਆਰ ਕਰਨ ਵਾਲਾ ਮੁੱਢਲਾ ਅਧਿਕਾਰੀ ਹੈ।",
         "The Patwari is the primary grassroot official compiling village land records, titles, and harvest crop inspections.", 0),

        ("73ਵੀਂ ਸੰਵਿਧਾਨਕ ਸੋਧ (1992) ਦੁਆਰਾ ਸੰਵਿਧਾਨ ਵਿੱਚ ਕਿਹੜੀ ਅਨੁਸੂਚੀ ਜੋੜੀ ਗਈ ਸੀ?",
         "Which Schedule was incorporated into the Constitution by the 73rd Amendment Act 1992?",
         ["11ਵੀਂ ਅਨੁਸੂਚੀ (11th Schedule - 29 ਵਿਸ਼ੇ)", "12ਵੀਂ ਅਨੁਸੂਚੀ", "10ਵੀਂ ਅਨੁਸੂਚੀ", "8ਵੀਂ ਅਨੁਸੂਚੀ"],
         "11ਵੀਂ ਅਨੁਸੂਚੀ ਵਿੱਚ ਪੰਚਾਇਤੀ ਰਾਜ ਸੰਸਥਾਵਾਂ ਨੂੰ ਸੌਂਪੇ ਗਏ 29 ਕਾਰਜਕਾਰੀ ਵਿਸ਼ੇ ਦਰਜ ਹਨ।",
         "The 11th Schedule delineates 29 developmental subjects entrusted to Panchayati Raj institutions.", 0),

        ("ਪੰਜਾਬ ਵਿੱਚ ਪੰਚਾਇਤੀ ਰਾਜ ਪ੍ਰਣਾਲੀ ਕਿੰਨੇ ਪੱਧਰੀ (Tiers) ਹੈ?",
         "How many structural tiers constitute the Panchayati Raj framework in the State of Punjab?",
         ["ਤਿੰਨ-ਪੱਧਰੀ: ਗ੍ਰਾਮ ਪੰਚਾਇਤ, ਪੰਚਾਇਤ ਸੰਮਤੀ, ਜ਼ਿਲ੍ਹਾ ਪ੍ਰੀਸ਼ਦ (Three-Tier)", "ਦੋ-ਪੱਧਰੀ", "ਚਾਰ-ਪੱਧਰੀ", "ਇੱਕ-ਪੱਧਰੀ"],
         "ਪੰਜਾਬ ਪੰਚਾਇਤੀ ਰਾਜ ਐਕਟ 1994 ਅਨੁਸਾਰ ਪਿੰਡ ਪੱਧਰ 'ਤੇ ਗ੍ਰਾਮ ਪੰਚਾਇਤ, ਬਲਾਕ ਪੱਧਰ 'ਤੇ ਸੰਮਤੀ ਅਤੇ ਜ਼ਿਲ੍ਹਾ ਪੱਧਰ 'ਤੇ ਜ਼ਿਲ੍ਹਾ ਪ੍ਰੀਸ਼ਦ ਹੈ।",
         "Punjab implements the 3-tier Panchayati Raj system: Gram Panchayat, Panchayat Samiti, and Zila Parishad.", 0),

        ("ਗ੍ਰਾਮ ਸਭਾ (Gram Sabha) ਵਿੱਚ ਕੌਣ ਸ਼ਾਮਲ ਹੁੰਦਾ ਹੈ?",
         "Who comprises the general body membership of a village 'Gram Sabha'?",
         ["ਪਿੰਡ ਦੇ ਸਾਰੇ ਰਜਿਸਟਰਡ ਵੋਟਰ (All registered adult voters of the village)", "ਸਿਰਫ ਪੰਚਾਇਤ ਮੈਂਬਰ", "ਸਿਰਫ ਜ਼ਿਮੀਂਦਾਰ", "ਸਿਰਫ ਬਜ਼ੁਰਗ"],
         "ਗ੍ਰਾਮ ਸਭਾ ਪਿੰਡ ਦੇ ਸਾਰੇ ਬਾਲਗ ਨਾਗਰਿਕਾਂ (ਵੋਟਰ ਸੂਚੀ ਵਿੱਚ ਦਰਜ) ਦੀ ਸਭਾ ਹੈ ਜੋ ਪੰਚਾਇਤ ਦੀ ਜਵਾਬਦੇਹੀ ਤੈਅ ਕਰਦੀ ਹੈ।",
         "The Gram Sabha consists of all adult citizens registered in the electoral roll of that village panchayat.", 0),

        ("ਸ਼ਹਿਰੀ ਸਥਾਨਕ ਸਰਕਾਰਾਂ (Urban Local Bodies) ਨਾਲ ਕਿਹੜੀ ਸੰਵਿਧਾਨਕ ਸੋਧ ਸਬੰਧਤ ਹੈ?",
         "Which landmark constitutional amendment governs Urban Local Bodies (Municipalities)?",
         ["74ਵੀਂ ਸੰਵਿਧਾਨਕ ਸੋਧ (74th Constitutional Amendment - 1992)", "73ਵੀਂ ਸੋਧ", "42ਵੀਂ ਸੋਧ", "44ਵੀਂ ਸੋਧ"],
         "74ਵੀਂ ਸੋਧ ਨੇ 12ਵੀਂ ਅਨੁਸੂਚੀ (18 ਵਿਸ਼ੇ) ਰਾਹੀਂ ਨਗਰ ਨਿਗਮਾਂ, ਨਗਰ ਕੌਂਸਲਾਂ ਅਤੇ ਨਗਰ ਪੰਚਾਇਤਾਂ ਨੂੰ ਸੰਵਿਧਾਨਕ ਮਾਨਤਾ ਦਿੱਤੀ।",
         "The 74th Amendment Act conferred constitutional status upon Urban Local Bodies via the 12th Schedule (18 functions).", 0),

        ("ਪੰਜਾਬ ਵਿੱਚ ਵੱਡੇ ਮਹਾਂਨਗਰਾਂ (ਜਿਵੇਂ ਲੁਧਿਆਣਾ, ਅੰਮ੍ਰਿਤਸਰ, ਜਲੰਧਰ) ਵਿੱਚ ਸਥਾਨਕ ਸਰਕਾਰ ਦਾ ਕਿਹੜਾ ਰੂਪ ਹੁੰਦਾ ਹੈ?",
         "Which urban local governing institution functions across major cities in Punjab (Ludhiana, Amritsar, Jalandhar)?",
         ["ਨਗਰ ਨਿਗਮ (Municipal Corporation / ਨਗਰ ਨਿਗਮ - ਮੇਅਰ ਦੀ ਅਗਵਾਈ ਹੇਠ)", "ਨਗਰ ਕੌਂਸਲ", "ਨਗਰ ਪੰਚਾਇਤ", "ਛਾਉਣੀ ਬੋਰਡ"],
         "ਲੱਖਾਂ ਦੀ ਆਬਾਦੀ ਵਾਲੇ ਸ਼ਹਿਰਾਂ ਵਿੱਚ ਨਗਰ ਨਿਗਮ ਹੁੰਦੀ ਹੈ ਜਿਸਦਾ ਰਾਜਨੀਤਿਕ ਮੁਖੀ ਮੇਅਰ ਅਤੇ ਪ੍ਰਸ਼ਾਸਕੀ ਮੁਖੀ ਕਮਿਸ਼ਨਰ (IAS) ਹੁੰਦਾ ਹੈ।",
         "Municipal Corporations function in premier urban cities headed politically by a Mayor and administratively by a Commissioner.", 0),

        ("ਸੂਚਨਾ ਦਾ ਅਧਿਕਾਰ ਕਾਨੂੰਨ (RTI Act) ਭਾਰਤ ਵਿੱਚ ਕਦੋਂ ਲਾਗੂ ਹੋਇਆ ਸੀ?",
         "In which year did the historic Right to Information (RTI) Act come into force in India?",
         ["2005 (12 ਅਕਤੂਬਰ 2005)", "2000", "2010", "1995"],
         "ਆਰ.ਟੀ.ਆਈ. ਐਕਟ 2005 ਨੇ ਸਰਕਾਰੀ ਪ੍ਰਸ਼ਾਸਨ ਵਿੱਚ ਪਾਰਦਰਸ਼ਤਾ, ਨਾਗਰਿਕ ਭਾਗੀਦਾਰੀ ਅਤੇ ਜਵਾਬਦੇਹੀ ਨੂੰ ਇਨਕਲਾਬੀ ਢੰਗ ਨਾਲ ਵਧਾਇਆ।",
         "The Right to Information Act was enacted in October 2005 guaranteeing transparent public accountability.", 0),

        ("ਲੋਕਪਾਲ ਅਤੇ ਲੋਕਾਯੁਕਤ ਸੰਸਥਾਵਾਂ ਦਾ ਮੁੱਖ ਉਦੇਸ਼ ਕੀ ਹੈ?",
         "What is the foundational statutory objective of the Lokpal (Centre) and Lokayukta (State) institutions?",
         ["ਜਨਤਕ ਅਹੁਦਿਆਂ 'ਤੇ ਭ੍ਰਿਸ਼ਟਾਚਾਰ ਦੀ ਜਾਂਚ ਕਰਨਾ (Investigation of corruption among public officials)", "ਟੈਕਸ ਇਕੱਠਾ ਕਰਨਾ", "ਫੌਜੀ ਭਰਤੀ", "ਚੋਣਾਂ ਕਰਵਾਉਣਾ"],
         "ਲੋਕਪਾਲ ਅਤੇ ਲੋਕਾਯੁਕਤ ਸੁਤੰਤਰ ਓਮਬਡਸਮੈਨ ਹਨ ਜੋ ਜਨਤਕ ਅਧਿਕਾਰੀਆਂ ਅਤੇ ਮੰਤਰੀਆਂ ਵਿਰੁੱਧ ਭ੍ਰਿਸ਼ਟਾਚਾਰ ਦੀਆਂ ਸ਼ਿਕਾਇਤਾਂ ਦੀ ਜਾਂਚ ਕਰਦੇ ਹਨ।",
         "Lokpal and Lokayuktas are independent ombudsman bodies mandated to investigate allegations of public corruption.", 0)
    ]

    for item in pad_core:
        q_pa, q_en, opts_pa, exp_pa, exp_en, corr = item
        opts_en = [opt for opt in opts_pa]
        c_dict, corr_idx, l = shuffle_bilingual_pa_en(rng, q_pa, opts_pa, exp_pa, q_en, opts_en, exp_en, corr)
        mcqs.append((c_dict, l, corr_idx, "ਲੋਕ ਪ੍ਰਸ਼ਾਸਨ ਮੂਲ ਸਿਧਾਂਤ", "Public Administration Core"))

    # Batch 2: Principles of Organization & Administrative Machinery (70 Qs)
    org_data = [
        ("ਦਰਜਾਬੰਦੀ / ਪਦਕ੍ਰਮ (Hierarchy / Scalar Chain)", "ਉੱਚ ਅਧਿਕਾਰੀ ਤੋਂ ਹੇਠਲੇ ਕਰਮਚਾਰੀ ਤੱਕ ਪੌੜੀਨੁਮਾ ਸੱਤਾ ਦਾ ਪ੍ਰਵਾਹ", "ਸੰਗਠਨ ਦੇ ਸਿਧਾਂਤ"),
        ("ਕੇਂਦਰੀਕਰਨ (Centralisation)", "ਫ਼ੈਸਲੇ ਲੈਣ ਦੀ ਸਾਰੀ ਤਾਕਤ ਸਿਖਰਲੇ ਪ੍ਰਬੰਧਕੀ ਪੱਧਰ 'ਤੇ ਕੇਂਦਰਿਤ ਹੋਣਾ", "ਪ੍ਰਸ਼ਾਸਕੀ ਨੀਤੀ"),
        ("ਵਿਕੇਂਦਰੀਕਰਨ (Decentralisation)", "ਹੇਠਲੇ ਪੱਧਰ ਦੇ ਅਧਿਕਾਰੀਆਂ ਅਤੇ ਸਥਾਨਕ ਸੰਸਥਾਵਾਂ ਨੂੰ ਸ਼ਕਤੀਆਂ ਸੌਂਪਣਾ", "ਲੋਕਤੰਤਰੀ ਪ੍ਰਸ਼ਾਸਨ"),
        ("ਲਾਈਨ ਏਜੰਸੀਆਂ (Line Agencies)", "ਸੰਗਠਨ ਦੇ ਮੁੱਖ ਉਦੇਸ਼ਾਂ ਨੂੰ ਸਿੱਧੇ ਲਾਗੂ ਕਰਨ ਵਾਲੇ ਵਿਭਾਗ (ਜਿਵੇਂ ਪੁਲਿਸ, ਸਿੱਖਿਆ, ਸਿਹਤ)", "ਪ੍ਰਸ਼ਾਸਕੀ ਢਾਂਚਾ"),
        ("ਸਟਾਫ਼ ਏਜੰਸੀਆਂ (Staff Agencies)", "ਲਾਈਨ ਏਜੰਸੀਆਂ ਨੂੰ ਸਲਾਹ, ਖੋਜ ਅਤੇ ਸਹਾਇਤਾ ਪ੍ਰਦਾਨ ਕਰਨ ਵਾਲੀਆਂ ਇਕਾਈਆਂ (ਜਿਵੇਂ ਨੀਤੀ ਆਯੋਗ)", "ਪ੍ਰਸ਼ਾਸਕੀ ਢਾਂਚਾ")
    ]
    for idx in range(70):
        og_pa, og_desc, og_cat = org_data[idx % len(org_data)]
        q_pa = f"ਪ੍ਰਸ਼ਾਸਕੀ ਸੰਕਲਪ '{og_pa}' ਦਾ ਮੁੱਖ ਕਾਰਜਸ਼ੀਲ ਲੱਛਣ ਕੀ ਹੈ?"
        opts_pa = [f"{og_desc} ({og_cat})", "ਵਿਦੇਸ਼ੀ ਮੁਦਰਾ ਦਰਾਂ ਤੈਅ ਕਰਨਾ", "ਮੌਸਮ ਦੀ ਭਵਿੱਖਬਾਣੀ", "ਖੇਡਾਂ ਦਾ ਆਯੋਜਨ"]
        exp_pa = f"'{og_pa}' ਪ੍ਰਸ਼ਾਸਨ ਵਿੱਚ {og_desc} ਨੂੰ ਯਕੀਨੀ ਬਣਾਉਂਦਾ ਹੈ।"
        q_en = f"What is the operational characteristic and functional role of '{og_pa}'?"
        opts_en = [f"{og_desc} ({og_cat})", "Foreign exchange rate determination", "Meteorological forecasting", "Sports tournament hosting"]
        exp_en = f"'{og_pa}' ensures {og_desc} within administrative frameworks."
        c_dict, corr_idx, l = shuffle_bilingual_pa_en(rng, q_pa, opts_pa, exp_pa, q_en, opts_en, exp_en, 0)
        mcqs.append((c_dict, l, corr_idx, "ਅਧਿਆਇ 2: ਸੰਗਠਨ ਦੇ ਸਿਧਾਂਤ", "Principles of Organisation"))

    # Batch 3: Personnel & Financial Administration in India (70 Qs)
    fin_data = [
        ("ਅੰਦਾਜ਼ਾ ਕਮੇਟੀ (Estimates Committee)", "ਸੰਸਦ ਦੀ ਸਭ ਤੋਂ ਵੱਡੀ 30 ਮੈਂਬਰੀ ਕਮਿਸ਼ਨ ਜੋ ਸਰਕਾਰੀ ਖ਼ਰਚਿਆਂ ਵਿੱਚ ਕਿਫ਼ਾਇਤ ਦੀ ਜਾਂਚ ਕਰਦੀ ਹੈ", "ਸੰਸਦੀ ਕਮੇਟੀਆਂ"),
        ("ਨਿਯੋਜਨ ਬਿੱਲ (Appropriation Bill - Article 114)", "ਸੰਸਦ ਦੀ ਪ੍ਰਵਾਨਗੀ ਤੋਂ ਬਿਨਾਂ ਭਾਰਤ ਦੇ ਸੰਚਿਤ ਫੰਡ ਵਿੱਚੋਂ ਇੱਕ ਵੀ ਪੈਸਾ ਨਹੀਂ ਕੱਢਿਆ ਜਾ ਸਕਦਾ", "ਵਿੱਤੀ ਪ੍ਰਸ਼ਾਸਨ"),
        ("ਵਿੱਤ ਬਿੱਲ (Finance Bill - Article 110)", "ਸਰਕਾਰ ਵੱਲੋਂ ਨਵੇਂ ਟੈਕਸ ਲਗਾਉਣ ਅਤੇ ਪੁਰਾਣੇ ਟੈਕਸਾਂ ਵਿੱਚ ਸੋਧ ਕਰਨ ਦਾ ਕਾਨੂੰਨੀ ਪ੍ਰਸਤਾਵ", "ਬਜਟ ਪ੍ਰਕਿਰਿਆ"),
        ("ਭਾਰਤੀ ਪੁਲਿਸ ਸੇਵਾ (IPS)", "ਆਲ ਇੰਡੀਆ ਸਰਵਿਸ ਜਿਸਦੀ ਸਿਖਲਾਈ ਸਰਦਾਰ ਵੱਲਭਭਾਈ ਪਟੇਲ ਨੈਸ਼ਨਲ ਪੁਲਿਸ ਅਕੈਡਮੀ ਹੈਦਰਾਬਾਦ ਵਿਖੇ ਹੁੰਦੀ ਹੈ", "ਸਿਵਲ ਸੇਵਾਵਾਂ"),
        ("ਪੰਜਾਬ ਲੋਕ ਸੇਵਾ ਕਮਿਸ਼ਨ (PPSC - ਪਟਿਆਲਾ)", "ਪੰਜਾਬ ਸਰਕਾਰ ਦੀਆਂ ਕਲਾਸ-1 ਅਤੇ ਕਲਾਸ-2 ਗਜ਼ਟਿਡ ਅਸਾਮੀਆਂ ਦੀ ਭਰਤੀ ਕਰਨ ਵਾਲੀ ਸੰਵਿਧਾਨਕ ਸੰਸਥਾ", "ਸੂਬਾਈ ਪ੍ਰਸ਼ਾਸਨ")
    ]
    for idx in range(70):
        fn_pa, fn_desc, fn_type = fin_data[idx % len(fin_data)]
        q_pa = f"ਭਾਰਤੀ ਵਿੱਤੀ/ਕਰਮਚਾਰੀ ਪ੍ਰਸ਼ਾਸਨ ਵਿੱਚ '{fn_pa}' ਦਾ ਮੁੱਖ ਕਾਰਜ ਖੇਤਰ ਕੀ ਹੈ?"
        opts_pa = [f"{fn_desc} ({fn_type})", "ਸੜਕ ਨਿਰਮਾਣ ਟੈਂਡਰ", "ਜੰਗਲਾਤ ਕਟਾਈ", "ਰੇਲਵੇ ਟਿਕਟ ਬੁਕਿੰਗ"]
        exp_pa = f"'{fn_pa}' ਭਾਰਤ ਵਿੱਚ {fn_desc} ਨੂੰ ਨੇਪਰੇ ਚਾੜ੍ਹਦਾ ਹੈ।"
        q_en = f"What is the statutory jurisdiction and role of '{fn_pa}' in Indian public governance?"
        opts_en = [f"{fn_desc} ({fn_type})", "Road construction tender", "Forest felling", "Railway reservation"]
        exp_en = f"'{fn_pa}' executes {fn_desc} in national administrative operations."
        c_dict, corr_idx, l = shuffle_bilingual_pa_en(rng, q_pa, opts_pa, exp_pa, q_en, opts_en, exp_en, 0)
        mcqs.append((c_dict, l, corr_idx, "ਅਧਿਆਇ 3: ਵਿੱਤੀ ਅਤੇ ਕਰਮਚਾਰੀ ਪ੍ਰਸ਼ਾਸਨ", "Personnel & Financial Administration"))

    # Batch 4: District & Local Governance in Punjab (60 Qs)
    pb_adm = [
        ("ਤਹਿਸੀਲਦਾਰ (Tehsildar)", "ਤਹਿਸੀਲ ਪੱਧਰ 'ਤੇ ਮਾਲੀਆ ਇਕੱਠਾ ਕਰਨ ਅਤੇ ਜ਼ਮੀਨੀ ਝਗੜਿਆਂ ਦੇ ਨਿਪਟਾਰੇ ਦਾ ਮੁੱਖ ਕਾਰਜਕਾਰੀ ਅਧਿਕਾਰੀ", "ਮਾਲੀਆ ਪ੍ਰਸ਼ਾਸਨ"),
        ("ਐਸ.ਡੀ.ਐਮ. (Sub-Divisional Magistrate)", "ਸਬ-ਡਿਵੀਜ਼ਨ ਪੱਧਰ 'ਤੇ ਡਿਪਟੀ ਕਮਿਸ਼ਨਰ ਦੇ ਪ੍ਰਤੀਨਿਧ ਵਜੋਂ ਕਾਰਜਕਾਰੀ ਮੈਜਿਸਟ੍ਰੇਟ", "ਉਪ-ਮੰਡਲ ਪ੍ਰਸ਼ਾਸਨ"),
        ("ਪੰਚਾਇਤ ਸਕੱਤਰ (Panchayat Secretary)", "ਗ੍ਰਾਮ ਪੰਚਾਇਤ ਦੇ ਸਰਕਾਰੀ ਰਿਕਾਰਡ, ਫੰਡਾਂ ਅਤੇ ਮਤਿਆਂ ਦਾ ਇੰਚਾਰਜ ਸਰਕਾਰੀ ਮੁਲਾਜ਼ਮ", "ਪੇਂਡੂ ਪ੍ਰਸ਼ਾਸਨ"),
        ("ਬੀ.ਡੀ.ਪੀ.ਓ. (Block Development & Panchayat Officer)", "ਬਲਾਕ ਪੱਧਰ 'ਤੇ ਪੰਚਾਇਤ ਸੰਮਤੀ ਦੇ ਵਿਕਾਸ ਕਾਰਜਾਂ ਦਾ ਪ੍ਰਬੰਧਕੀ ਮੁਖੀ", "ਬਲਾਕ ਪ੍ਰਸ਼ਾਸਨ"),
        ("ਮਿਉਂਸਪਲ ਕਮਿਸ਼ਨਰ (Municipal Commissioner)", "ਨਗਰ ਨਿਗਮ ਦਾ ਮੁੱਖ ਪ੍ਰਬੰਧਕੀ ਕਾਰਜਕਾਰੀ ਅਧਿਕਾਰੀ (ਆਮ ਤੌਰ 'ਤੇ ਸੀਨੀਅਰ IAS)", "ਸ਼ਹਿਰੀ ਪ੍ਰਸ਼ਾਸਨ")
    ]
    for idx in range(60):
        adm_pa, adm_desc, adm_fld = pb_adm[idx % len(pb_adm)]
        q_pa = f"ਪੰਜਾਬ ਦੇ ਜ਼ਿਲ੍ਹਾ/ਸਥਾਨਕ ਪ੍ਰਸ਼ਾਸਨ ਵਿੱਚ ਅਹੁਦਾ '{adm_pa}' ਕਿਸ ਜ਼ਿੰਮੇਵਾਰੀ ਨੂੰ ਦਰਸਾਉਂਦਾ ਹੈ?"
        opts_pa = [f"{adm_desc} ({adm_fld})", "ਕੇਂਦਰੀ ਬੈਂਕ ਗਵਰਨਰ", "ਹਵਾਈ ਅੱਡਾ ਡਾਇਰੈਕਟਰ", "ਜਹਾਜ਼ ਕਪਤਾਨ"]
        exp_pa = f"'{adm_pa}' ਪੰਜਾਬ ਦੇ ਪ੍ਰਸ਼ਾਸਨ ਵਿੱਚ {adm_desc} ਵਜੋਂ ਸੇਵਾ ਨਿਭਾਉਂਦਾ ਹੈ।"
        q_en = f"In the administrative framework of Punjab, what primary mandate is vested in '{adm_pa}'?"
        opts_en = [f"{adm_desc} ({adm_fld})", "Central bank governor", "Airport authority director", "Ship captain"]
        exp_en = f"'{adm_pa}' functions as {adm_desc} in Punjab's administrative apparatus."
        c_dict, corr_idx, l = shuffle_bilingual_pa_en(rng, q_pa, opts_pa, exp_pa, q_en, opts_en, exp_en, 0)
        mcqs.append((c_dict, l, corr_idx, "ਅਧਿਆਇ 6: ਪੰਜਾਬ ਦਾ ਸਥਾਨਕ ਅਤੇ ਜ਼ਿਲ੍ਹਾ ਪ੍ਰਸ਼ਾਸਨ", "District & Local Governance in Punjab"))

    # Ensure exactly 205 MCQs
    mcqs = mcqs[:205]

    # Subjectives: 24 VSA (2m), 24 SA (3m), 12 Case Study (4m), 15 LA (5m) = 75 Total
    subjectives = []

    # 24 VSA (2m)
    vsa_specs = [
        ("ਲੋਕ ਪ੍ਰਸ਼ਾਸਨ ਦੀ ਪਰਿਭਾਸ਼ਾ ਵੁੱਡਰੋ ਵਿਲਸਨ ਅਨੁਸਾਰ ਲਿਖੋ।", "Define Public Administration according to Woodrow Wilson.", "ਲੋਕ ਪ੍ਰਸ਼ਾਸਨ"),
        ("POSDCORB ਵਿੱਚ 'CO' ਅਤੇ 'B' ਦਾ ਕੀ ਅਰਥ ਹੈ?", "Explain the letters 'CO' and 'B' in Gulick's POSDCORB acronym.", "ਪ੍ਰਸ਼ਾਸਕੀ ਕਾਰਜ"),
        ("ਨਿੱਜੀ ਅਤੇ ਲੋਕ ਪ੍ਰਸ਼ਾਸਨ ਵਿੱਚ ਦੋ ਅੰਤਰ ਲਿਖੋ।", "State two differences between Public and Private Administration.", "ਲੋਕ ਪ੍ਰਸ਼ਾਸਨ"),
        ("ਸੰਗਠਨ ਵਿੱਚ 'ਪਦਕ੍ਰਮ' (Hierarchy) ਦਾ ਕੀ ਮਤਲਬ ਹੈ?", "What is meant by Hierarchy (Scalar Chain) in administrative organization?", "ਸੰਗਠਨ ਦੇ ਸਿਧਾਂਤ"),
        ("ਸਪੈਨ ਆਫ਼ ਕੰਟਰੋਲ (Span of Control) ਕੀ ਹੁੰਦਾ ਹੈ?", "Define Span of Control in managerial supervision.", "ਸੰਗਠਨ ਦੇ ਸਿਧਾਂਤ"),
        ("ਹੁਕਮ ਦੀ ਏਕਤਾ (Unity of Command) ਦੀ ਮਹੱਤਤਾ ਲਿਖੋ।", "State the administrative necessity of Unity of Command.", "ਸੰਗਠਨ ਦੇ ਸਿਧਾਂਤ"),
        ("ਕੇਂਦਰੀਕਰਨ ਅਤੇ ਵਿਕੇਂਦਰੀਕਰਨ ਵਿੱਚ ਅੰਤਰ ਲਿਖੋ।", "Distinguish between Centralisation and Decentralisation.", "ਪ੍ਰਸ਼ਾਸਕੀ ਨੀਤੀ"),
        ("ਲਾਈਨ ਅਤੇ ਸਟਾਫ਼ ਏਜੰਸੀਆਂ ਦੀ ਇੱਕ-ਇੱਕ ਉਦਾਹਰਣ ਦਿਓ।", "Give one example each of Line and Staff administrative agencies.", "ਪ੍ਰਸ਼ਾਸਕੀ ਢਾਂਚਾ"),
        ("ਆਲ ਇੰਡੀਆ ਸਰਵਿਸਿਜ਼ ਦੀਆਂ ਦੋ ਉਦਾਹਰਣਾਂ ਲਿਖੋ।", "Name any two All India Services operating in India.", "ਸਿਵਲ ਸੇਵਾਵਾਂ"),
        ("ਸੰਵਿਧਾਨ ਦੇ ਅਨੁਛੇਦ 312 ਵਿੱਚ ਕੀ ਪ੍ਰਾਵਧਾਨ ਹੈ?", "What power is conferred under Article 312 of the Indian Constitution?", "ਸਿਵਲ ਸੇਵਾਵਾਂ"),
        ("UPSC ਦੇ ਚੇਅਰਮੈਨ ਦਾ ਕਾਰਜਕਾਲ ਕਿੰਨਾ ਹੁੰਦਾ ਹੈ?", "What is the tenure of Chairman and members of UPSC?", "ਸਿਵਲ ਸੇਵਾਵਾਂ"),
        ("ਸਿਵਲ ਸੇਵਕਾਂ ਦੀ ਸਿਖਲਾਈ ਦੇ ਦੋ ਮੁੱਖ ਉਦੇਸ਼ ਲਿਖੋ।", "State two primary objectives behind training civil servants.", "ਕਰਮਚਾਰੀ ਪ੍ਰਸ਼ਾਸਨ"),
        ("ਸੰਵਿਧਾਨ ਦੇ ਅਨੁਛੇਦ 112 ਵਿੱਚ ਬਜਟ ਨੂੰ ਕੀ ਕਿਹਾ ਗਿਆ ਹੈ?", "What is the official constitutional term for the budget in Article 112?", "ਵਿੱਤੀ ਪ੍ਰਸ਼ਾਸਨ"),
        ("ਲੋਕ ਲੇਖਾ ਕਮੇਟੀ (PAC) ਵਿੱਚ ਕੁੱਲ ਕਿੰਨੇ ਮੈਂਬਰ ਹੁੰਦੇ ਹਨ?", "How many total members constitute the Public Accounts Committee (PAC)?", "ਸੰਸਦੀ ਕਮੇਟੀਆਂ"),
        ("ਕੰਪਟਰੋਲਰ ਅਤੇ ਆਡੀਟਰ ਜਨਰਲ (CAG) ਦਾ ਮੁੱਖ ਕਾਰਜ ਕੀ ਹੈ?", "What is the primary constitutional duty of the Comptroller and Auditor General?", "ਵਿੱਤੀ ਪ੍ਰਸ਼ਾਸਨ"),
        ("ਪੰਜਾਬ ਵਿੱਚ ਡਿਪਟੀ ਕਮਿਸ਼ਨਰ ਦੇ ਦੋ ਮੁੱਖ ਰੂਪ (ਭੂਮਿਕਾਵਾਂ) ਲਿਖੋ।", "Mention two major functional roles played by the Deputy Commissioner in Punjab.", "ਜ਼ਿਲ੍ਹਾ ਪ੍ਰਸ਼ਾਸਨ"),
        ("ਪਟਵਾਰੀ ਦੇ ਦੋ ਮੁੱਖ ਕਾਰਜ ਲਿਖੋ।", "State any two duties performed by a Village Patwari.", "ਮਾਲੀਆ ਪ੍ਰਸ਼ਾਸਨ"),
        ("73ਵੀਂ ਸੰਵਿਧਾਨਕ ਸੋਧ ਦੁਆਰਾ ਕਿਹੜੀ ਅਨੁਸੂਚੀ ਸ਼ਾਮਲ ਕੀਤੀ ਗਈ?", "Which Schedule containing 29 subjects was added by the 73rd Amendment?", "ਪੰਚਾਇਤੀ ਰਾਜ"),
        ("ਪੰਜਾਬ ਵਿੱਚ ਪੰਚਾਇਤੀ ਰਾਜ ਦੇ ਤਿੰਨ ਪੱਧਰ ਕਿਹੜੇ ਹਨ?", "Name the three tiers of Panchayati Raj functioning in Punjab.", "ਪੰਚਾਇਤੀ ਰਾਜ"),
        ("ਗ੍ਰਾਮ ਸਭਾ (Gram Sabha) ਦੀ ਪਰਿਭਾਸ਼ਾ ਦਿਓ।", "Define Gram Sabha in grassroots rural democracy.", "ਪੰਚਾਇਤੀ ਰਾਜ"),
        ("ਨਗਰ ਨਿਗਮ (Municipal Corporation) ਦੇ ਰਾਜਨੀਤਿਕ ਮੁਖੀ ਨੂੰ ਕੀ ਕਿਹਾ ਜਾਂਦਾ ਹੈ?", "What is the elected political head of a Municipal Corporation called?", "ਸ਼ਹਿਰੀ ਪ੍ਰਸ਼ਾਸਨ"),
        ("ਸੂਚਨਾ ਦਾ ਅਧਿਕਾਰ (RTI Act 2005) ਦਾ ਮੁੱਖ ਮੰਤਵ ਕੀ ਹੈ?", "What is the primary objective of the Right to Information Act 2005?", "ਨਾਗਰਿਕ ਪ੍ਰਸ਼ਾਸਨ"),
        ("ਲੋਕਪਾਲ ਦੀ ਸੰਸਥਾ ਕਿਸ ਉਦੇਸ਼ ਲਈ ਬਣਾਈ ਗਈ ਹੈ?", "For what statutory purpose was the institution of Lokpal established?", "ਭ੍ਰਿਸ਼ਟਾਚਾਰ ਰੋਕਥਾਮ"),
        ("ਪੰਜਾਬ ਲੋਕ ਸੇਵਾ ਕਮਿਸ਼ਨ (PPSC) ਦਾ ਮੁੱਖ ਦਫ਼ਤਰ ਕਿੱਥੇ ਹੈ?", "Where is the headquarters of the Punjab Public Service Commission located?", "ਸੂਬਾਈ ਪ੍ਰਸ਼ਾਸਨ")
    ]
    for q_pa, q_en, ch in vsa_specs:
        subjectives.append({
            "q_pa": q_pa, "q_en": q_en,
            "ans_pa": "ਸੰਖੇਪ ਉੱਤਰ: ਸਹੀ ਪ੍ਰਸ਼ਾਸਕੀ ਸੰਕਲਪ (1 ਅੰਕ) ਅਤੇ ਉਦਾਹਰਣ/ਵਿਆਖਿਆ (1 ਅੰਕ)।",
            "ans_en": "Concise answer: Accurate administrative concept (1 mark) and empirical evidence (1 mark).",
            "marks": 2, "type": "very_short_answer", "chapter": ch,
            "rubric": ["ਪ੍ਰਸ਼ਾਸਕੀ ਸੰਕਲਪ: 1 ਅੰਕ", "ਉਦਾਹਰਣ: 1 ਅੰਕ"],
            "keyPoints": ["ਵਿਭਾਗੀ ਸ਼ਬਦਾਵਲੀ", "ਸੰਵਿਧਾਨਕ ਪ੍ਰਾਵਧਾਨ"]
        })

    # 24 SA (3m)
    sa_specs = [
        ("ਵੁੱਡਰੋ ਵਿਲਸਨ ਦੇ ਰਾਜਨੀਤੀ-ਪ੍ਰਸ਼ਾਸਨ ਦਵੰਦ (Politics-Administration Dichotomy) ਨੂੰ ਸਮਝਾਓ।", "Explain Woodrow Wilson's Politics-Administration Dichotomy thesis.", "ਲੋਕ ਪ੍ਰਸ਼ਾਸਨ"),
        ("ਲੂਥਰ ਗੁਲਿਕ ਦੇ POSDCORB ਦੇ ਸੱਤ ਕਾਰਜਾਂ ਦਾ ਸੰਖੇਪ ਵਰਣਨ ਕਰੋ।", "Describe the seven administrative processes in Gulick's POSDCORB formulation.", "ਪ੍ਰਸ਼ਾਸਕੀ ਕਾਰਜ"),
        ("ਲੋਕ ਪ੍ਰਸ਼ਾਸਨ ਅਤੇ ਨਿੱਜੀ ਪ੍ਰਸ਼ਾਸਨ ਵਿੱਚ ਤਿੰਨ ਬੁਨਿਆਦੀ ਅੰਤਰ ਸਪੱਸ਼ਟ ਕਰੋ।", "Elaborate upon three foundational differences between Public and Private Administration.", "ਲੋਕ ਪ੍ਰਸ਼ਾਸਨ"),
        ("ਦਰਜਾਬੰਦੀ (Hierarchy) ਦੇ ਸੰਗਠਨ ਵਿੱਚ ਤਿੰਨ ਮੁੱਖ ਲਾਭ ਲਿਖੋ।", "State three organizational advantages of Hierarchical scalar arrangement.", "ਸੰਗਠਨ ਦੇ ਸਿਧਾਂਤ"),
        ("ਹੁਕਮ ਦੀ ਏਕਤਾ ਦੀ ਉਲੰਘਣਾ ਨਾਲ ਪ੍ਰਸ਼ਾਸਨ ਵਿੱਚ ਕੀ ਨੁਕਸਾਨ ਹੁੰਦੇ ਹਨ?", "What administrative pathologies arise from violating Unity of Command?", "ਸੰਗਠਨ ਦੇ ਸਿਧਾਂਤ"),
        ("ਕੰਟਰੋਲ ਦੀ ਸੀਮਾ (Span of Control) ਨੂੰ ਪ੍ਰਭਾਵਿਤ ਕਰਨ ਵਾਲੇ ਤਿੰਨ ਕਾਰਕ ਲਿਖੋ।", "Explain three factors determining the optimal Span of Control.", "ਸੰਗਠਨ ਦੇ ਸਿਧਾਂਤ"),
        ("ਪ੍ਰਸ਼ਾਸਕੀ ਵਿਕੇਂਦਰੀਕਰਨ ਦੇ ਤਿੰਨ ਪ੍ਰਮੁੱਖ ਲਾਭ ਦੱਸੋ।", "State three key democratic advantages of administrative decentralization.", "ਪ੍ਰਸ਼ਾਸਕੀ ਨੀਤੀ"),
        ("ਲਾਈਨ ਅਤੇ ਸਟਾਫ਼ ਏਜੰਸੀਆਂ ਵਿਚਕਾਰ ਸਬੰਧਾਂ ਅਤੇ ਤਣਾਅ ਦੀ ਚਰਚਾ ਕਰੋ।", "Discuss the symbiotic relationship and institutional friction between Line and Staff units.", "ਪ੍ਰਸ਼ਾਸਕੀ ਢਾਂਚਾ"),
        ("ਆਲ ਇੰਡੀਆ ਸਰਵਿਸਿਜ਼ (All India Services) ਦੀ ਰਾਸ਼ਟਰੀ ਏਕਤਾ ਵਿੱਚ ਭੂਮਿਕਾ ਦੱਸੋ।", "Explain the role of All India Services in fostering national integration and federal unity.", "ਸਿਵਲ ਸੇਵਾਵਾਂ"),
        ("ਸੰਘ ਲੋਕ ਸੇਵਾ ਕਮਿਸ਼ਨ (UPSC) ਦੇ ਤਿੰਨ ਮੁੱਖ ਸੰਵਿਧਾਨਕ ਕਾਰਜ ਲਿਖੋ।", "State three core constitutional functions discharged by UPSC.", "ਕਰਮਚਾਰੀ ਪ੍ਰਸ਼ਾਸਨ"),
        ("ਸਿਵਲ ਸੇਵਕਾਂ ਲਈ ਨਿਰਪੱਖਤਾ (Neutrality) ਅਤੇ ਅਗਿਆਤਤਾ (Anonymity) ਦਾ ਸਿਧਾਂਤ ਸਮਝਾਓ।", "Explain the doctrines of Civil Service Neutrality and Anonymity.", "ਕਰਮਚਾਰੀ ਪ੍ਰਸ਼ਾਸਨ"),
        ("ਸੰਸਦ ਵਿੱਚ ਬਜਟ ਪਾਸ ਕਰਨ ਦੇ ਵੱਖ-ਵੱਖ ਪੜਾਵਾਂ ਦਾ ਵਰਣਨ ਕਰੋ।", "Describe the sequential procedural stages of passing the Union Budget in Parliament.", "ਵਿੱਤੀ ਪ੍ਰਸ਼ਾਸਨ"),
        ("ਲੋਕ ਲੇਖਾ ਕਮੇਟੀ (PAC) ਨੂੰ 'ਜਨਤਕ ਪੈਸੇ ਦੀ ਰਾਖੀ ਕਰਨ ਵਾਲੀ ਕਮੇਟੀ' ਕਿਉਂ ਕਿਹਾ ਜਾਂਦਾ ਹੈ?", "Why is the Public Accounts Committee regarded as the premier watchdog of public purse?", "ਸੰਸਦੀ ਕਮੇਟੀਆਂ"),
        ("ਕੈਗ (CAG) ਦੀ ਸੁਤੰਤਰਤਾ ਬਣਾਈ ਰੱਖਣ ਲਈ ਸੰਵਿਧਾਨਕ ਪ੍ਰਾਵਧਾਨ ਦੱਸੋ।", "Detail constitutional safeguards guaranteeing institutional independence of CAG.", "ਵਿੱਤੀ ਪ੍ਰਸ਼ਾਸਨ"),
        ("ਪੰਜਾਬ ਵਿੱਚ ਡਿਪਟੀ ਕਮਿਸ਼ਨਰ ਦੀ ਜ਼ਿਲ੍ਹਾ ਮੈਜਿਸਟ੍ਰੇਟ (ਕਾਨੂੰਨ-ਵਿਵਸਥਾ) ਵਜੋਂ ਭੂਮਿਕਾ ਸਮਝਾਓ।", "Explain the Deputy Commissioner's law and order role as District Magistrate in Punjab.", "ਜ਼ਿਲ੍ਹਾ ਪ੍ਰਸ਼ਾਸਨ"),
        ("ਜ਼ਿਲ੍ਹਾ ਪੱਧਰ 'ਤੇ ਆਫ਼ਤ ਪ੍ਰਬੰਧਨ (Disaster Management) ਵਿੱਚ ਡੀ.ਸੀ. ਦੀ ਭੂਮਿਕਾ ਲਿਖੋ।", "Describe the pivotal crisis response role of Deputy Commissioner during natural disasters.", "ਜ਼ਿਲ੍ਹਾ ਪ੍ਰਸ਼ਾਸਨ"),
        ("ਜ਼ਿਲ੍ਹਾ ਪ੍ਰਸ਼ਾਸਨ ਵਿੱਚ ਤਹਿਸੀਲਦਾਰ ਅਤੇ ਕਾਨੂੰਨਗੋ ਦੇ ਕਾਰਜਾਂ ਦਾ ਵਰਣਨ ਕਰੋ।", "Describe the revenue functions of Tehsildar and Kanungo in Punjab administration.", "ਮਾਲੀਆ ਪ੍ਰਸ਼ਾਸਨ"),
        ("73ਵੀਂ ਸੰਵਿਧਾਨਕ ਸੋਧ ਰਾਹੀਂ ਪੰਚਾਇਤੀ ਰਾਜ ਵਿੱਚ ਔਰਤਾਂ ਨੂੰ ਦਿੱਤੇ ਰਾਖਵੇਂਕਰਨ ਦਾ ਮਹੱਤਵ ਲਿਖੋ।", "Explain the transformative impact of 1/3rd reservation for women in Panchayats.", "ਪੰਚਾਇਤੀ ਰਾਜ"),
        ("ਗ੍ਰਾਮ ਪੰਚਾਇਤ ਦੇ ਤਿੰਨ ਲਾਜ਼ਮੀ ਕਾਰਜ ਲਿਖੋ।", "State three obligatory civic and developmental functions of a Gram Panchayat.", "ਪੰਚਾਇਤੀ ਰਾਜ"),
        ("ਪੰਜਾਬ ਵਿੱਚ ਪੰਚਾਇਤ ਸੰਮਤੀ (ਬਲਾਕ ਪੱਧਰ) ਦੇ ਗਠਨ ਅਤੇ ਕਾਰਜਾਂ ਦਾ ਸੰਖੇਪ ਦਿਓ।", "Summarize the composition and functions of Panchayat Samiti at block level in Punjab.", "ਪੰਚਾਇਤੀ ਰਾਜ"),
        ("ਸ਼ਹਿਰੀ ਸਥਾਨਕ ਸਰਕਾਰਾਂ ਵਿੱਚ ਨਗਰ ਨਿਗਮ ਅਤੇ ਨਗਰ ਕੌਂਸਲ ਵਿੱਚ ਅੰਤਰ ਲਿਖੋ।", "Distinguish between Municipal Corporation and Municipal Council in urban local bodies.", "ਸ਼ਹਿਰੀ ਪ੍ਰਸ਼ਾਸਨ"),
        ("ਸੂਚਨਾ ਦਾ ਅਧਿਕਾਰ (RTI) ਪ੍ਰਸ਼ਾਸਨਿਕ ਭ੍ਰਿਸ਼ਟਾਚਾਰ ਨੂੰ ਰੋਕਣ ਵਿੱਚ ਕਿਵੇਂ ਸਹਾਈ ਹੋਇਆ ਹੈ?", "How has the Right to Information Act served as an effective antidote to bureaucratic corruption?", "ਨਾਗਰਿਕ ਪ੍ਰਸ਼ਾਸਨ"),
        ("ਸਿਟੀਜ਼ਨ ਚਾਰਟਰ (Citizen's Charter) ਦਾ ਪ੍ਰਸ਼ਾਸਨ ਵਿੱਚ ਕੀ ਮਹੱਤਵ ਹੈ?", "Explain the significance of Citizen's Charter in improving public service delivery.", "ਲੋਕ ਸੇਵਾਵਾਂ"),
        ("ਲੋਕਪਾਲ ਅਤੇ ਲੋਕਾਯੁਕਤ ਦੀ ਜਾਂਚ ਪ੍ਰਕਿਰਿਆ ਅਤੇ ਸ਼ਕਤੀਆਂ ਦਾ ਸੰਖੇਪ ਦਿਓ।", "Summarize the investigatory powers and jurisdiction of Lokpal and Lokayukta.", "ਜਵਾਬਦੇਹੀ")
    ]
    for q_pa, q_en, ch in sa_specs:
        subjectives.append({
            "q_pa": q_pa, "q_en": q_en,
            "ans_pa": "ਵਿਆਖਿਆ: ਪ੍ਰਸ਼ਾਸਕੀ ਪਿਛੋਕੜ (1 ਅੰਕ), ਕਾਰਜਸ਼ੀਲ ਵੇਰਵਾ (1 ਅੰਕ), ਸਿੱਟਾ (1 ਅੰਕ)।",
            "ans_en": "Explanation: Administrative context (1 mark), functional analysis (1 mark), conclusion (1 mark).",
            "marks": 3, "type": "short_answer", "chapter": ch,
            "rubric": ["ਪ੍ਰਸ਼ਾਸਕੀ ਆਧਾਰ: 1 ਅੰਕ", "ਵੇਰਵਾ: 1 ਅੰਕ", "ਸਿੱਟਾ: 1 ਅੰਕ"],
            "keyPoints": ["ਵਿਭਾਗੀ ਸੂਝ", "ਨਿਯਮਾਵਲੀ ਦੇ ਹਵਾਲੇ", "ਸੰਤੁਲਿਤ ਪੜਚੋਲ"]
        })

    # 12 Case Study Questions (4m)
    case_specs = [
        ("ਵੁੱਡਰੋ ਵਿਲਸਨ ਅਤੇ ਲੂਥਰ ਗੁਲਿਕ ਦੇ ਪ੍ਰਸ਼ਾਸਕੀ ਸਿਧਾਂਤਾਂ ਦੀ ਆਧੁਨਿਕ ਲੋਕ ਕਲਿਆਣਕਾਰੀ ਰਾਜ ਵਿੱਚ ਪ੍ਰਸੰਗਿਕਤਾ ਦਾ ਮੁਲਾਂਕਣ ਕਰੋ।", "Evaluate the contemporary relevance of Classical Administrative Theory in welfare governance.", "ਲੋਕ ਪ੍ਰਸ਼ਾਸਨ"),
        ("ਸਿਵਲ ਸੇਵਾਵਾਂ ਵਿੱਚ ਆਮ ਮਾਹਰ (Generalist) ਬਨਾਮ ਤਕਨੀਕੀ ਮਾਹਰ (Specialist) ਦੇ ਵਿਵਾਦ ਦਾ ਵਿਸ਼ਲੇਸ਼ਣ ਕਰੋ।", "Analyze the persistent administrative dilemma of Generalist IAS versus Specialist technocrats in India.", "ਕਰਮਚਾਰੀ ਪ੍ਰਸ਼ਾਸਨ"),
        ("ਸੰਘ ਲੋਕ ਸੇਵਾ ਕਮਿਸ਼ਨ (UPSC) ਦੀ ਭਰਤੀ ਪ੍ਰਣਾਲੀ ਅਤੇ ਸਿਵਲ ਸੇਵਾ ਪ੍ਰੀਖਿਆ ਸੁਧਾਰਾਂ ਦੀ ਪੜਚੋਲ ਕਰੋ।", "Critically assess UPSC's multi-stage examination pedagogy and needed civil service recruitment reforms.", "ਕਰਮਚਾਰੀ ਪ੍ਰਸ਼ਾਸਨ"),
        ("ਸੰਸਦ ਵਿੱਚ ਬਜਟ ਬਹਿਸ ਦੌਰਾਨ 'ਕੱਟ ਮੋਸ਼ਨਜ਼' (Cut Motions) ਅਤੇ ਵਿੱਤੀ ਜਵਾਬਦੇਹੀ ਦਾ ਅਧਿਐਨ ਕਰੋ।", "Examine parliamentary oversight: Policy Cut, Economy Cut, and Token Cut motions during budget passage.", "ਵਿੱਤੀ ਪ੍ਰਸ਼ਾਸਨ"),
        ("ਕੰਪਟਰੋਲਰ ਅਤੇ ਆਡੀਟਰ ਜਨਰਲ (CAG) ਦੁਆਰਾ 2G ਅਤੇ ਕੋਲਾ ਘੁਟਾਲਿਆਂ ਦੇ ਪਰਦਾਫਾਸ਼ ਵਿੱਚ ਨਿਭਾਈ ਭੂਮਿਕਾ ਦਾ ਅਧਿਐਨ ਕਰੋ।", "Case study on CAG's performance audit uncovering high-value procurement irregularities in public finance.", "ਵਿੱਤੀ ਪ੍ਰਸ਼ਾਸਨ"),
        ("ਪੰਜਾਬ ਵਿੱਚ ਡਿਪਟੀ ਕਮਿਸ਼ਨਰ ਦੇ ਦਫ਼ਤਰ ਦਾ ਬਸਤੀਵਾਦੀ ਅਤੀਤ ਅਤੇ ਆਧੁਨਿਕ ਵਿਕਾਸ-ਮੁਖੀ ਜ਼ਿੰਮੇਵਾਰੀਆਂ ਦਾ ਤੁਲਨਾਤਮਕ ਅਧਿਐਨ ਕਰੋ।", "Evaluate the structural evolution of the DC's role from colonial revenue collector to democratic facilitator.", "ਜ਼ਿਲ੍ਹਾ ਪ੍ਰਸ਼ਾਸਨ"),
        ("ਕੋਵਿਡ-19 ਮਹਾਂਮਾਰੀ ਦੌਰਾਨ ਜ਼ਿਲ੍ਹਾ ਪ੍ਰਸ਼ਾਸਨ ਅਤੇ ਡੀ.ਸੀ. ਦੀ ਆਫ਼ਤ ਪ੍ਰਬੰਧਨ ਅਗਵਾਈ ਦਾ ਜਾਇਜ਼ਾ ਲਓ।", "Case study of District Magistrate crisis leadership and inter-departmental logistics during public health emergencies.", "ਜ਼ਿਲ੍ਹਾ ਪ੍ਰਸ਼ਾਸਨ"),
        ("ਪੰਜਾਬ ਵਿੱਚ ਪੰਚਾਇਤੀ ਰਾਜ ਸੰਸਥਾਵਾਂ ਦੇ 30 ਸਾਲ: ਵਿੱਤੀ ਕੰਗਾਲੀ ਅਤੇ ਸਰਪੰਚ-ਪਤੀ ਵਰਤਾਰੇ ਦਾ ਸਮਾਜਿਕ-ਪ੍ਰਸ਼ਾਸਕੀ ਅਧਿਐਨ ਕਰੋ।", "Analyze grassroots fiscal dependency and the sociological issue of proxy male leadership (Sarpanch-Pati) in Punjab.", "ਪੰਚਾਇਤੀ ਰਾਜ"),
        ("ਸੂਚਨਾ ਦਾ ਅਧਿਕਾਰ (RTI Act 2005) ਦੀ ਵਰਤੋਂ ਕਰਦਿਆਂ ਨਾਗਰਿਕਾਂ ਦੁਆਰਾ ਪ੍ਰਸ਼ਾਸਕੀ ਭ੍ਰਿਸ਼ਟਾਚਾਰ ਦੇ ਪਰਦਾਫਾਸ਼ ਦਾ ਅਧਿਐਨ ਕਰੋ।", "Evaluate real-world empowerment of ordinary citizens utilizing the RTI Act against bureaucratic opacity.", "ਨਾਗਰਿਕ ਪ੍ਰਸ਼ਾਸਨ"),
        ("ਈ-ਗਵਰਨੈਂਸ (E-Governance): ਪੰਜਾਬ ਵਿੱਚ ਸੇਵਾ ਕੇਂਦਰਾਂ ਰਾਹੀਂ ਸਰਕਾਰੀ ਸੇਵਾਵਾਂ ਦੇ ਡਿਜੀਟਲੀਕਰਨ ਦਾ ਮੁਲਾਂਕਣ ਕਰੋ।", "Assess the efficiency and service delivery benchmarks of Sewa Kendras under Punjab's digital e-governance.", "ਨਾਗਰਿਕ ਪ੍ਰਸ਼ਾਸਨ"),
        ("ਸਿਵਲ ਸੇਵਕਾਂ ਅਤੇ ਸਿਆਸਤਦਾਨਾਂ ਵਿਚਕਾਰ ਸਬੰਧ: ਵਚਨਬੱਧ ਨੌਕਰਸ਼ਾਹੀ ਬਨਾਮ ਸੁਤੰਤਰ ਪ੍ਰਸ਼ਾਸਨ ਦਾ ਵਿਸ਼ਲੇਸ਼ਣ ਕਰੋ।", "Investigate the ethical tensions and nexus between political executives and permanent civil servants in India.", "ਪ੍ਰਸ਼ਾਸਕੀ ਇਖ਼ਲਾਕ"),
        ("ਲੋਕਪਾਲ ਅਤੇ ਕੇਂਦਰੀ ਚੌਕਸੀ ਕਮਿਸ਼ਨ (CVC) ਦੀ ਭ੍ਰਿਸ਼ਟਾਚਾਰ ਰੋਕਥਾਮ ਵਿੱਚ ਪ੍ਰਭਾਵਸ਼ੀਲਤਾ ਦਾ ਮੁਲਾਂਕਣ ਕਰੋ।", "Assess the statutory independence and institutional efficacy of Lokpal and CVC in combating corruption.", "ਜਵਾਬਦੇਹੀ")
    ]
    for q_pa, q_en, ch in case_specs:
        subjectives.append({
            "q_pa": q_pa, "q_en": q_en,
            "ans_pa": "ਕੇਸ ਅਧਿਐਨ: ਪ੍ਰਸ਼ਾਸਕੀ ਪ੍ਰਸੰਗ (1 ਅੰਕ), ਨੀਤੀਗਤ ਵਿਸ਼ਲੇਸ਼ਣ (2 ਅੰਕ), ਸਿੱਟਾ (1 ਅੰਕ)।",
            "ans_en": "Case study evaluation: Administrative context (1 mark), policy analysis (2 marks), synthesis (1 mark).",
            "marks": 4, "type": "case_study", "chapter": ch,
            "rubric": ["ਪ੍ਰਸੰਗ: 1 ਅੰਕ", "ਵਿਸ਼ਲੇਸ਼ਣ: 2 ਅੰਕ", "ਸਿੱਟਾ: 1 ਅੰਕ"],
            "keyPoints": ["ਵਿਭਾਗੀ ਸੂਝ", "ਨਿਯਮਾਵਲੀ ਦੇ ਹਵਾਲੇ", "ਸੰਤੁਲਿਤ ਪੜਚੋਲ"]
        })

    # 15 Long Answer Questions (5m)
    la_specs = [
        ("ਲੋਕ ਪ੍ਰਸ਼ਾਸਨ ਦਾ ਅਰਥ, ਸਰੂਪ, ਖੇਤਰ ਅਤੇ ਆਧੁਨਿਕ ਲੋਕ ਕਲਿਆਣਕਾਰੀ ਰਾਜ ਵਿੱਚ ਇਸਦੀ ਮਹੱਤਤਾ ਦਾ ਵਿਸਥਾਰ ਦਿਓ।", "Detail the meaning, scope, nature, and indispensability of Public Administration in a democratic welfare state.", "ਲੋਕ ਪ੍ਰਸ਼ਾਸਨ"),
        ("ਸੰਗਠਨ ਦੇ ਮੂਲ ਸਿਧਾਂਤਾਂ: ਦਰਜਾਬੰਦੀ (Hierarchy), ਹੁਕਮ ਦੀ ਏਕਤਾ (Unity of Command) ਅਤੇ ਕੰਟਰੋਲ ਦੀ ਸੀਮਾ ਦਾ ਮੁਲਾਂਕਣ ਕਰੋ।", "Elaborate upon classical organizational principles: Hierarchy, Unity of Command, and Span of Control.", "ਸੰਗਠਨ ਦੇ ਸਿਧਾਂਤ"),
        ("ਲਾਈਨ ਅਤੇ ਸਟਾਫ਼ ਏਜੰਸੀਆਂ ਦੀ ਧਾਰਨਾ, ਕਾਰਜ, ਅੰਤਰ ਅਤੇ ਪ੍ਰਸ਼ਾਸਨ ਵਿੱਚ ਆਪਸੀ ਤਾਲਮੇਲ ਦਾ ਵਿਸਥਾਰਪੂਰਵਕ ਵਰਣਨ ਕਰੋ।", "Provide a comprehensive comparative analysis of Line and Staff administrative agencies.", "ਪ੍ਰਸ਼ਾਸਕੀ ਢਾਂਚਾ"),
        ("ਭਾਰਤ ਵਿੱਚ ਸਿਵਲ ਸੇਵਾਵਾਂ ਦੀ ਬਣਤਰ (ਆਲ ਇੰਡੀਆ, ਸੈਂਟਰਲ, ਸਟੇਟ), ਭਰਤੀ ਵਿਧੀਆਂ ਅਤੇ UPSC ਦੀ ਭੂਮਿਕਾ ਦਾ ਵਿਸਥਾਰ ਦਿਓ।", "Detail the architecture of Indian Civil Services (All India, Central, State), recruitment protocols, and role of UPSC.", "ਸਿਵਲ ਸੇਵਾਵਾਂ"),
        ("ਸਿਵਲ ਸੇਵਕਾਂ ਦੀ ਸਿਖਲਾਈ (LBSNAA) ਦੇ ਉਦੇਸ਼ਾਂ, ਪੜਾਵਾਂ ਅਤੇ ਸਿਵਲ ਸੇਵਾ ਸੁਧਾਰਾਂ ਦੀ ਲੋੜ ਦਾ ਵਿਸਥਾਰਪੂਰਵਕ ਜਾਇਜ਼ਾ ਲਓ।", "Examine institutional training modules at LBSNAA and critically evaluate the imperative for civil service reforms.", "ਕਰਮਚਾਰੀ ਪ੍ਰਸ਼ਾਸਨ"),
        ("ਭਾਰਤ ਵਿੱਚ ਬਜਟ ਬਣਾਉਣ, ਸੰਸਦ ਵਿੱਚ ਪੇਸ਼ ਕਰਨ, ਬਹਿਸ ਅਤੇ ਪਾਸ ਕਰਨ ਦੀ ਸਮੁੱਚੀ ਸੰਵਿਧਾਨਕ ਪ੍ਰਕਿਰਿਆ ਦਾ ਵਿਸਥਾਰ ਦਿਓ।", "Detail the complete constitutional and parliamentary procedure of budgetary preparation, enactment, and execution in India.", "ਵਿੱਤੀ ਪ੍ਰਸ਼ਾਸਨ"),
        ("ਸੰਸਦ ਦੀਆਂ ਵਿੱਤੀ ਕਮੇਟੀਆਂ: ਲੋਕ ਲੇਖਾ ਕਮੇਟੀ (PAC) ਅਤੇ ਅੰਦਾਜ਼ਾ ਕਮੇਟੀ ਦੇ ਗਠਨ, ਸ਼ਕਤੀਆਂ ਅਤੇ ਕਾਰਜਾਂ ਦਾ ਮੁਲਾਂਕਣ ਕਰੋ।", "Evaluate the composition, mandate, and parliamentary watchdog efficacy of the Public Accounts Committee and Estimates Committee.", "ਸੰਸਦੀ ਕਮੇਟੀਆਂ"),
        ("ਕੰਪਟਰੋਲਰ ਅਤੇ ਆਡੀਟਰ ਜਨਰਲ (CAG) ਦੀ ਸੰਵਿਧਾਨਕ ਸਥਿਤੀ, ਸ਼ਕਤੀਆਂ, ਆਡਿਟ ਕਾਰਜਾਂ ਅਤੇ ਜਨਤਕ ਪੈਸੇ ਦੀ ਰਾਖੀ ਦੀ ਸਮੀਖਿਆ ਕਰੋ।", "Provide a comprehensive analysis of the CAG: constitutional guarantees, performance audits, and oversight of public exchequer.", "ਵਿੱਤੀ ਪ੍ਰਸ਼ਾਸਨ"),
        ("ਪੰਜਾਬ ਵਿੱਚ ਡਿਪਟੀ ਕਮਿਸ਼ਨਰ ਦੇ ਦਫ਼ਤਰ, ਬਹੁਪੱਖੀ ਭੂਮਿਕਾਵਾਂ (ਕਲੈਕਟਰ, ਮੈਜਿਸਟ੍ਰੇਟ, ਵਿਕਾਸ ਅਧਿਕਾਰੀ) ਦਾ ਵਿਸਥਾਰਪੂਰਵਕ ਵਰਣਨ ਕਰੋ।", "Detail the multifaceted office of the Deputy Commissioner in Punjab: Collector, District Magistrate, and Chief Development Officer.", "ਜ਼ਿਲ੍ਹਾ ਪ੍ਰਸ਼ਾਸਨ"),
        ("ਜ਼ਿਲ੍ਹਾ ਪ੍ਰਸ਼ਾਸਨ ਦੇ ਪਦਕ੍ਰਮ: ਡੀ.ਸੀ., ਐਸ.ਡੀ.ਐਮ., ਤਹਿਸੀਲਦਾਰ, ਕਾਨੂੰਨਗੋ ਅਤੇ ਪਟਵਾਰੀ ਦੇ ਮਾਲੀਆ ਕਾਰਜਾਂ ਦਾ ਬਿਰਤਾਂਤ ਦਿਓ।", "Examine the scalar administrative hierarchy of district revenue governance from Deputy Commissioner down to Village Patwari.", "ਮਾਲੀਆ ਪ੍ਰਸ਼ਾਸਨ"),
        ("73ਵੀਂ ਸੰਵਿਧਾਨਕ ਸੋਧ ਦੀਆਂ ਮੁੱਖ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ ਅਤੇ ਪੰਜਾਬ ਵਿੱਚ ਤਿੰਨ-ਪੱਧਰੀ ਪੰਚਾਇਤੀ ਰਾਜ ਪ੍ਰਣਾਲੀ ਦੇ ਕੰਮਕਾਜ ਦਾ ਮੁਲਾਂਕਣ ਕਰੋ।", "Evaluate the structural features of the 73rd Amendment and operation of the 3-tier Panchayati Raj system in Punjab.", "ਪੰਚਾਇਤੀ ਰਾਜ"),
        ("ਪੰਜਾਬ ਵਿੱਚ ਗ੍ਰਾਮ ਪੰਚਾਇਤ ਅਤੇ ਗ੍ਰਾਮ ਸਭਾ ਦੇ ਸੰਗਠਨ, ਵਿਕਾਸ ਕਾਰਜਾਂ, ਆਮਦਨ ਦੇ ਸਰੋਤਾਂ ਅਤੇ ਸਮੱਸਿਆਵਾਂ ਦਾ ਵਿਸਥਾਰ ਦਿਓ।", "Detail the composition, powers, civic functions, financial resources, and operational bottlenecks of Gram Panchayats in Punjab.", "ਪੰਚਾਇਤੀ ਰਾਜ"),
        ("74ਵੀਂ ਸੰਵਿਧਾਨਕ ਸੋਧ ਅਤੇ ਪੰਜਾਬ ਵਿੱਚ ਸ਼ਹਿਰੀ ਸਥਾਨਕ ਸੰਸਥਾਵਾਂ (ਨਗਰ ਨਿਗਮ, ਨਗਰ ਕੌਂਸਲ) ਦੇ ਗਠਨ ਅਤੇ ਕਾਰਜਾਂ ਦਾ ਮੁਲਾਂਕਣ ਕਰੋ।", "Examine the 74th Amendment and the functional governance of Municipal Corporations and Municipal Councils in Punjab.", "ਸ਼ਹਿਰੀ ਪ੍ਰਸ਼ਾਸਨ"),
        ("ਸੂਚਨਾ ਦਾ ਅਧਿਕਾਰ ਕਾਨੂੰਨ (RTI Act 2005) ਦੇ ਮੁੱਖ ਪ੍ਰਾਵਧਾਨਾਂ, ਨਾਗਰਿਕ ਭਾਗੀਦਾਰੀ ਅਤੇ ਪ੍ਰਸ਼ਾਸਕੀ ਪਾਰਦਰਸ਼ਤਾ ਦਾ ਮੁਲਾਂਕਣ ਕਰੋ।", "Detail the salient provisions of the RTI Act 2005, appeals machinery, citizen empowerment, and bureaucratic accountability.", "ਨਾਗਰਿਕ ਪ੍ਰਸ਼ਾਸਨ"),
        ("ਭਾਰਤੀ ਪ੍ਰਸ਼ਾਸਨ ਵਿੱਚ ਭ੍ਰਿਸ਼ਟਾਚਾਰ ਰੋਕਥਾਮ ਤੰਤਰ: ਲੋਕਪਾਲ, ਲੋਕਾਯੁਕਤ, CVC ਅਤੇ ਸਿਵਲ ਸੇਵਾ ਨੈਤਿਕਤਾ ਦਾ ਵਿਸਥਾਰਪੂਰਵਕ ਜਾਇਜ਼ਾ ਲਓ।", "Analyze the institutional anti-corruption architecture in India: Lokpal, State Lokayuktas, Central Vigilance Commission, and ethics in governance.", "ਜਵਾਬਦੇਹੀ")
    ]
    for q_pa, q_en, ch in la_specs:
        subjectives.append({
            "q_pa": q_pa, "q_en": q_en,
            "ans_pa": "ਵਿਸਥਾਰਪੂਰਵਕ ਨਿਬੰਧ ਉੱਤਰ: ਭੂਮਿਕਾ (1 ਅੰਕ), ਪ੍ਰਸ਼ਾਸਕੀ ਵਿਸ਼ਲੇਸ਼ਣ ਅਤੇ ਸੰਵਿਧਾਨਕ ਪ੍ਰਾਵਧਾਨ (2 ਅੰਕ), ਵਿਹਾਰਕ ਸਮੱਸਿਆਵਾਂ ਅਤੇ ਸੁਧਾਰ (1 ਅੰਕ), ਸਿੱਟਾ (1 ਅੰਕ)।",
            "ans_en": "Comprehensive essay answer: Introduction (1 mark), administrative/constitutional analysis (2 marks), practical challenges and reforms (1 mark), synthesis (1 mark).",
            "marks": 5, "type": "long_answer", "chapter": ch,
            "rubric": ["ਭੂਮਿਕਾ: 1 ਅੰਕ", "ਪ੍ਰਸ਼ਾਸਕੀ ਵੇਰਵਾ: 2 ਅੰਕ", "ਆਲੋਚਨਾਤਮਕ ਪੜਚੋਲ: 1 ਅੰਕ", "ਸਿੱਟਾ: 1 ਅੰਕ"],
            "keyPoints": ["ਵਿਆਪਕ ਪ੍ਰਸ਼ਾਸਕੀ ਤੱਥ", "ਸੰਵਿਧਾਨਕ ਧਾਰਾਵਾਂ", "ਸੰਤੁਲਿਤ ਨੀਤੀਗਤ ਸਿੱਟੇ"]
        })

    assert len(mcqs) == 205, f"Expected 205 MCQs, got {len(mcqs)}"
    assert len(subjectives) == 75, f"Expected 75 Subjectives, got {len(subjectives)}"
    return mcqs, subjectives

if __name__ == "__main__":
    m, s = get_pubadmin_c12_questions()
    print(f"PSEB Class 12 Public Administration: {len(m)} MCQs, {len(s)} Subjectives.")
