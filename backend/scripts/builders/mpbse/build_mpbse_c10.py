# -*- coding: utf-8 -*-
"""
MPBSE Class 10 Master Builder
Compiles 10 Primary Class 10 Subjects (280 questions each = 205 MCQs + 75 Subjectives:
24 VSA [2m], 24 SA [3m], 12 CS [4m], 15 LA [5m])
Total = 2,800 Verified Curriculum Questions.
Zero dummy options. Deterministic shuffling. Strict script isolation.
"""

import json
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')

PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../.."))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

from backend.scripts.builders.mpbse.c10.hindi_c10 import get_hindi_c10_questions
from backend.scripts.builders.mpbse.c10.english_c10 import get_english_c10_questions
from backend.scripts.builders.mpbse.c10.math_c10 import get_math_c10_questions
from backend.scripts.builders.mpbse.c10.science_c10 import get_science_c10_questions
from backend.scripts.builders.mpbse.c10.social_c10 import get_social_c10_questions
from backend.scripts.builders.mpbse.c10.sanskrit_c10 import get_sanskrit_c10_questions
from backend.scripts.builders.mpbse.c10.urdu_c10 import get_urdu_c10_questions
from backend.scripts.builders.mpbse.c10.punjabi_c10 import get_punjabi_c10_questions
from backend.scripts.builders.mpbse.c10.bengali_c10 import get_bengali_c10_questions
from backend.scripts.builders.mpbse.c10.marathi_c10 import get_marathi_c10_questions

MODULE_GENERATORS = [
    ("mpbse-hindi-spl-10", "Hindi Special", get_hindi_c10_questions),
    ("mpbse-english-spl-10", "English Special", get_english_c10_questions),
    ("mpbse-math-10", "Mathematics", get_math_c10_questions),
    ("mpbse-science-10", "Science", get_science_c10_questions),
    ("mpbse-social-10", "Social Science", get_social_c10_questions),
    ("mpbse-sanskrit-gen-10", "Sanskrit General", get_sanskrit_c10_questions),
    ("mpbse-urdu-gen-10", "Urdu General", get_urdu_c10_questions),
    ("mpbse-punjabi-10", "Punjabi", get_punjabi_c10_questions),
    ("mpbse-bengali-10", "Bengali", get_bengali_c10_questions),
    ("mpbse-marathi-10", "Marathi", get_marathi_c10_questions)
]

def main():
    print("Building MPBSE Class 10 Comprehensive Curriculum Bank (10 Primary Subjects)...")
    all_questions = []
    
    for sid, name, gen_func in MODULE_GENERATORS:
        mcqs, subjs = gen_func()
        print(f"  - {name} ({sid}): {len(mcqs)} MCQs + {len(subjs)} Subjectives = {len(mcqs) + len(subjs)} total")
        assert len(mcqs) == 205, f"{sid} MCQs count mismatch: {len(mcqs)}"
        assert len(subjs) == 75, f"{sid} Subjectives count mismatch: {len(subjs)}"
        all_questions.extend(mcqs)
        all_questions.extend(subjs)
        
    print(f"\nTotal Class 10 questions compiled: {len(all_questions)}")
    assert len(all_questions) == 2800, f"Expected 2800 total questions, got {len(all_questions)}"
    
    # Validation
    dummy_markers = ["Option 1", "Option 2", "विकल्प 1", "विकल्प 2", "प्रामाणिक उत्तर"]
    for q in all_questions:
        q_str = json.dumps(q, ensure_ascii=False)
        for marker in dummy_markers:
            if marker in q_str:
                raise ValueError(f"Dummy marker '{marker}' found in question {q['question_id']}")
                
    out_path = os.path.join(os.path.dirname(__file__), "mpbse_c10_bank.json")
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(all_questions, f, ensure_ascii=False, indent=2)
        
    print(f"✅ Successfully written {len(all_questions)} verified MPBSE Class 10 questions to {out_path}.")

if __name__ == "__main__":
    main()
