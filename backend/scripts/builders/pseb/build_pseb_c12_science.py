# -*- coding: utf-8 -*-
"""
PSEB Class 12 Science Master Aggregator & Bank Builder
Aggregates 7 Primary Subjects x 280 Questions = 1,960 Authentic Records.
Subjects:
1. pseb-physics-12 (Physics - ਭੌਤਿਕ ਵਿਗਿਆਨ) [Bilingual pa+en]
2. pseb-chemistry-12 (Chemistry - ਰਸਾਇਣ ਵਿਗਿਆਨ) [Bilingual pa+en]
3. pseb-biology-12 (Biology - ਜੀਵ ਵਿਗਿਆਨ) [Bilingual pa+en]
4. pseb-math-12 (Mathematics - ਗਣਿਤ) [Bilingual pa+en]
5. pseb-gen-english-12 (General English) [Monolingual en]
6. pseb-gen-punjabi-12 (General Punjabi - ਲਾਜ਼ਮੀ ਪੰਜਾਬੀ) [Monolingual pa]
7. pseb-cs-12 (Computer Science - ਕੰਪਿਊਟਰ ਸਾਇੰਸ) [Bilingual pa+en]

Each subject contains:
- 205 MCQs (1 Mark, practice_eligible=1, full_exam_eligible=1)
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

from c12_sci.physics_c12 import get_physics_c12_questions
from c12_sci.chemistry_c12 import get_chemistry_c12_questions
from c12_sci.biology_c12 import get_biology_c12_questions
from c12_sci.math_c12 import get_math_c12_questions
from c12_sci.english_c12 import get_english_c12_questions
from c12_sci.punjabi_c12 import get_punjabi_c12_questions
from c12_sci.cs_c12 import get_cs_c12_questions

def build_c12_science():
    print("=" * 60)
    print("Building PSEB Class 12 Science Stream Question Bank (1,960 Questions)...")
    print("=" * 60)
    
    subjects_config = [
        ("pseb-physics-12", "phy", "bilingual", get_physics_c12_questions),
        ("pseb-chemistry-12", "chem", "bilingual", get_chemistry_c12_questions),
        ("pseb-biology-12", "bio", "bilingual", get_biology_c12_questions),
        ("pseb-math-12", "math", "bilingual", get_math_c12_questions),
        ("pseb-gen-english-12", "eng", "en", get_english_c12_questions),
        ("pseb-gen-punjabi-12", "pbi", "pa", get_punjabi_c12_questions),
        ("pseb-cs-12", "cs", "bilingual", get_cs_c12_questions),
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
                "stage": "Class 12 Science",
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
            
            if lang_mode == "pa":
                sub_content = {
                    "pa": {
                        "q": sub["q_pa"],
                        "modelAnswer": sub["ans_pa"],
                        "chapter": sub.get("chapter", "ਪੰਜਾਬੀ ਸਾਹਿਤ ਅਤੇ ਵਿਆਕਰਨ"),
                        "rubric": sub.get("rubric", ["ਸੰਕਲਪ: 1 ਅੰਕ", "ਵਿਆਖਿਆ: 1 ਅੰਕ"]),
                        "keyPoints": sub.get("keyPoints", ["ਸ਼ੁੱਧ ਭਾਸ਼ਾ", "ਸੰਕਲਪਿਕ ਸਪੱਸ਼ਟਤਾ"])
                    }
                }
            elif lang_mode == "en":
                sub_content = {
                    "en": {
                        "q": sub["q_en"],
                        "modelAnswer": sub["ans_en"],
                        "chapter": sub.get("chapter", "General English Literature & Skills"),
                        "rubric": sub.get("rubric", ["Core points: 1 mark", "Grammar/Structure: 1 mark"]),
                        "keyPoints": sub.get("keyPoints", ["Accurate literature content", "Coherent syntax"])
                    }
                }
            else:
                # Bilingual (pa + en)
                sub_content = {
                    "pa": {
                        "q": sub["q_pa"],
                        "modelAnswer": sub["ans_pa"],
                        "chapter": sub.get("chapter", "ਕਰੀਕੁਲਮ ਅਧਿਆਇ"),
                        "rubric": sub.get("rubric", ["ਮੁੱਖ ਸੰਕਲਪ: 1 ਅੰਕ", "ਵਿਆਖਿਆ: 1 ਅੰਕ"]),
                        "keyPoints": sub.get("keyPoints", ["ਸਹੀ ਵਿਗਿਆਨਿਕ ਪੜਾਅ", "ਸ਼ੁੱਧ ਕਥਨ"])
                    },
                    "en": {
                        "q": sub["q_en"],
                        "modelAnswer": sub["ans_en"],
                        "chapter": sub.get("chapter", "Curriculum Chapter"),
                        "rubric": sub.get("rubric", ["Core concept: 1 mark", "Explanation: 1 mark"]),
                        "keyPoints": sub.get("keyPoints", ["Accurate scientific steps", "Clear reasoning"])
                    }
                }
                
            all_records.append({
                "question_id": f"pseb-c12-{short_code}-sub-{j:03d}",
                "stage": "Class 12 Science",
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
            
    print(f"\nTotal Class 12 Science Records Generated: {len(all_records)}")
    assert len(all_records) == 1960, f"Expected exactly 1960 records, got {len(all_records)}"
    
    out_path = os.path.join(pseb_dir, "pseb_c12_science_bank.json")
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(all_records, f, ensure_ascii=False, indent=2)
        
    print(f"✅ Successfully wrote 1,960 Class 12 Science records to: {out_path}")

if __name__ == "__main__":
    build_c12_science()
