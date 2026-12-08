# -*- coding: utf-8 -*-
"""
PSEB Class 10 Master Question Bank Builder
Assembles 10 Primary Class 10 Subjects x 280 Questions = 2,800 Questions.
Zero Dummy Options. 100% Authentic NCERT/PSEB Curriculum.
"""

import json
import os
import sys

# Ensure UTF-8 output
sys.stdout.reconfigure(encoding='utf-8')

pseb_dir = os.path.dirname(os.path.abspath(__file__))
if pseb_dir not in sys.path:
    sys.path.insert(0, pseb_dir)

# Import modules from c10 folder
from c10.math_c10 import get_math_c10_questions
from c10.science_c10 import get_science_c10_questions
from c10.social_c10 import get_social_c10_questions
from c10.punjabi_c10 import get_punjabi_c10_questions
from c10.phc_c10 import get_phc_c10_questions
from c10.english_c10 import get_english_c10_questions
from c10.hindi_c10 import get_hindi_c10_questions
from c10.urdu_c10 import get_urdu_c10_questions
from c10.cs_c10 import get_cs_c10_questions
from c10.pe_c10 import get_pe_c10_questions

MODULE_REGISTRY = [
    ("pseb-punjabi-10", "punjabi", get_punjabi_c10_questions, "pa"),
    ("pseb-phc-10", "phc", get_phc_c10_questions, "bilingual"),
    ("pseb-english-10", "english", get_english_c10_questions, "en"),
    ("pseb-hindi-10", "hindi", get_hindi_c10_questions, "hi"),
    ("pseb-urdu-10", "urdu", get_urdu_c10_questions, "ur"),
    ("pseb-math-10", "math", get_math_c10_questions, "bilingual"),
    ("pseb-science-10", "science", get_science_c10_questions, "bilingual"),
    ("pseb-social-10", "social", get_social_c10_questions, "bilingual"),
    ("pseb-cs-10", "cs", get_cs_c10_questions, "bilingual"),
    ("pseb-pe-10", "pe", get_pe_c10_questions, "bilingual")
]

def build_all_c10():
    all_records = []
    difficulties = ["EASY", "MEDIUM", "HARD", "MEDIUM"]
    
    print("Building PSEB Class 10 Authentic Question Bank...")
    
    for subj_id, short_code, func, lang_mode in MODULE_REGISTRY:
        print(f"  -> Generating questions for {subj_id}...")
        mcqs, subjectives = func()
        
        assert len(mcqs) == 205, f"{subj_id} MCQs count is {len(mcqs)}, expected 205"
        assert len(subjectives) == 75, f"{subj_id} Subjectives count is {len(subjectives)}, expected 75"
        
        # Build 205 MCQs
        for i, mcq_data in enumerate(mcqs, 1):
            content, letter, corr_idx, ch_title, topic = mcq_data
            diff = difficulties[i % len(difficulties)]
            
            all_records.append({
                "question_id": f"pseb-c10-{short_code}-{i:04d}",
                "stage": "Class 10",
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
            
            # Format language content for subjective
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
                        "chapter": sub.get("chapter", "English Literature & Grammar"),
                        "rubric": sub.get("rubric", ["Core points: 1 mark", "Grammar/Structure: 1 mark"]),
                        "keyPoints": sub.get("keyPoints", ["Accurate literature content", "Coherent syntax"])
                    }
                }
            elif lang_mode == "hi":
                sub_content = {
                    "hi": {
                        "q": sub["q_hi"],
                        "modelAnswer": sub["ans_hi"],
                        "chapter": sub.get("chapter", "हिन्दी साहित्य एवं व्याकरण"),
                        "rubric": sub.get("rubric", ["मुख्य बिंदु: 1 अंक", "व्याख्या: 1 अंक"]),
                        "keyPoints": sub.get("keyPoints", ["शुद्ध वर्तनी", "सटीक उत्तर"])
                    }
                }
            elif lang_mode == "ur":
                sub_content = {
                    "ur": {
                        "q": sub["q_ur"],
                        "modelAnswer": sub["ans_ur"],
                        "chapter": sub.get("chapter", "اردو ادب اور قواعد"),
                        "rubric": sub.get("rubric", ["بنیادی تصور: 1 نمبر", "وضاحت: 1 نمبر"]),
                        "keyPoints": sub.get("keyPoints", ["صحیح اردو عبارت", "مفصل جواب"])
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
                        "keyPoints": sub.get("keyPoints", ["ਸਹੀ ਗਣਿਤ/ਵਿਗਿਆਨਿਕ ਪੜਾਅ", "ਸ਼ੁੱਧ ਕਥਨ"])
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
                "question_id": f"pseb-c10-{short_code}-sub-{j:03d}",
                "stage": "Class 10",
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
            
    print(f"\nTotal Class 10 Records Generated: {len(all_records)}")
    assert len(all_records) == 2800, f"Expected 2800 records, got {len(all_records)}"
    
    out_path = os.path.join(os.path.dirname(__file__), "pseb_c10_bank.json")
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(all_records, f, ensure_ascii=False, indent=2)
    print(f"Successfully saved to {out_path}!")

if __name__ == "__main__":
    build_all_c10()
