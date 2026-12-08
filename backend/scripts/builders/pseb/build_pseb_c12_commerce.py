# -*- coding: utf-8 -*-
"""
PSEB Class 12 Commerce Master Aggregator & Bank Builder
Aggregates 6 Primary Subjects x 280 Questions = 1,680 Authentic Records.
Subjects:
1. pseb-business-12 (Business Studies - ਵਪਾਰਕ ਅਧਿਐਨ) [Bilingual pa+en]
2. pseb-accountancy-12 (Accountancy - ਲੇਖਾਕਾਰੀ) [Bilingual pa+en]
3. pseb-economics-12 (Economics - ਅਰਥ ਸ਼ਾਸਤਰ) [Bilingual pa+en]
4. pseb-ebusiness-12 (Fundamentals of E-Business) [Monolingual en]
5. pseb-math-12 (Mathematics for Commerce - ਗਣਿਤ) [Bilingual pa+en]
6. pseb-cs-12 (Computer Science - ਕੰਪਿਊਟਰ ਸਾਇੰਸ) [Bilingual pa+en]

Each subject contains:
- 205 MCQs (1 Mark, single_mcq, practice_eligible=1, full_exam_eligible=1)
- 75 Subjectives (24 VSA [2m], 24 SA [3m], 12 Case Study [4m], 15 LA [5m], practice_eligible=0, full_exam_eligible=0)
Zero dummy options. Deterministic option shuffling. Official PSEB 2026-27 Syllabus.
"""

import json
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')
pseb_dir = os.path.dirname(os.path.abspath(__file__))
if pseb_dir not in sys.path:
    sys.path.insert(0, pseb_dir)

from c12_com.business_c12 import get_business_c12_questions
from c12_com.accountancy_c12 import get_accountancy_c12_questions
from c12_com.economics_c12 import get_economics_c12_questions
from c12_com.ebusiness_c12 import get_ebusiness_c12_questions
from c12_com.math_c12_com import get_math_c12_com_questions
from c12_com.cs_c12_com import get_cs_c12_com_questions

def build_c12_commerce():
    print("=" * 60)
    print("Building PSEB Class 12 Commerce Stream Question Bank (1,680 Questions)...")
    print("=" * 60)
    
    subjects_config = [
        ("pseb-business-12", "bst", "bilingual", get_business_c12_questions),
        ("pseb-accountancy-12", "acc", "bilingual", get_accountancy_c12_questions),
        ("pseb-economics-12", "econ", "bilingual", get_economics_c12_questions),
        ("pseb-ebusiness-12", "ebus", "en", get_ebusiness_c12_questions),
        ("pseb-math-12", "com-math", "bilingual", get_math_c12_com_questions),
        ("pseb-cs-12", "com-cs", "bilingual", get_cs_c12_com_questions),
    ]
    
    difficulties = ["easy", "medium", "medium", "hard"]
    all_records = []
    
    for subj_id, short_code, lang_mode, get_fn in subjects_config:
        print(f"\nProcessing Subject: {subj_id} ({short_code}) [Mode: {lang_mode}]...")
        mcqs, subjectives = get_fn()
        
        print(f"  Generated {len(mcqs)} MCQs and {len(subjectives)} Subjectives.")
        assert len(mcqs) == 205, f"Subject {subj_id} must have exactly 205 MCQs, got {len(mcqs)}"
        assert len(subjectives) == 75, f"Subject {subj_id} must have exactly 75 Subjectives, got {len(subjectives)}"
        
        # Build 205 MCQs
        for i, mcq_data in enumerate(mcqs, 1):
            content, letter, corr_idx, domain, subtopic = mcq_data
            diff = difficulties[(i - 1) % len(difficulties)]
            
            all_records.append({
                "question_id": f"pseb-c12-{short_code}-{i:04d}",
                "stage": "Class 12 Commerce",
                "subject_id": subj_id,
                "question_type_id": "single_mcq",
                "difficulty": diff,
                "marks": 1,
                "practice_eligible": 1,
                "full_exam_eligible": 1,
                "provenance": "OFFICIAL_PSEB_SAMPLE",
                "language_content": json.dumps(content, ensure_ascii=False),
                "correct_answer": letter,
                "correct_key": letter,
                "corr_idx": corr_idx
            })
            
        # Build 75 Subjectives
        for j, sub in enumerate(subjectives, 1):
            sub_type = sub.get("type", "short_answer")
            marks = sub.get("marks", 3)
            diff = difficulties[(j + 2) % len(difficulties)]
            
            if lang_mode == "en":
                sub_content = {
                    "en": {
                        "q": sub["q_en"],
                        "modelAnswer": sub["ans_en"],
                        "chapter": sub.get("chapter", "Commerce Curriculum"),
                        "rubric": sub.get("rubric", ["Core points: 1 mark", "Explanation: 1 mark"]),
                        "keyPoints": sub.get("keyPoints", ["Accurate business concepts", "Clear explanations"])
                    }
                }
            else:
                # Bilingual (pa + en)
                sub_content = {
                    "pa": {
                        "q": sub["q_pa"],
                        "modelAnswer": sub["ans_pa"],
                        "chapter": sub.get("chapter", "ਵਪਾਰ ਅਤੇ ਲੇਖਾਕਾਰੀ ਅਧਿਆਇ"),
                        "rubric": sub.get("rubric", ["ਮੁੱਖ ਸੰਕਲਪ: 1 ਅੰਕ", "ਵਿਆਖਿਆ: 1 ਅੰਕ"]),
                        "keyPoints": sub.get("keyPoints", ["ਸਹੀ ਵਪਾਰਕ ਸਿਧਾਂਤ", "ਸ਼ੁੱਧ ਕਥਨ"])
                    },
                    "en": {
                        "q": sub["q_en"],
                        "modelAnswer": sub["ans_en"],
                        "chapter": sub.get("chapter", "Commerce Curriculum"),
                        "rubric": sub.get("rubric", ["Core concept: 1 mark", "Explanation: 1 mark"]),
                        "keyPoints": sub.get("keyPoints", ["Accurate commerce principles", "Clear reasoning"])
                    }
                }
                
            all_records.append({
                "question_id": f"pseb-c12-{short_code}-sub-{j:03d}",
                "stage": "Class 12 Commerce",
                "subject_id": subj_id,
                "question_type_id": sub_type,
                "difficulty": diff,
                "marks": marks,
                "practice_eligible": 0,
                "full_exam_eligible": 0,
                "provenance": "OFFICIAL_PSEB_SAMPLE",
                "language_content": json.dumps(sub_content, ensure_ascii=False),
                "correct_answer": f"Model Answer ({marks} Marks)",
                "correct_key": None,
                "corr_idx": None
            })
            
    print(f"\nTotal Class 12 Commerce Records Generated: {len(all_records)}")
    assert len(all_records) == 1680, f"Expected exactly 1680 records, got {len(all_records)}"
    
    out_path = os.path.join(pseb_dir, "pseb_c12_commerce_bank.json")
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(all_records, f, ensure_ascii=False, indent=2)
        
    print(f"✅ Successfully wrote 1,680 Class 12 Commerce records to: {out_path}")

if __name__ == "__main__":
    build_c12_commerce()
