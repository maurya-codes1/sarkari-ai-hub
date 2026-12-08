# -*- coding: utf-8 -*-
"""
UBSE Class 12 Science Master Builder
Compiles 7 Primary Class 12 Science Subjects (280 questions each = 205 MCQs + 75 Subjectives:
24 VSA [2m], 24 SA [3m], 12 CS [4m], 15 LA [5m])
Total = 1,960 Verified Curriculum Questions.
Zero dummy options. Deterministic shuffling. Strict script isolation.
"""

import json
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')

from c12_sci.physics_c12 import get_physics_c12_questions
from c12_sci.chemistry_c12 import get_chemistry_c12_questions
from c12_sci.biology_c12 import get_biology_c12_questions
from c12_sci.math_c12 import get_math_c12_questions
from c12_sci.english_c12 import get_english_c12_questions
from c12_sci.hindi_c12 import get_hindi_c12_questions
from c12_sci.cs_c12 import get_cs_c12_questions

MODULE_GENERATORS = [
    ("ubse-physics-12", "Physics", get_physics_c12_questions),
    ("ubse-chemistry-12", "Chemistry", get_chemistry_c12_questions),
    ("ubse-biology-12", "Biology", get_biology_c12_questions),
    ("ubse-math-12", "Mathematics", get_math_c12_questions),
    ("ubse-english-12", "English Core", get_english_c12_questions),
    ("ubse-hindi-12", "Hindi Core", get_hindi_c12_questions),
    ("ubse-cs-12", "Computer Science", get_cs_c12_questions)
]

def main():
    print("Building UBSE Class 12 Science Curriculum Bank (7 Primary Subjects)...")
    all_questions = []
    
    for sid, name, gen_func in MODULE_GENERATORS:
        mcqs, subjs = gen_func()
        print(f"  - {name} ({sid}): {len(mcqs)} MCQs + {len(subjs)} Subjectives = {len(mcqs) + len(subjs)} total")
        assert len(mcqs) == 205, f"{sid} MCQs count mismatch: {len(mcqs)}"
        assert len(subjs) == 75, f"{sid} Subjectives count mismatch: {len(subjs)}"
        all_questions.extend(mcqs)
        all_questions.extend(subjs)
        
    print(f"\nTotal Class 12 Science questions compiled: {len(all_questions)}")
    assert len(all_questions) == 1960, f"Expected 1960 total questions, got {len(all_questions)}"
    
    out_path = os.path.join(os.path.dirname(__file__), "ubse_c12_science_bank.json")
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(all_questions, f, ensure_ascii=False, indent=2)
        
    print(f" Successfully written {len(all_questions)} verified UBSE Class 12 Science questions to {out_path}.")

if __name__ == "__main__":
    main()
