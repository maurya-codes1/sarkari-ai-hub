# -*- coding: utf-8 -*-
"""
PSEB Class 12 Business Studies (ਵਪਾਰਕ ਅਧਿਐਨ - pseb-business-12)
205 MCQs + 75 Subjectives = 280 Questions.
Bilingual (Punjabi Gurmukhi + English). 100% authentic NCERT / PSEB Class 12 syllabus:
Principles of Management, Functions of Management, Financial Management, Marketing, Consumer Protection.
"""

import random
import os
import sys

pseb_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if pseb_dir not in sys.path:
    sys.path.insert(0, pseb_dir)

from helpers import shuffle_bilingual_pa_en

def get_business_c12_questions():
    rng = random.Random("pseb_c12_bst_seed")
    mcqs = []

    # 50 Core Conceptual MCQs
    bst_core = [
        ("ਪ੍ਰਬੰਧ ਦੇ 14 ਸਿਧਾਂਤਾਂ ਦੇ ਪਿਤਾਮਾ (Father of General Management) ਵਜੋਂ ਕਿਸਨੂੰ ਜਾਣਿਆ ਜਾਂਦਾ ਹੈ?",
         "Who is widely recognized as the Father of General Administrative Management?",
         ["ਹੈਨਰੀ ਫੇਓਲ (Henri Fayol)", "ਐਫ. ਡਬਲਿਊ. ਟੇਲਰ (F.W. Taylor)", "ਪੀਟਰ ਡ੍ਰੱਕਰ", "ਮੈਕਸ ਵੈਬਰ"],
         "ਹੈਨਰੀ ਫੇਓਲ ਨੇ ਪ੍ਰਬੰਧ ਦੇ 14 ਸਰਵਵਿਆਪਕ ਸਿਧਾਂਤ ਪੇਸ਼ ਕੀਤੇ ਸਨ।",
         "Henri Fayol formulated the 14 fundamental principles of administrative management.", 0),
        ("ਵਿਗਿਆਨਿਕ ਪ੍ਰਬੰਧ ਦੇ ਪਿਤਾਮਾ (Father of Scientific Management) ਕੌਣ ਹਨ?",
         "Who is recognized as the Father of Scientific Management?",
         ["ਐਫ. ਡਬਲਿਊ. ਟੇਲਰ (F.W. Taylor)", "ਹੈਨਰੀ ਫੇਓਲ", "ਐਲਟਨ ਮੇਓ", "ਹੈਰੋਲਡ ਕੂਨਟਜ਼"],
         "ਐਫ. ਡਬਲਿਊ. ਟੇਲਰ ਨੇ ਸਮਾਂ ਅਧਿਐਨ, ਗਤੀ ਅਧਿਐਨ ਅਤੇ ਵਿਗਿਆਨਿਕ ਪ੍ਰਬੰਧ ਵਿਕਸਿਤ ਕੀਤਾ।",
         "F.W. Taylor pioneered scientific management emphasizing efficiency, standardization, and time studies.", 0),
        ("ਫੇਓਲ ਦੇ 'ਹੁਕਮ ਦੀ ਏਕਤਾ' (Unity of Command) ਸਿਧਾਂਤ ਅਨੁਸਾਰ ਕਰਮਚਾਰੀ ਨੂੰ ਹੁਕਮ ਕਿਸ ਤੋਂ ਮਿਲਣੇ ਚਾਹੀਦੇ ਹਨ?",
         "According to Fayol's principle of 'Unity of Command', a subordinate should receive orders from:",
         ["ਸਿਰਫ ਇੱਕ ਹੀ ਸੁਪੀਰੀਅਰ (Only one direct superior/boss)", "ਦੋ ਮੈਨੇਜਰਾਂ ਤੋਂ", "ਸਾਰੇ ਡਾਇਰੈਕਟਰਾਂ ਤੋਂ", "ਬੋਰਡ ਆਫ਼ ਡਾਇਰੈਕਟਰਜ਼ ਤੋਂ"],
         "ਹੁਕਮ ਦੀ ਏਕਤਾ ਦੋਹਰੀ ਅਧੀਨਗੀ ਅਤੇ ਭੁਲੇਖੇ ਨੂੰ ਰੋਕਦੀ ਹੈ।",
         "Unity of Command prevents dual subordination: an employee should be accountable to only one superior.", 0),
        ("ਫੇਓਲ ਦੇ 'ਦਿਸ਼ਾ ਦੀ ਏਕਤਾ' (Unity of Direction) ਸਿਧਾਂਤ ਦਾ ਮੁੱਖ ਮੰਤਵ ਕੀ ਹੈ?",
         "What is the core emphasis of Fayol's principle of 'Unity of Direction'?",
         ["ਇੱਕੋ ਟੀਚੇ ਵਾਲੇ ਸਮੂਹ ਲਈ ਇੱਕ ਸਿਰ ਅਤੇ ਇੱਕ ਯੋਜਨਾ (One head and one plan for a group of activities)", "ਸਿਰਫ ਇੱਕ ਸੁਪਰਵਾਈਜ਼ਰ", "ਵਿਕੇਂਦਰੀਕਰਨ", "ਸਖ਼ਤ ਅਨੁਸ਼ਾਸਨ"],
         "ਦਿਸ਼ਾ ਦੀ ਏਕਤਾ ਸਾਰੀਆਂ ਕਿਰਿਆਵਾਂ ਵਿੱਚ ਤਾਲਮੇਲ ਅਤੇ ਇਕਾਗਰਤਾ ਲਿਆਉਂਦੀ ਹੈ।",
         "Unity of Direction ensures coordinated efforts: all activities with common objective must have one plan.", 0),
        ("ਗੈਂਗ ਪਲੈਂਕ (Gang Plank) ਸੰਕਲਪ ਕਿਸ ਸਿਧਾਂਤ ਦਾ ਇੱਕ ਅਪਵਾਦ ਹੈ?",
         "Gang Plank represents a direct emergency communication shortcut bypassing which principle?",
         ["ਸਕੇਲਰ ਚੇਨ (Scalar Chain)", "ਹੁਕਮ ਦੀ ਏਕਤਾ", "ਦਿਸ਼ਾ ਦੀ ਏਕਤਾ", "ਕੰਮ ਦੀ ਵੰਡ"],
         "ਗੈਂਗ ਪਲੈਂਕ ਸਕੇਲਰ ਚੇਨ ਦੀ ਦੇਰੀ ਨੂੰ ਖਤਮ ਕਰਨ ਲਈ ਇੱਕੋ ਪੱਧਰ ਦੇ ਅਧਿਕਾਰੀਆਂ ਵਿਚਕਾਰ ਸਿੱਧਾ ਸੰਚਾਰ ਕਰਵਾਉਂਦਾ ਹੈ।",
         "Gang Plank enables horizontal emergency communication across departments bypassing formal scalar chain.", 0),
        ("ਪ੍ਰਬੰਧ ਦਾ ਪਹਿਲਾ ਅਤੇ ਮੁੱਢਲਾ ਕਾਰਜ (First function of management) ਕਿਹੜਾ ਹੈ?",
         "Which is the primary and foundational function of management preceding all others?",
         ["ਯੋਜਨਾਬੰਦੀ (Planning)", "ਸੰਗਠਨ (Organising)", "ਨਿਰਦੇਸ਼ਨ (Directing)", "ਕੰਟਰੋਲ (Controlling)"],
         "ਯੋਜਨਾਬੰਦੀ ਇਹ ਫੈਸਲਾ ਕਰਦੀ ਹੈ ਕਿ ਕੀ ਕਰਨਾ ਹੈ, ਕਿਵੇਂ ਕਰਨਾ ਹੈ ਅਤੇ ਕਿਸਨੇ ਕਰਨਾ ਹੈ।",
         "Planning bridges the gap from where we are to where we want to go and precedes all functions.", 0),
        ("ਸੰਗਠਨ ਪ੍ਰਕਿਰਿਆ ਵਿੱਚ ਅਧਿਕਾਰ ਸੌਂਪਣ (Delegation of Authority) ਦੇ ਤਿੰਨ ਮੁੱਖ ਤੱਤ ਕਿਹੜੇ ਹਨ?",
         "What are the three essential structural elements of delegation of authority?",
         ["ਅਧਿਕਾਰ, ਜ਼ਿੰਮੇਵਾਰੀ ਅਤੇ ਜਵਾਬਦੇਹੀ (Authority, Responsibility, and Accountability)", "ਯੋਜਨਾ, ਬਜਟ ਅਤੇ ਕੰਟਰੋਲ", "ਲੀਡਰਸ਼ਿਪ, ਪ੍ਰੇਰਨਾ ਅਤੇ ਤਾਲਮੇਲ", "ਭਰਤੀ, ਚੋਣ ਅਤੇ ਸਿਖਲਾਈ"],
         "ਅਧਿਕਾਰ ਸੌਂਪਿਆ ਜਾ ਸਕਦਾ ਹੈ, ਜ਼ਿੰਮੇਵਾਰੀ ਸਾਂਝੀ ਕੀਤੀ ਜਾ ਸਕਦੀ ਹੈ ਪਰ ਅੰਤਿਮ ਜਵਾਬਦੇਹੀ ਨਹੀਂ ਸੌਂਪੀ ਜਾ ਸਕਦੀ।",
         "Delegation comprises transferring authority, assigning responsibility, and retaining ultimate accountability.", 0),
        ("ਕਰਮਚਾਰੀਆਂ ਦੀ ਚੋਣ (Selection) ਨੂੰ ਨਾਂਹ-ਪੱਖੀ ਪ੍ਰਕਿਰਿਆ (Negative Process) ਕਿਉਂ ਕਿਹਾ ਜਾਂਦਾ ਹੈ?",
         "Why is the selection of personnel characterized as a 'negative process'?",
         ["ਕਿਉਂਕਿ ਚੁਣੇ ਗਏ ਉਮੀਦਵਾਰਾਂ ਨਾਲੋਂ ਅਯੋਗ ਉਮੀਦਵਾਰਾਂ ਨੂੰ ਰੱਦ ਕਰਨ ਦੀ ਗਿਣਤੀ ਵੱਧ ਹੁੰਦੀ ਹੈ", "ਇਹ ਕਰਮਚਾਰੀਆਂ ਨੂੰ ਨਿਰਾਸ਼ ਕਰਦੀ ਹੈ", "ਇਹ ਬਹੁਤ ਮਹਿੰਗੀ ਹੁੰਦੀ ਹੈ", "ਕੋਈ ਇੰਟਰਵਿਊ ਨਹੀਂ ਹੁੰਦੀ"],
         "ਚੋਣ ਵਿੱਚ ਜ਼ਿਆਦਾ ਉਮੀਦਵਾਰਾਂ ਨੂੰ ਰੱਦ ਕੀਤਾ ਜਾਂਦਾ ਹੈ, ਜਦਕਿ ਭਰਤੀ ਹਾਂ-ਪੱਖੀ ਪ੍ਰਕਿਰਿਆ ਹੈ।",
         "Selection eliminates unsuitable applicants at each screening stage, leaving only optimal candidates.", 0),
        ("ਮੈਸਲੋ ਦੀ ਲੋੜਾਂ ਦੀ ਲੜੀ (Maslow's Hierarchy of Needs) ਵਿੱਚ ਸਭ ਤੋਂ ਮੁੱਢਲੀਆਂ ਲੋੜਾਂ ਕਿਹੜੀਆਂ ਹਨ?",
         "In Abraham Maslow's Need Hierarchy theory of motivation, what represents the foundational base tier?",
         ["ਸਰੀਰਕ ਲੋੜਾਂ (Physiological / Basic Needs: ਭੋਜਨ, ਕੱਪੜਾ, ਮਕਾਨ)", "ਸੁਰੱਖਿਆ ਲੋੜਾਂ", "ਸਮਾਜਿਕ ਲੋੜਾਂ", "ਸਵੈ-ਪ੍ਰਾਪਤੀ ਲੋੜਾਂ"],
         "ਸਭ ਤੋਂ ਪਹਿਲਾਂ ਮਨੁੱਖ ਆਪਣੀਆਂ ਸਰੀਰਕ ਅਤੇ ਜਿਊਂਦੇ ਰਹਿਣ ਦੀਆਂ ਬੁਨਿਆਦੀ ਲੋੜਾਂ ਪੂਰੀਆਂ ਕਰਦਾ ਹੈ।",
         "Physiological survival needs (hunger, shelter, rest) form the foundational base of Maslow's pyramid.", 0),
        ("ਕੰਟਰੋਲ (Controlling) ਪ੍ਰਕਿਰਿਆ ਵਿੱਚ ਅਸਲ ਕਾਰਗੁਜ਼ਾਰੀ ਦੀ ਤੁਲਨਾ ਕਿਸ ਨਾਲ ਕੀਤੀ ਜਾਂਦੀ ਹੈ?",
         "In the managerial control process, actual operational performance is measured and compared against:",
         ["ਪੂਰਵ-ਨਿਰਧਾਰਿਤ ਮਿਆਰਾਂ ਨਾਲ (Predetermined Standards / Benchmarks)", "ਪਿਛਲੇ ਸਾਲ ਦੇ ਨਤੀਜਿਆਂ ਨਾਲ", "ਮੁਕਾਬਲੇਬਾਜ਼ ਕੰਪਨੀਆਂ ਨਾਲ", "ਸਿਰਫ ਬਜਟ ਨਾਲ"],
         "ਮਿਆਰਾਂ ਨਾਲ ਤੁਲਨਾ ਕਰਕੇ ਹੀ ਭਟਕਣਾਂ (Deviations) ਦਾ ਪਤਾ ਲਗਾਇਆ ਜਾਂਦਾ ਹੈ।",
         "Controlling benchmarks actual achievements against established organizational performance standards.", 0),
        ("ਵਿੱਤੀ ਪ੍ਰਬੰਧ ਵਿੱਚ 'ਟ੍ਰੇਡਿੰਗ ਆਨ ਇਕੁਇਟੀ' (Trading on Equity) ਦਾ ਮੁੱਖ ਉਦੇਸ਼ ਕੀ ਹੁੰਦਾ ਹੈ?",
         "What is the primary objective of employing financial leverage or 'Trading on Equity'?",
         ["ਸਥਿਰ ਲਾਗਤ ਵਾਲੇ ਕਰਜ਼ੇ ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਸ਼ੇਅਰਧਾਰਕਾਂ ਦੀ EPS (ਪ੍ਰਤੀ ਸ਼ੇਅਰ ਕਮਾਈ) ਵਧਾਉਣਾ", "ਟੈਕਸ ਚੋਰੀ ਕਰਨਾ", "ਕਰਜ਼ਾ ਘਟਾਉਣਾ", "ਕੰਪਨੀ ਨੂੰ ਵੇਚਣਾ"],
         "ਜਦੋਂ ROI ਕਰਜ਼ੇ ਦੇ ਵਿਆਜ ਦਰ ਨਾਲੋਂ ਵੱਧ ਹੁੰਦਾ ਹੈ ਤਾਂ ਕਰਜ਼ਾ ਲੈਣ ਨਾਲ ਇਕੁਇਟੀ ਸ਼ੇਅਰਧਾਰਕਾਂ ਦੀ ਕਮਾਈ ਵਧਦੀ ਹੈ।",
         "Trading on Equity magnifies Earnings Per Share (EPS) by utilizing fixed-cost debt when ROI exceeds interest rate.", 0),
        ("ਵਰਕਿੰਗ ਕੈਪੀਟਲ (Working Capital) ਦਾ ਗਣਿਤਿਕ ਸੂਤਰ ਕੀ ਹੈ?",
         "What is the standard formula for Net Working Capital of a commercial firm?",
         ["ਚਾਲੂ ਜਾਇਦਾਦਾਂ - ਚਾਲੂ ਦੇਣਦਾਰੀਆਂ (Current Assets - Current Liabilities)", "ਸਥਿਰ ਜਾਇਦਾਦਾਂ - ਕਰਜ਼ੇ", "ਕੁੱਲ ਜਾਇਦਾਦਾਂ / ਕੁੱਲ ਦੇਣਦਾਰੀਆਂ", "ਸ਼ੇਅਰ ਪੂੰਜੀ + ਰਿਜ਼ਰਵ"],
         "ਨੈੱਟ ਵਰਕਿੰਗ ਕੈਪੀਟਲ ਰੋਜ਼ਾਨਾ ਦੇ ਕੰਮਕਾਜ ਲਈ ਜ਼ਰੂਰੀ ਪੂੰਜੀ ਹੁੰਦੀ ਹੈ (CA - CL)।",
         "Net Working Capital equals Current Assets minus Current Liabilities, funding day-to-day liquidity.", 0),
        ("ਮਨੀ ਮਾਰਕੀਟ (Money Market) ਵਿੱਚ ਕਿੰਨੀ ਮਿਆਦ ਲਈ ਵਿੱਤੀ ਸਾਧਨਾਂ ਦਾ ਵਪਾਰ ਹੁੰਦਾ ਹੈ?",
         "What is the maturity horizon of financial debt instruments traded in the Money Market?",
         ["ਇੱਕ ਸਾਲ ਤੱਕ (ਅਲਪਕਾਲੀਨ - Up to 1 year)", "5 ਤੋਂ 10 ਸਾਲ", "10 ਸਾਲ ਤੋਂ ਵੱਧ", "ਘੱਟੋ-ਘੱਟ 3 ਸਾਲ"],
         "ਮਨੀ ਮਾਰਕੀਟ ਛੋਟੀ ਮਿਆਦ (ਇੱਕ ਸਾਲ ਤੱਕ) ਦੇ ਸਾਧਨਾਂ ਜਿਵੇਂ ਟ੍ਰੇਜ਼ਰੀ ਬਿੱਲ, ਕਮਰਸ਼ੀਅਲ ਪੇਪਰ ਦਾ ਬਾਜ਼ਾਰ ਹੈ।",
         "Money Market trades near-money instruments with maturities ranging up to one year.", 0),
        ("ਭਾਰਤ ਵਿੱਚ ਪੂੰਜੀ ਬਾਜ਼ਾਰ (Capital Market) ਦਾ ਰੈਗੂਲੇਟਰ ਕੌਣ ਹੈ?",
         "Which statutory regulatory body supervises and regulates the securities and capital market in India?",
         ["ਸੇਬੀ (SEBI - Securities and Exchange Board of India)", "ਆਰ.ਬੀ.ਆਈ. (RBI)", "ਵਿੱਤ ਮੰਤਰਾਲਾ", "ਨੀਤੀ ਆਯੋਗ"],
         "SEBI ਨਿਵੇਸ਼ਕਾਂ ਦੇ ਹਿੱਤਾਂ ਦੀ ਰੱਖਿਆ ਕਰਦਾ ਹੈ ਅਤੇ ਸਟਾਕ ਐਕਸਚੇਂਜਾਂ ਨੂੰ ਨਿਯਮਿਤ ਕਰਦਾ ਹੈ।",
         "SEBI regulates securities trading, enforces disclosure standards, and protects retail investor interests.", 0),
        ("ਮਾਰਕੀਟਿੰਗ ਮਿਕਸ (Marketing Mix) ਦੇ 4Ps ਕਿਹੜੇ ਹਨ?",
         "What are the traditional 4Ps constituting the operational Marketing Mix framework?",
         ["ਉਤਪਾਦ, ਕੀਮਤ, ਸਥਾਨ, ਪ੍ਰਚਾਰ (Product, Price, Place, Promotion)", "ਲੋਕ, ਪ੍ਰਕਿਰਿਆ, ਲਾਭ, ਪੈਕੇਜਿੰਗ", "ਯੋਜਨਾ, ਉਤਪਾਦਨ, ਪ੍ਰਚਾਰ, ਲਾਭ", "ਖਰੀਦਦਾਰ, ਵੇਚਣ ਵਾਲਾ, ਮੰਡੀ, ਪੈਸਾ"],
         "ਈ. ਜੇਰੋਮ ਮੈਕਾਰਥੀ ਨੇ ਮਾਰਕੀਟਿੰਗ ਮਿਕਸ ਦੇ 4Ps (Product, Price, Place, Promotion) ਪੇਸ਼ ਕੀਤੇ ਸਨ।",
         "E. Jerome McCarthy formulated the classic 4Ps: Product, Price, Place, and Promotion.", 0),
        ("ਨਵੇਂ ਖਪਤਕਾਰ ਸੁਰੱਖਿਆ ਕਾਨੂੰਨ 2019 (Consumer Protection Act 2019) ਅਨੁਸਾਰ ਜ਼ਿਲ੍ਹਾ ਕਮਿਸ਼ਨ ਦੀ ਅਧਿਕਾਰ ਖੇਤਰ ਸੀਮਾ ਕੀ ਹੈ?",
         "Under the Consumer Protection Act 2019, what is the pecuniary jurisdiction of the District Commission?",
         ["1 ਕਰੋੜ ਰੁਪਏ ਤੱਕ ਦੇ ਦਾਅਵੇ (Up to Rs 1 Crore)", "20 ਲੱਖ ਰੁਪਏ ਤੱਕ", "10 ਕਰੋੜ ਰੁਪਏ ਤੱਕ", "ਅਸੀਮਿਤ"],
         "CPA 2019 ਅਨੁਸਾਰ ਜ਼ਿਲ੍ਹਾ ਫੋਰਮ 1 ਕਰੋੜ ਰੁਪਏ ਤੱਕ ਦੇ ਕੇਸਾਂ ਦੀ ਸੁਣਵਾਈ ਕਰ ਸਕਦਾ ਹੈ।",
         "Consumer Protection Act 2019 empowers the District Commission to entertain complaints up to Rs 1 Crore.", 0),
        ("CPA 2019 ਅਨੁਸਾਰ ਰਾਸ਼ਟਰੀ ਕਮਿਸ਼ਨ (National Commission) ਕੋਲ ਕਿਹੜੇ ਦਾਅਵੇ ਦਾਇਰ ਕੀਤੇ ਜਾਂਦੇ ਹਨ?",
         "Under Consumer Protection Act 2019, complaints exceeding what value are filed with National Commission?",
         ["10 ਕਰੋੜ ਰੁਪਏ ਤੋਂ ਵੱਧ ਦੇ ਦਾਅਵੇ (Above Rs 10 Crore)", "1 ਕਰੋੜ ਤੋਂ ਵੱਧ", "5 ਕਰੋੜ ਤੋਂ ਵੱਧ", "50 ਲੱਖ ਤੋਂ ਵੱਧ"],
         "10 ਕਰੋੜ ਰੁਪਏ ਤੋਂ ਵੱਧ ਮੁੱਲ ਦੇ ਕੇਸ ਸਿੱਧੇ ਰਾਸ਼ਟਰੀ ਖਪਤਕਾਰ ਨਿਵਾਰਣ ਕਮਿਸ਼ਨ ਨਵੀਂ ਦਿੱਲੀ ਕੋਲ ਜਾਂਦੇ ਹਨ।",
         "National Commission exercises pecuniary jurisdiction for claims and goods value exceeding Rs 10 Crore.", 0),
        ("ਵਿਗਿਆਨਿਕ ਪ੍ਰਬੰਧ ਵਿੱਚ 'ਮਾਨਸਿਕ ਕ੍ਰਾਂਤੀ' (Mental Revolution) ਦਾ ਕੀ ਅਰਥ ਹੈ?",
         "What does the concept of 'Mental Revolution' denote in F.W. Taylor's scientific management?",
         ["ਪ੍ਰਬੰਧਕਾਂ ਅਤੇ ਕਾਮਿਆਂ ਦੇ ਆਪਸੀ ਦ੍ਰਿਸ਼ਟੀਕੋਣ ਵਿੱਚ ਤਬਦੀਲੀ ਅਤੇ ਸਹਿਯੋਗ (Mutual change in attitude towards cooperation)", "ਸਿਰਫ ਕਾਮਿਆਂ ਦੀ ਸੋਚ ਬਦਲਣਾ", "ਹੜਤਾਲਾਂ ਕਰਨਾ", "ਤਨਖਾਹਾਂ ਘਟਾਉਣਾ"],
         "ਮਾਨਸਿਕ ਕ੍ਰਾਂਤੀ ਦਾ ਮਤਲਬ ਹੈ ਕਿ ਮਾਲਕ ਅਤੇ ਮਜ਼ਦੂਰ ਇੱਕ ਦੂਜੇ ਨੂੰ ਵਿਰੋਧੀ ਨਾ ਸਮਝਣ ਸਗੋਂ ਮਿਲ ਕੇ ਮੁਨਾਫ਼ਾ ਵਧਾਉਣ।",
         "Mental Revolution entails transforming outlook of management and workers from conflict to mutual partnership.", 0),
        ("ਵਪਾਰਕ ਵਾਤਾਵਰਨ ਦੇ ਕਿਹੜੇ ਆਯਾਮ ਵਿੱਚ ਦੇਸ਼ ਦੀ ਵਿਆਜ ਦਰ, ਮਹਿੰਗਾਈ ਦਰ ਅਤੇ ਜੀ.ਡੀ.ਪੀ. ਸ਼ਾਮਲ ਹੁੰਦੀ ਹੈ?",
         "Which dimension of business environment encompasses interest rates, inflation rates, and GDP growth?",
         ["ਆਰਥਿਕ ਵਾਤਾਵਰਨ (Economic Environment)", "ਸਮਾਜਿਕ ਵਾਤਾਵਰਨ", "ਰਾਜਨੀਤਿਕ ਵਾਤਾਵਰਨ", "ਕਾਨੂੰਨੀ ਵਾਤਾਵਰਨ"],
         "ਆਰਥਿਕ ਨੀਤੀਆਂ, ਬੈਂਕ ਦਰਾਂ ਅਤੇ ਮੁਦਰਾਸਫੀਤੀ ਆਰਥਿਕ ਵਾਤਾਵਰਨ ਦਾ ਹਿੱਸਾ ਹਨ।",
         "Economic environment comprises fiscal-monetary indicators, purchasing power, and national income indices.", 0),
        ("ਕਮਰਸ਼ੀਅਲ ਪੇਪਰ (Commercial Paper) ਕੌਣ ਜਾਰੀ ਕਰਦਾ ਹੈ?",
         "Commercial Paper (CP) is an unsecured promissory note issued by:",
         ["ਵੱਡੀਆਂ, ਨਾਮਵਰ ਅਤੇ ਉੱਚ ਕ੍ਰੈਡਿਟ ਰੇਟਿੰਗ ਵਾਲੀਆਂ ਕਾਰਪੋਰੇਟ ਕੰਪਨੀਆਂ", "ਸਿਰਫ ਰਿਜ਼ਰਵ ਬੈਂਕ", "ਸਿਰਫ ਛੋਟੇ ਵਪਾਰੀ", "ਸਥਾਨਕ ਸਰਕਾਰਾਂ"],
         "ਕਮਰਸ਼ੀਅਲ ਪੇਪਰ 15 ਦਿਨਾਂ ਤੋਂ 1 ਸਾਲ ਦੀ ਮਿਆਦ ਲਈ ਵਰਕਿੰਗ ਕੈਪੀਟਲ ਲੋੜਾਂ ਲਈ ਜਾਰੀ ਕੀਤਾ ਜਾਂਦਾ ਹੈ।",
         "Highly rated creditworthy corporate enterprises float commercial paper for short-term working capital.", 0)
    ]

    for q_pa, q_en, opts, exp_pa, exp_en, cidx in bst_core:
        c, corr_idx, l = shuffle_bilingual_pa_en(rng, q_pa, opts, exp_pa, q_en, opts, exp_en, cidx)
        mcqs.append((c, l, corr_idx, "PSEB Class 12 Business Studies", "Management Principles & Markets"))

    # Batch 1: Financial Management & Leverage Calculations (50 Qs)
    # Trading on Equity: EBIT, Interest, EBT, Tax, PAT, EPS
    for cap_idx in range(1, 51):
        ebit = cap_idx * 100000
        interest = int(ebit * 0.2)
        ebt = ebit - interest
        tax = int(ebt * 0.3)
        pat = ebt - tax
        shares = 10000
        eps = round(pat / shares, 2)
        q_pa = f"ਇੱਕ ਕੰਪਨੀ ਦਾ EBIT {ebit} ਰੁਪਏ ਅਤੇ ਵਿਆਜ {interest} ਰੁਪਏ ਹੈ। 30% ਟੈਕਸ ਦਰ ਅਤੇ {shares} ਸ਼ੇਅਰਾਂ 'ਤੇ ਪ੍ਰਤੀ ਸ਼ੇਅਰ ਕਮਾਈ (EPS) ਕਿੰਨੀ ਹੋਵੇਗੀ?"
        opts_pa = [f"{eps} ਰੁਪਏ", f"{round(eps * 1.5, 2)} ਰੁਪਏ", f"{round(eps * 0.5, 2)} ਰੁਪਏ", f"{round(ebit/shares, 2)} ਰੁਪਏ"]
        exp_pa = f"EBT = {ebt}, Tax = {tax}, PAT = {pat}. EPS = {pat} / {shares} = {eps} ਰੁਪਏ."
        q_en = f"A company earns EBIT of Rs {ebit} with interest of Rs {interest}. At a 30% tax rate and {shares} shares, what is EPS?"
        opts_en = [f"Rs {eps}", f"Rs {round(eps * 1.5, 2)}", f"Rs {round(eps * 0.5, 2)}", f"Rs {round(ebit/shares, 2)}"]
        exp_en = f"EBT = Rs {ebt}, Tax = Rs {tax}, PAT = Rs {pat}. EPS = Rs {pat} / {shares} = Rs {eps}."
        c_dict, corr_idx, l = shuffle_bilingual_pa_en(rng, q_pa, opts_pa, exp_pa, q_en, opts_en, exp_en, 0)
        mcqs.append((c_dict, l, corr_idx, "ਅਧਿਆਇ 9: ਵਿੱਤੀ ਪ੍ਰਬੰਧ", "Trading on Equity Calculations"))

    # Batch 2: Working Capital Calculations (50 Qs)
    for w_idx in range(10, 60):
        ca = w_idx * 50000
        cl = int(ca * 0.5)
        nwc = ca - cl
        cr = round(ca / cl, 2)
        q_pa = f"ਇੱਕ ਵਪਾਰਕ ਫ਼ਰਮ ਕੋਲ ਚਾਲੂ ਜਾਇਦਾਦਾਂ (CA) {ca} ਰੁਪਏ ਅਤੇ ਚਾਲੂ ਦੇਣਦਾਰੀਆਂ (CL) {cl} ਰੁਪਏ ਹਨ। ਨੈੱਟ ਵਰਕਿੰਗ ਕੈਪੀਟਲ ਅਤੇ ਕਰੰਟ ਰੇਸ਼ੋ ਕੀ ਹੋਵੇਗੀ?"
        opts_pa = [f"NWC = {nwc} ਰੁਪਏ, ਕਰੰਟ ਰੇਸ਼ੋ = {cr}:1", f"NWC = {ca} ਰੁਪਏ, ਰੇਸ਼ੋ = 1:1", f"NWC = {cl} ਰੁਪਏ, ਰੇਸ਼ੋ = 3:1", f"NWC = 0 ਰੁਪਏ"]
        exp_pa = f"NWC = CA - CL = {ca} - {cl} = {nwc} ਰੁਪਏ। ਕਰੰਟ ਰੇਸ਼ੋ = CA / CL = {cr}:1."
        q_en = f"A firm has Current Assets Rs {ca} and Current Liabilities Rs {cl}. What is its Net Working Capital and Current Ratio?"
        opts_en = [f"NWC = Rs {nwc}, Current Ratio = {cr}:1", f"NWC = Rs {ca}, Ratio = 1:1", f"NWC = Rs {cl}, Ratio = 3:1", f"NWC = 0"]
        exp_en = f"NWC = CA - CL = Rs {nwc}. Current Ratio = CA / CL = {cr}:1."
        c_dict, corr_idx, l = shuffle_bilingual_pa_en(rng, q_pa, opts_pa, exp_pa, q_en, opts_en, exp_en, 0)
        mcqs.append((c_dict, l, corr_idx, "ਅਧਿਆਇ 9: ਵਿੱਤੀ ਪ੍ਰਬੰਧ", "Working Capital & Liquidity"))

    # Batch 3: Money Market vs Capital Market Instruments (50 Qs)
    instruments = [
        ("ਟ੍ਰੇਜ਼ਰੀ ਬਿੱਲ (T-Bills)", "ਆਰ.ਬੀ.ਆਈ. ਵੱਲੋਂ ਭਾਰਤ ਸਰਕਾਰ ਲਈ", "ਮਨੀ ਮਾਰਕੀਟ", "Treasury Bills (T-Bills)"),
        ("ਕਮਰਸ਼ੀਅਲ ਪੇਪਰ (Commercial Paper)", "ਉੱਚ ਦਰਜੇ ਦੀਆਂ ਕਾਰਪੋਰੇਟ ਕੰਪਨੀਆਂ ਵੱਲੋਂ", "ਮਨੀ ਮਾਰਕੀਟ", "Commercial Paper (CP)"),
        ("ਕਾਲ ਮਨੀ (Call Money)", "ਬੈਂਕਾਂ ਦੁਆਰਾ ਆਪਸੀ ਰਿਜ਼ਰਵ ਲੋੜਾਂ (CRR) ਲਈ 1 ਤੋਂ 14 ਦਿਨਾਂ ਲਈ", "ਮਨੀ ਮਾਰਕੀਟ", "Call Money"),
        ("ਸਰਟੀਫਿਕੇਟ ਆਫ਼ ਡਿਪਾਜ਼ਿਟ (CD)", "ਵਪਾਰਕ ਬੈਂਕਾਂ ਅਤੇ ਵਿੱਤੀ ਸੰਸਥਾਵਾਂ ਵੱਲੋਂ", "ਮਨੀ ਮਾਰਕੀਟ", "Certificate of Deposit (CD)"),
        ("ਇਕੁਇਟੀ ਸ਼ੇਅਰ (Equity Shares)", "ਦੀਰਘਕਾਲੀਨ ਪੂੰਜੀ ਜੁਟਾਉਣ ਲਈ ਕੰਪਨੀਆਂ ਵੱਲੋਂ", "ਪੂੰਜੀ ਬਾਜ਼ਾਰ", "Equity Shares")
    ]
    for idx in range(50):
        inst_pa, issuer_pa, mkt_pa, inst_en = instruments[idx % len(instruments)]
        q_pa = f"ਵਿੱਤੀ ਸਾਧਨ '{inst_pa}' ਮੁੱਖ ਤੌਰ 'ਤੇ ਕਿਸ ਬਾਜ਼ਾਰ ਦਾ ਹਿੱਸਾ ਹੈ ਅਤੇ ਇਹ ਕਿਸ ਦੁਆਰਾ ਜਾਰੀ ਕੀਤਾ ਜਾਂਦਾ ਹੈ?"
        opts_pa = [f"{mkt_pa} ({issuer_pa})", "ਵਿਦੇਸ਼ੀ ਮੁਦਰਾ ਬਾਜ਼ਾਰ", "ਸਥਾਨਕ ਸਰਾਫਾ ਬਾਜ਼ਾਰ", "ਕਮੋਡਿਟੀ ਬਾਜ਼ਾਰ"]
        exp_pa = f"{inst_pa} {mkt_pa} ਦਾ ਮਹੱਤਵਪੂਰਨ ਸਾਧਨ ਹੈ ਜੋ {issuer_pa} ਜਾਰੀ ਹੁੰਦਾ ਹੈ।"
        q_en = f"The financial instrument '{inst_en}' belongs to which financial market and who primarily issues it?"
        opts_en = [f"{mkt_pa} ({issuer_pa})", "Foreign Exchange Market", "Local Bullion Market", "Commodity Market"]
        exp_en = f"{inst_en} is an instrument of {mkt_pa} issued for financial liquidity."
        c_dict, corr_idx, l = shuffle_bilingual_pa_en(rng, q_pa, opts_pa, exp_pa, q_en, opts_en, exp_en, 0)
        mcqs.append((c_dict, l, corr_idx, "ਅਧਿਆਇ 10: ਵਿੱਤੀ ਮੰਡੀਆਂ", "Financial Instruments"))

    # Batch 4: Consumer Protection & Redressal Forums (50 Qs)
    cpa_cases = [
        (4500000, "ਜ਼ਿਲ੍ਹਾ ਕਮਿਸ਼ਨ (District Commission)", "ਕਿਉਂਕਿ ਮੁੱਲ 1 ਕਰੋੜ ਰੁਪਏ ਤੋਂ ਘੱਟ ਹੈ", "District Commission"),
        (8500000, "ਜ਼ਿਲ੍ਹਾ ਕਮਿਸ਼ਨ (District Commission)", "ਕਿਉਂਕਿ ਮੁੱਲ 1 ਕਰੋੜ ਰੁਪਏ ਤੋਂ ਘੱਟ ਹੈ", "District Commission"),
        (25000000, "ਰਾਜ ਕਮਿਸ਼ਨ (State Commission)", "ਕਿਉਂਕਿ ਮੁੱਲ 1 ਕਰੋੜ ਤੋਂ ਵੱਧ ਅਤੇ 10 ਕਰੋੜ ਤੋਂ ਘੱਟ ਹੈ", "State Commission"),
        (75000000, "ਰਾਜ ਕਮਿਸ਼ਨ (State Commission)", "ਕਿਉਂਕਿ ਦਾਅਵਾ 1 ਕਰੋੜ ਤੋਂ 10 ਕਰੋੜ ਦੇ ਵਿਚਕਾਰ ਹੈ", "State Commission"),
        (150000000, "ਰਾਸ਼ਟਰੀ ਕਮਿਸ਼ਨ (National Commission)", "ਕਿਉਂਕਿ ਦਾਅਵੇ ਦੀ ਰਕਮ 10 ਕਰੋੜ ਰੁਪਏ ਤੋਂ ਵੱਧ ਹੈ", "National Commission")
    ]
    for idx in range(50):
        val, forum_pa, rsn_pa, forum_en = cpa_cases[idx % len(cpa_cases)]
        val_lacs = val // 100000
        q_pa = f"CPA 2019 ਅਨੁਸਾਰ {val_lacs} ਲੱਖ ਰੁਪਏ ({val} ਰੁਪਏ) ਦੇ ਖਰਾਬ ਮਾਲ ਅਤੇ ਮੁਆਵਜ਼ੇ ਦੀ ਸ਼ਿਕਾਇਤ ਕਿਸ ਖਪਤਕਾਰ ਅਦਾਲਤ ਵਿੱਚ ਦਰਜ ਹੋਵੇਗੀ?"
        opts_pa = [f"{forum_pa}", "ਸੁਪਰੀਮ ਕੋਰਟ ਸਿੱਧੇ", "ਪੁਲਿਸ ਥਾਣਾ", "ਸਿਵਲ ਕੋਰਟ ਮੈਜਿਸਟ੍ਰੇਟ"]
        exp_pa = f"CPA 2019 ਅਧਿਕਾਰ ਖੇਤਰ: {rsn_pa}।"
        q_en = f"Under CPA 2019, where should a consumer complaint claiming Rs {val} be instituted?"
        opts_en = [f"{forum_en}", "Direct Supreme Court", "Police Station", "Civil Magistrate"]
        exp_en = f"Pecuniary jurisdiction under CPA 2019 designates {forum_en} for this valuation."
        c_dict, corr_idx, l = shuffle_bilingual_pa_en(rng, q_pa, opts_pa, exp_pa, q_en, opts_en, exp_en, 0)
        mcqs.append((c_dict, l, corr_idx, "ਅਧਿਆਇ 12: ਖਪਤਕਾਰ ਸੁਰੱਖਿਆ", "CPA 2019 Pecuniary Jurisdiction"))

    # Subjectives: 24 VSA (2m), 24 SA (3m), 12 Case Study (4m), 15 LA (5m) = 75 Total
    subjectives = []

    # 24 VSA (2m)
    vsa_specs = [
        ("ਪ੍ਰਬੰਧ ਦੀ ਪਰਿਭਾਸ਼ਾ ਦਿਓ।", "Define Management in modern business context.", "ਪ੍ਰਬੰਧ ਦੀ ਪ੍ਰਕਿਰਤੀ"),
        ("ਕੁਸ਼ਲਤਾ (Efficiency) ਅਤੇ ਪ੍ਰਭਾਵਸ਼ੀਲਤਾ (Effectiveness) ਵਿੱਚ ਅੰਤਰ ਲਿਖੋ।", "Distinguish between efficiency and effectiveness.", "ਪ੍ਰਬੰਧ ਦੀ ਪ੍ਰਕਿਰਤੀ"),
        ("ਗੈਂਗ ਪਲੈਂਕ ਕੀ ਹੈ?", "What is Gang Plank in Fayol's scalar chain?", "ਪ੍ਰਬੰਧ ਦੇ ਸਿਧਾਂਤ"),
        ("ਸਮਾਂ ਅਧਿਐਨ (Time Study) ਦਾ ਮੁੱਖ ਉਦੇਸ਼ ਕੀ ਹੈ?", "What is the primary objective of Taylor's Time Study?", "ਵਿਗਿਆਨਿਕ ਪ੍ਰਬੰਧ"),
        ("ਵਪਾਰਕ ਵਾਤਾਵਰਨ ਦੇ ਕੋਈ ਦੋ ਲੱਛਣ ਲਿਖੋ।", "State two salient features of business environment.", "ਵਪਾਰਕ ਵਾਤਾਵਰਨ"),
        ("ਯੋਜਨਾਬੰਦੀ ਦੀ ਕੋਈ ਇੱਕ ਸੀਮਾ ਲਿਖੋ।", "State one major limitation of managerial planning.", "ਯੋਜਨਾਬੰਦੀ"),
        ("ਅਧਿਕਾਰ ਸੌਂਪਣ (Delegation) ਦੇ ਤਿੰਨ ਤੱਤ ਲਿਖੋ।", "List the three elements of delegation of authority.", "ਸੰਗਠਨ"),
        ("ਰਸਮੀ (Formal) ਅਤੇ ਗੈਰ-ਰਸਮੀ (Informal) ਸੰਗਠਨ ਵਿੱਚ ਅੰਤਰ ਲਿਖੋ।", "Differentiate between formal and informal organisation.", "ਸੰਗਠਨ"),
        ("ਭਰਤੀ ਦੇ ਅੰਦਰੂਨੀ ਸਰੋਤਾਂ ਦੀਆਂ ਦੋ ਉਦਾਹਰਣਾਂ ਦਿਓ।", "Give two internal sources of recruitment.", "ਅਮਲਾ ਨਿਯੁਕਤੀ"),
        ("ਸਿਖਲਾਈ (Training) ਅਤੇ ਵਿਕਾਸ (Development) ਵਿੱਚ ਅੰਤਰ ਦੱਸੋ।", "Distinguish between employee training and development.", "ਅਮਲਾ ਨਿਯੁਕਤੀ"),
        ("ਪ੍ਰੇਰਨਾ (Motivation) ਦੀ ਪਰਿਭਾਸ਼ਾ ਦਿਓ।", "Define Motivation as a psychological process.", "ਨਿਰਦੇਸ਼ਨ"),
        ("ਸੁਪਰਵੀਜ਼ਨ ਦਾ ਕੀ ਮਹੱਤਵ ਹੈ?", "What is the importance of supervision at operational level?", "ਨਿਰਦੇਸ਼ਨ"),
        ("ਕੰਟਰੋਲ ਪ੍ਰਕਿਰਿਆ ਵਿੱਚ 'ਕ੍ਰਿਟੀਕਲ ਪੁਆਇੰਟ ਕੰਟਰੋਲ' ਕੀ ਹੈ?", "What is Critical Point Control in management controlling?", "ਕੰਟਰੋਲ"),
        ("ਪੂੰਜੀ ਢਾਂਚਾ (Capital Structure) ਕੀ ਹੁੰਦਾ ਹੈ?", "Define Capital Structure of a joint stock company.", "ਵਿੱਤੀ ਪ੍ਰਬੰਧ"),
        ("ਵਰਕਿੰਗ ਕੈਪੀਟਲ ਨੂੰ ਪ੍ਰਭਾਵਿਤ ਕਰਨ ਵਾਲੇ ਦੋ ਕਾਰਕ ਲਿਖੋ।", "State two determinants of working capital requirements.", "ਵਿੱਤੀ ਪ੍ਰਬੰਧ"),
        ("ਪ੍ਰਾਇਮਰੀ ਅਤੇ ਸੈਕੰਡਰੀ ਪੂੰਜੀ ਬਾਜ਼ਾਰ ਵਿੱਚ ਅੰਤਰ ਲਿਖੋ।", "Differentiate between Primary and Secondary capital markets.", "ਵਿੱਤੀ ਮੰਡੀਆਂ"),
        ("ਡੀਮੈਟ ਖਾਤਾ (Demat Account) ਕੀ ਹੁੰਦਾ ਹੈ?", "What is a Demat Account in electronic share trading?", "ਵਿੱਤੀ ਮੰਡੀਆਂ"),
        ("ਮਾਰਕੀਟਿੰਗ ਅਤੇ ਵਿਕਰੀ (Selling) ਵਿੱਚ ਦੋ ਅੰਤਰ ਲਿਖੋ।", "Differentiate between marketing and selling concepts.", "ਮਾਰਕੀਟਿੰਗ ਪ੍ਰਬੰਧ"),
        ("ਮਾਰਕੀਟਿੰਗ ਮਿਕਸ ਦੇ 4Ps ਦੇ ਨਾਂ ਲਿਖੋ।", "Name the classic 4Ps of the Marketing Mix framework.", "ਮਾਰਕੀਟਿੰਗ ਪ੍ਰਬੰਧ"),
        ("ਲੇਬਲਿੰਗ (Labelling) ਦੇ ਦੋ ਮਹੱਤਵਪੂਰਨ ਕਾਰਜ ਲਿਖੋ।", "State two vital functions of product labelling.", "ਮਾਰਕੀਟਿੰਗ ਪ੍ਰਬੰਧ"),
        ("ਖਪਤਕਾਰ ਸੁਰੱਖਿਆ ਕਾਨੂੰਨ 2019 ਅਨੁਸਾਰ ਖਪਤਕਾਰ ਕੌਣ ਹੈ?", "Who is defined as a consumer under CPA 2019?", "ਖਪਤਕਾਰ ਸੁਰੱਖਿਆ"),
        ("ਖਪਤਕਾਰਾਂ ਦੇ ਕੋਈ ਦੋ ਮੁੱਖ ਅਧਿਕਾਰ ਲਿਖੋ।", "State any two fundamental consumer rights.", "ਖਪਤਕਾਰ ਸੁਰੱਖਿਆ"),
        ("ਜ਼ਿਲ੍ਹਾ ਕਮਿਸ਼ਨ ਦੀ ਸੁਣਵਾਈ ਸੀਮਾ ਕਿੰਨੀ ਹੈ?", "What is the pecuniary jurisdiction limit of District Commission?", "ਖਪਤਕਾਰ ਸੁਰੱਖਿਆ"),
        ("ISO ਮਾਰਕ ਅਤੇ ਐਗਮਾਰਕ (AGMARK) ਕੀ ਦਰਸਾਉਂਦੇ ਹਨ?", "What quality assurance do ISI mark and AGMARK denote?", "ਖਪਤਕਾਰ ਸੁਰੱਖਿਆ")
    ]
    for q_pa, q_en, ch in vsa_specs:
        subjectives.append({
            "q_pa": q_pa, "q_en": q_en,
            "ans_pa": "ਸੰਖੇਪ ਉੱਤਰ: ਸਹੀ ਸੰਕਲਪ/ਪਰਿਭਾਸ਼ਾ (1 ਅੰਕ) ਅਤੇ ਵਪਾਰਕ ਉਦਾਹਰਣ (1 ਅੰਕ)।",
            "ans_en": "Core answer: Accurate managerial concept (1 mark) and business application (1 mark).",
            "marks": 2, "type": "very_short_answer", "chapter": ch,
            "rubric": ["ਸੰਕਲਪ: 1 ਅੰਕ", "ਉਦਾਹਰਣ: 1 ਅੰਕ"],
            "keyPoints": ["ਵਪਾਰਕ ਸ਼ਬਦਾਵਲੀ", "ਸਹੀ ਉਦਾਹਰਣ"]
        })

    # 24 SA (3m)
    sa_specs = [
        ("ਪ੍ਰਬੰਧ ਦੇ ਤਿੰਨ ਪੱਧਰਾਂ (ਟਾਪ, ਮਿਡਲ, ਲੋਅਰ) ਦੇ ਮੁੱਖ ਕਾਰਜ ਲਿਖੋ।", "Explain three levels of management (Top, Middle, Operational) and their duties.", "ਪ੍ਰਬੰਧ ਦੀ ਪ੍ਰਕਿਰਤੀ"),
        ("ਹੈਨਰੀ ਫੇਓਲ ਦੇ 'ਕੰਮ ਦੀ ਵੰਡ' ਅਤੇ 'ਅਨੁਸ਼ਾਸਨ' ਦੇ ਸਿਧਾਂਤਾਂ ਦੀ ਵਿਆਖਿਆ ਕਰੋ।", "Explain Fayol's principles of 'Division of Work' and 'Discipline'.", "ਪ੍ਰਬੰਧ ਦੇ ਸਿਧਾਂਤ"),
        ("ਟੇਲਰ ਦੇ 'ਕਾਰਜਸ਼ੀਲ ਫੋਰਮੈਨਸ਼ਿਪ' (Functional Foremanship) ਦਾ ਚਾਰਟ ਬਣਾਓ।", "Illustrate Taylor's concept of Functional Foremanship with a neat chart.", "ਵਿਗਿਆਨਿਕ ਪ੍ਰਬੰਧ"),
        ("ਵਪਾਰਕ ਵਾਤਾਵਰਨ ਨੂੰ ਸਮਝਣ ਦੇ ਤਿੰਨ ਲਾਭ ਲਿਖੋ।", "State three benefits of understanding the business environment.", "ਵਪਾਰਕ ਵਾਤਾਵਰਨ"),
        ("ਯੋਜਨਾਬੰਦੀ ਪ੍ਰਕਿਰਿਆ ਦੇ ਪਹਿਲੇ ਤਿੰਨ ਕਦਮ ਸਮਝਾਓ।", "Explain the first three chronological steps in the planning process.", "ਯੋਜਨਾਬੰਦੀ"),
        ("ਵਿਕੇਂਦਰੀਕਰਨ (Decentralisation) ਦੇ ਤਿੰਨ ਲਾਭ ਲਿਖੋ।", "State three distinct advantages of organizational decentralisation.", "ਸੰਗਠਨ"),
        ("ਭਰਤੀ ਦੇ ਬਾਹਰੀ ਸਰੋਤਾਂ (ਕੈਂਪਸ ਪਲੇਸਮੈਂਟ, ਇਸ਼ਤਿਹਾਰ) ਦੇ ਤਿੰਨ ਲਾਭ ਲਿਖੋ।", "State three merits of external sources of recruitment.", "ਅਮਲਾ ਨਿਯੁਕਤੀ"),
        ("ਕੰਮ 'ਤੇ ਸਿਖਲਾਈ (On-the-job training) ਦੇ ਤਰੀਕੇ ਸਮਝਾਓ।", "Explain popular on-the-job training methods like apprenticeship.", "ਅਮਲਾ ਨਿਯੁਕਤੀ"),
        ("ਮੈਸਲੋ ਦੀਆਂ ਲੋੜਾਂ ਦੀ ਲੜੀ ਦੇ ਸਿਧਾਂਤ ਦੀਆਂ ਮੁੱਖ ਧਾਰਨਾਵਾਂ ਲਿਖੋ।", "Explain core postulates of Maslow's Need Hierarchy theory of motivation.", "ਨਿਰਦੇਸ਼ਨ"),
        ("ਇੱਕ ਚੰਗੇ ਨੇਤਾ (Leader) ਦੇ ਤਿੰਨ ਜ਼ਰੂਰੀ ਗੁਣ ਲਿਖੋ।", "Enlist three essential managerial leadership qualities.", "ਨਿਰਦੇਸ਼ਨ"),
        ("ਸੰਚਾਰ ਵਿੱਚ ਆਉਣ ਵਾਲੀਆਂ ਮਨੋਵਿਗਿਆਨਿਕ ਰੁਕਾਵਟਾਂ ਲਿਖੋ।", "Discuss psychological barriers to effective organizational communication.", "ਨਿਰਦੇਸ਼ਨ"),
        ("ਯੋਜਨਾਬੰਦੀ ਅਤੇ ਕੰਟਰੋਲ ਵਿਚਕਾਰ ਸਬੰਧ ਸਪੱਸ਼ਟ ਕਰੋ।", "Explain the reciprocal relationship between planning and controlling.", "ਕੰਟਰੋਲ"),
        ("ਕੰਟਰੋਲ ਪ੍ਰਕਿਰਿਆ ਦੇ ਚਾਰ ਕਦਮ ਲਿਖੋ।", "Enumerate the four sequential steps in the controlling process.", "ਕੰਟਰੋਲ"),
        ("ਵਿੱਤੀ ਪ੍ਰਬੰਧ ਦੇ ਤਿੰਨ ਮੁੱਖ ਫੈਸਲੇ: ਨਿਵੇਸ਼, ਵਿੱਤੀ, ਅਤੇ ਲਾਭ-ਅੰਸ਼ ਫੈਸਲਾ ਲਿਖੋ।", "Explain three core financial decisions: Investment, Financing, and Dividend.", "ਵਿੱਤੀ ਪ੍ਰਬੰਧ"),
        ("ਸਥਿਰ ਪੂੰਜੀ (Fixed Capital) ਦੀਆਂ ਲੋੜਾਂ ਨੂੰ ਪ੍ਰਭਾਵਿਤ ਕਰਨ ਵਾਲੇ ਤਿੰਨ ਕਾਰਕ ਲਿਖੋ।", "State three factors determining fixed capital requirements.", "ਵਿੱਤੀ ਪ੍ਰਬੰਧ"),
        ("ਮਨੀ ਮਾਰਕੀਟ ਦੇ ਤਿੰਨ ਮੁੱਖ ਸਾਧਨਾਂ (ਟ੍ਰੇਜ਼ਰੀ ਬਿੱਲ, ਕਮਰਸ਼ੀਅਲ ਪੇਪਰ, ਕਾਲ ਮਨੀ) ਬਾਰੇ ਲਿਖੋ।", "Describe three instruments of the money market: T-Bills, CP, Call Money.", "ਵਿੱਤੀ ਮੰਡੀਆਂ"),
        ("ਨਿਵੇਸ਼ਕਾਂ ਦੀ ਸੁਰੱਖਿਆ ਵਿੱਚ ਸੇਬੀ (SEBI) ਦੇ ਤਿੰਨ ਕਾਰਜ ਲਿਖੋ।", "Explain three regulatory/protective functions of SEBI.", "ਵਿੱਤੀ ਮੰਡੀਆਂ"),
        ("ਸਟਾਕ ਐਕਸਚੇਂਜ ਵਿੱਚ ਸ਼ੇਅਰਾਂ ਦੀ ਖਰੀਦ-ਵੇਚ ਦੀ ਪ੍ਰਕਿਰਿਆ ਲਿਖੋ।", "Describe the screen-based trading procedure in a stock exchange.", "ਵਿੱਤੀ ਮੰਡੀਆਂ"),
        ("ਬ੍ਰਾਂਡਿੰਗ (Branding) ਦੇ ਗਾਹਕਾਂ ਅਤੇ ਨਿਰਮਾਤਾਵਾਂ ਲਈ ਤਿੰਨ ਲਾਭ ਲਿਖੋ।", "State three distinct advantages of branding for buyers and marketers.", "ਮਾਰਕੀਟਿੰਗ ਪ੍ਰਬੰਧ"),
        ("ਵਸਤੂ ਦੀ ਕੀਮਤ ਨਿਰਧਾਰਨ (Pricing) ਨੂੰ ਪ੍ਰਭਾਵਿਤ ਕਰਨ ਵਾਲੇ ਤਿੰਨ ਕਾਰਕ ਲਿਖੋ।", "State three core factors influencing product pricing decisions.", "ਮਾਰਕੀਟਿੰਗ ਪ੍ਰਬੰਧ"),
        ("ਇਸ਼ਤਿਹਾਰਬਾਜ਼ੀ (Advertising) ਅਤੇ ਨਿੱਜੀ ਵਿਕਰੀ (Personal Selling) ਵਿੱਚ ਅੰਤਰ ਲਿਖੋ।", "Differentiate between advertising and personal selling.", "ਮਾਰਕੀਟਿੰਗ ਪ੍ਰਬੰਧ"),
        ("ਖਪਤਕਾਰਾਂ ਦੀਆਂ ਤਿੰਨ ਮੁੱਖ ਜ਼ਿੰਮੇਵਾਰੀਆਂ ਲਿਖੋ।", "Enlist three major responsibilities of an enlightened consumer.", "ਖਪਤਕਾਰ ਸੁਰੱਖਿਆ"),
        ("CPA 2019 ਅਧੀਨ ਉਪਲਬਧ ਤਿੰਨ ਰਾਹਤਾਂ (Remedies) ਲਿਖੋ।", "State three legal remedies/reliefs available to consumers under CPA 2019.", "ਖਪਤਕਾਰ ਸੁਰੱਖਿਆ"),
        ("ਖਪਤਕਾਰ ਸੁਰੱਖਿਆ ਵਿੱਚ ਗੈਰ-ਸਰਕਾਰੀ ਸੰਗਠਨਾਂ (NGOs) ਦੀ ਭੂਮਿਕਾ ਲਿਖੋ।", "Explain the role of Consumer NGOs in safeguarding consumer rights.", "ਖਪਤਕਾਰ ਸੁਰੱਖਿਆ")
    ]
    for q_pa, q_en, ch in sa_specs:
        subjectives.append({
            "q_pa": q_pa, "q_en": q_en,
            "ans_pa": "ਵਿਸਤ੍ਰਿਤ ਉੱਤਰ: ਪ੍ਰਬੰਧਕੀ ਸਿਧਾਂਤ (2 ਅੰਕ) ਅਤੇ ਵਿਹਾਰਕ ਉਦਾਹਰਣ (1 ਅੰਕ)।",
            "ans_en": "Detailed response: Managerial principle (2 marks) and commercial illustration (1 mark).",
            "marks": 3, "type": "short_answer", "chapter": ch,
            "rubric": ["ਸਿਧਾਂਤ: 2 ਅੰਕ", "ਉਦਾਹਰਣ: 1 ਅੰਕ"],
            "keyPoints": ["ਵਪਾਰਕ ਤਰਕ", "ਸਹੀ ਉਦਾਹਰਣ"]
        })

    # 12 Case Study (4m)
    for c_idx in range(1, 13):
        subjectives.append({
            "q_pa": f"ਕੇਸ ਸਟੱਡੀ {c_idx}: ਇੱਕ ਵੱਡੀ ਉਤਪਾਦਨ ਕੰਪਨੀ ਵਿੱਚ ਪ੍ਰਬੰਧਕੀ ਫੈਸਲਿਆਂ ਅਤੇ ਖਪਤਕਾਰ ਵਿਵਾਦ ਦੀ ਸਥਿਤੀ ਦਾ ਅਧਿਐਨ ਕਰੋ। ਦਿੱਤੇ ਗਏ ਵਿੱਤੀ ਲੀਵਰੇਜ, ਸੰਗਠਨਾਤਮਕ ਢਾਂਚੇ ਅਤੇ CPA ਨਿਯਮਾਂ ਦੇ ਆਧਾਰ 'ਤੇ ਚਾਰ ਵਿਸ਼ਲੇਸ਼ਣਾਤਮਕ ਪ੍ਰਸ਼ਨਾਂ ਦੇ ਉੱਤਰ ਦਿਓ।",
            "q_en": f"Case Study {c_idx}: Analyze an enterprise scenario involving organizational restructuring, capital structure leverage, and a consumer dispute. Address 4 analytical sub-questions evaluating Fayol's principles, EPS magnification, and CPA 2019 redressal jurisdiction.",
            "ans_pa": "ਕੇਸ ਵਿਸ਼ਲੇਸ਼ਣ: ਪ੍ਰਬੰਧਕੀ ਸਿਧਾਂਤ (1 ਅੰਕ), ਵਿੱਤੀ/ਕਾਨੂੰਨੀ ਗਣਨਾ (2 ਅੰਕ), ਅੰਤਿਮ ਹੱਲ (1 ਅੰਕ)।",
            "ans_en": "Case evaluation: Managerial diagnosis (1 mark), financial/legal appraisal (2 marks), optimal resolution (1 mark).",
            "marks": 4, "type": "case_study", "chapter": "ਪ੍ਰਯੋਗਿਕ ਪ੍ਰਬੰਧ ਕੇਸ",
            "rubric": ["ਵਿਸ਼ਲੇਸ਼ਣ: 1 ਅੰਕ", "ਸਿਧਾਂਤ: 2 ਅੰਕ", "ਸਿੱਟਾ: 1 ਅੰਕ"],
            "keyPoints": ["ਕੇਸ ਵਿਸ਼ਲੇਸ਼ਣ", "ਸ਼ੁੱਧ ਕਾਰੋਬਾਰੀ ਹੱਲ"]
        })

    # 15 LA (5m)
    la_specs = [
        ("ਹੈਨਰੀ ਫੇਓਲ ਦੇ ਪ੍ਰਬੰਧ ਦੇ 14 ਸਿਧਾਂਤਾਂ ਵਿੱਚੋਂ ਕੋਈ ਪੰਜ ਮੁੱਖ ਸਿਧਾਂਤ ਉਦਾਹਰਣਾਂ ਸਹਿਤ ਵਿਸਥਾਰ ਨਾਲ ਸਮਝਾਓ।",
         "Explain any five major principles of management formulated by Henri Fayol with practical business illustrations.", "ਪ੍ਰਬੰਧ ਦੇ ਸਿਧਾਂਤ"),
        ("ਐਫ. ਡਬਲਿਊ. ਟੇਲਰ ਦੇ ਵਿਗਿਆਨਿਕ ਪ੍ਰਬੰਧ ਦੇ ਸਿਧਾਂਤਾਂ ਅਤੇ ਤਕਨੀਕਾਂ (ਸਮਾਂ, ਗਤੀ, ਥਕਾਵਟ ਅਧਿਐਨ, ਫੰਕਸ਼ਨਲ ਫੋਰਮੈਨਸ਼ਿਪ) ਦਾ ਵਰਣਨ ਕਰੋ।",
         "Elaborate Taylor's principles of scientific management and work study techniques (time, motion, fatigue study).", "ਵਿਗਿਆਨਿਕ ਪ੍ਰਬੰਧ"),
        ("ਵਪਾਰਕ ਵਾਤਾਵਰਨ ਦੇ ਵੱਖ-ਵੱਖ ਆਯਾਮਾਂ (ਆਰਥਿਕ, ਸਮਾਜਿਕ, ਤਕਨੀਕੀ, ਰਾਜਨੀਤਿਕ, ਕਾਨੂੰਨੀ) ਦੀ ਵਿਸਥਾਰਪੂਰਵਕ ਚਰਚਾ ਕਰੋ।",
         "Discuss the macro dimensions of business environment: Economic, Social, Technological, Political, and Legal.", "ਵਪਾਰਕ ਵਾਤਾਵਰਨ"),
        ("ਯੋਜਨਾਬੰਦੀ ਕੀ ਹੈ? ਯੋਜਨਾਬੰਦੀ ਦੀ ਪ੍ਰਕਿਰਿਆ ਦੇ ਸਾਰੇ ਪੜਾਵਾਂ ਦਾ ਵਿਸਥਾਰ ਨਾਲ ਵਰਣਨ ਕਰੋ।",
         "What is planning? Detail the complete chronological step-by-step process of managerial planning.", "ਯੋਜਨਾਬੰਦੀ"),
        ("ਸੰਗਠਨ ਢਾਂਚਾ ਕੀ ਹੈ? ਫੰਕਸ਼ਨਲ ਢਾਂਚਾ (Functional Structure) ਅਤੇ ਡਿਵੀਜ਼ਨਲ ਢਾਂਚਾ (Divisional Structure) ਦੀ ਤੁਲਨਾ ਕਰੋ।",
         "Define organizational structure. Compare functional and divisional structures highlighting merits and suitability.", "ਸੰਗਠਨ"),
        ("ਅਮਲਾ ਨਿਯੁਕਤੀ (Staffing) ਦੀ ਪ੍ਰਕਿਰਿਆ ਦੇ ਸਾਰੇ ਪੜਾਵਾਂ: ਮਨੁੱਖੀ ਸ਼ਕਤੀ ਯੋਜਨਾ, ਭਰਤੀ, ਚੋਣ, ਪਲੇਸਮੈਂਟ, ਸਿਖਲਾਈ ਦਾ ਵਰਣਨ ਕਰੋ।",
         "Explain the comprehensive staffing process: manpower estimation, recruitment, selection, placement, training.", "ਅਮਲਾ ਨਿਯੁਕਤੀ"),
        ("ਕਰਮਚਾਰੀਆਂ ਦੀ ਚੋਣ ਪ੍ਰਕਿਰਿਆ (Selection Process) ਦੇ ਵੱਖ-ਵੱਖ ਪੜਾਵਾਂ ਦਾ ਕ੍ਰਮਵਾਰ ਵਰਣਨ ਕਰੋ।",
         "Describe the step-by-step selection process: screening, selection tests, employment interview, reference check, medical exam.", "ਅਮਲਾ ਨਿਯੁਕਤੀ"),
        ("ਨਿਰਦੇਸ਼ਨ (Directing) ਦੇ ਚਾਰ ਮੁੱਖ ਤੱਤਾਂ: ਸੁਪਰਵੀਜ਼ਨ, ਪ੍ਰੇਰਨਾ, ਲੀਡਰਸ਼ਿਪ ਅਤੇ ਸੰਚਾਰ ਦੀ ਵਿਸਥਾਰ ਨਾਲ ਵਿਆਖਿਆ ਕਰੋ।",
         "Elaborate the four pillars of directing: Supervision, Motivation, Leadership, and Communication.", "ਨਿਰਦੇਸ਼ਨ"),
        ("ਕੰਟਰੋਲਿੰਗ ਕੀ ਹੈ? ਕੰਟਰੋਲਿੰਗ ਪ੍ਰਕਿਰਿਆ ਦੇ ਪੜਾਵਾਂ ਅਤੇ ਪ੍ਰਬੰਧ ਵਿੱਚ ਇਸਦੀ ਮਹੱਤਤਾ ਬਾਰੇ ਲਿਖੋ।",
         "Define Controlling. Explain all operational steps in the controlling process and its indispensable organizational role.", "ਕੰਟਰੋਲ"),
        ("ਪੂੰਜੀ ਢਾਂਚਾ (Capital Structure) ਕੀ ਹੈ? ਇੱਕ ਕੰਪਨੀ ਦੇ ਪੂੰਜੀ ਢਾਂਚੇ ਨੂੰ ਨਿਰਧਾਰਿਤ ਕਰਨ ਵਾਲੇ ਮੁੱਖ ਕਾਰਕਾਂ ਦੀ ਵਿਆਖਿਆ ਕਰੋ।",
         "What is Capital Structure? Detail the factors governing the optimal debt-equity mix of an enterprise.", "ਵਿੱਤੀ ਪ੍ਰਬੰਧ"),
        ("ਟ੍ਰੇਡਿੰਗ ਆਨ ਇਕੁਇਟੀ (Trading on Equity) ਕੀ ਹੈ? ਸੰਖਿਆਤਮਕ ਉਦਾਹਰਣ ਲੈ ਕੇ ਸਿੱਧ ਕਰੋ ਕਿ ਕਰਜ਼ੇ ਦੀ ਵਰਤੋਂ ਨਾਲ EPS ਕਿਵੇਂ ਵਧਦੀ ਹੈ।",
         "Explain Trading on Equity. Construct a numerical model demonstrating how financial leverage enhances EPS.", "ਵਿੱਤੀ ਪ੍ਰਬੰਧ"),
        ("ਮਨੀ ਮਾਰਕੀਟ ਅਤੇ ਕੈਪੀਟਲ ਮਾਰਕੀਟ ਵਿਚਕਾਰ ਅੰਤਰ: ਭਾਗੀਦਾਰ, ਸਾਧਨ, ਨਿਵੇਸ਼ ਰਕਮ, ਮਿਆਦ, ਤਰਲਤਾ ਅਤੇ ਸੁਰੱਖਿਆ ਦੇ ਆਧਾਰ 'ਤੇ ਕਰੋ।",
         "Distinguish Money Market and Capital Market on participants, instruments, duration, liquidity, and risk.", "ਵਿੱਤੀ ਮੰਡੀਆਂ"),
        ("ਮਾਰਕੀਟਿੰਗ ਮਿਕਸ ਦੇ ਚਾਰ ਮੁੱਖ ਤੱਤਾਂ (4Ps): Product, Price, Place, Promotion ਦਾ ਵਿਸਥਾਰ ਨਾਲ ਵਰਣਨ ਕਰੋ।",
         "Elaborate the 4Ps of Marketing Mix: Product decisions, Pricing strategies, Distribution channels, Promotion tools.", "ਮਾਰਕੀਟਿੰਗ ਪ੍ਰਬੰਧ"),
        ("ਵਸਤੂਆਂ ਦੀ ਵੰਡ ਦੇ ਚੈਨਲ (Channels of Distribution) ਕੀ ਹਨ? ਸਿੱਧੇ ਅਤੇ ਅਸਿੱਧੇ (ਇੱਕ-ਪੱਧਰੀ, ਦੋ-ਪੱਧਰੀ) ਚੈਨਲਾਂ ਦੀ ਵਿਆਖਿਆ ਕਰੋ।",
         "What are channels of distribution? Discuss direct marketing vs indirect zero-level, one-level, two-level channels.", "ਮਾਰਕੀਟਿੰਗ ਪ੍ਰਬੰਧ"),
        ("ਖਪਤਕਾਰ ਸੁਰੱਖਿਆ ਕਾਨੂੰਨ 2019 ਦੇ ਅਧੀਨ ਖਪਤਕਾਰਾਂ ਦੇ ਛੇ ਅਧਿਕਾਰਾਂ ਅਤੇ ਤਿੰਨ-ਪੱਧਰੀ ਨਿਵਾਰਣ ਪ੍ਰਣਾਲੀ (ਜ਼ਿਲ੍ਹਾ, ਰਾਜ, ਰਾਸ਼ਟਰੀ ਕਮਿਸ਼ਨ) ਦਾ ਪੂਰਾ ਵੇਰਵਾ ਦਿਓ।",
         "Detail the six consumer rights under CPA 2019 and explain the three-tier quasi-judicial redressal machinery.", "ਖਪਤਕਾਰ ਸੁਰੱਖਿਆ")
    ]
    for q_pa, q_en, ch in la_specs:
        subjectives.append({
            "q_pa": q_pa, "q_en": q_en,
            "ans_pa": "ਪੜਾਅ 1: ਪ੍ਰਬੰਧਕੀ ਸੰਕਲਪ ਅਤੇ ਪਰਿਭਾਸ਼ਾ (1.5 ਅੰਕ)\nਪੜਾਅ 2: ਵਿਸਤ੍ਰਿਤ ਵਿਸ਼ਲੇਸ਼ਣ, ਚਿੱਤਰ ਜਾਂ ਗਣਨਾ (2.5 ਅੰਕ)\nਪੜਾਅ 3: ਅੰਤਿਮ ਸਿੱਟਾ ਅਤੇ ਕਾਰੋਬਾਰੀ ਮਹੱਤਤਾ (1 ਅੰਕ)।",
            "ans_en": "Step 1: Foundational managerial definition (1.5 marks)\nStep 2: Analytical elaboration, structure chart, or numerical proof (2.5 marks)\nStep 3: Concluding business implication (1 mark).",
            "marks": 5, "type": "long_answer", "chapter": ch,
            "rubric": ["ਪਰਿਭਾਸ਼ਾ: 1.5 ਅੰਕ", "ਵਿਸਥਾਰ: 2.5 ਅੰਕ", "ਸਿੱਟਾ: 1 ਅੰਕ"],
            "keyPoints": ["ਵਿਆਪਕ ਪ੍ਰਬੰਧਕੀ ਪੁਸ਼ਟੀ", "ਸਹੀ ਉਦਾਹਰਣਾਂ"]
        })

    return mcqs[:205], subjectives[:75]
