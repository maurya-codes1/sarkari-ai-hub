# -*- coding: utf-8 -*-
"""
PSEB Class 12 Humanities Master Aggregator & Bank Builder
Aggregates 7 Primary Subjects x 280 Questions = 1,960 Authentic Records.
Subjects:
1. pseb-history-12 (History of Punjab 1469-1849 - ਇਤਿਹਾਸ) [Bilingual pa+en]
2. pseb-polity-12 (Political Science - ਰਾਜਨੀਤੀ ਸ਼ਾਸਤਰ) [Bilingual pa+en]
3. pseb-geography-12 (Geography - ਭੂਗੋਲ) [Bilingual pa+en]
4. pseb-sociology-12 (Sociology - ਸਮਾਜ ਸ਼ਾਸਤਰ) [Bilingual pa+en]
5. pseb-psychology-12 (Psychology - ਮਨੋਵਿਗਿਆਨ) [Bilingual pa+en]
6. pseb-public-admin-12 (Public Administration - ਲੋਕ ਪ੍ਰਸ਼ਾਸਨ) [Bilingual pa+en]
7. pseb-phc-12 (Punjab History and Culture - ਪੰਜਾਬ ਦਾ ਇਤਿਹਾਸ ਅਤੇ ਸੱਭਿਆਚਾਰ 12) [Bilingual pa+en]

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

from c12_hum.history_c12 import get_history_c12_questions
from c12_hum.polity_c12 import get_polity_c12_questions
from c12_hum.geography_c12 import get_geography_c12_questions
from c12_hum.sociology_c12 import get_sociology_c12_questions
from c12_hum.psychology_c12 import get_psychology_c12_questions
from c12_hum.pubadmin_c12 import get_pubadmin_c12_questions
from c12_hum.phc_c12 import get_phc_c12_questions

def build_c12_humanities():
    print("=" * 60)
    print("Building PSEB Class 12 Humanities Stream Question Bank (1,960 Questions)...")
    print("=" * 60)
    
    subjects_config = [
        ("pseb-history-12", "hist", "bilingual", get_history_c12_questions),
        ("pseb-polity-12", "pol", "bilingual", get_polity_c12_questions),
        ("pseb-geography-12", "geo", "bilingual", get_geography_c12_questions),
        ("pseb-sociology-12", "soc", "bilingual", get_sociology_c12_questions),
        ("pseb-psychology-12", "psy", "bilingual", get_psychology_c12_questions),
        ("pseb-public-admin-12", "pubad", "bilingual", get_pubadmin_c12_questions),
        ("pseb-phc-12", "phc12", "bilingual", get_phc_c12_questions),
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
                "stage": "Class 12 Humanities",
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
            
            # Bilingual (pa + en)
            sub_content = {
                "pa": {
                    "q": sub["q_pa"],
                    "modelAnswer": sub["ans_pa"],
                    "chapter": sub.get("chapter", "ਹਿਊਮੈਨਟੀਜ਼ ਕਰੀਕੁਲਮ ਅਧਿਆਇ"),
                    "rubric": sub.get("rubric", ["ਮੁੱਖ ਸੰਕਲਪ: 1 ਅੰਕ", "ਵਿਆਖਿਆ: 1 ਅੰਕ"]),
                    "keyPoints": sub.get("keyPoints", ["ਸਹੀ ਇਤਿਹਾਸਕ/ਸਮਾਜਿਕ ਤੱਥ", "ਸ਼ੁੱਧ ਕਥਨ"])
                },
                "en": {
                    "q": sub["q_en"],
                    "modelAnswer": sub["ans_en"],
                    "chapter": sub.get("chapter", "Humanities Curriculum Chapter"),
                    "rubric": sub.get("rubric", ["Core concept: 1 mark", "Explanation: 1 mark"]),
                    "keyPoints": sub.get("keyPoints", ["Accurate factual basis", "Clear reasoning"])
                }
            }
                
            all_records.append({
                "question_id": f"pseb-c12-{short_code}-sub-{j:03d}",
                "stage": "Class 12 Humanities",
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
            
    print(f"\nTotal Class 12 Humanities Records Generated: {len(all_records)}")
    assert len(all_records) == 1960, f"Expected exactly 1960 records, got {len(all_records)}"
    
    out_path = os.path.join(pseb_dir, "pseb_c12_humanities_bank.json")
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(all_records, f, ensure_ascii=False, indent=2)
        
    print(f"✅ Successfully wrote 1,960 Class 12 Humanities records to: {out_path}")

if __name__ == "__main__":
    build_c12_humanities()
