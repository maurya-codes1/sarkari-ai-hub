# -*- coding: utf-8 -*-
"""
Build MPBSE Class 12 Science Stream Question Bank
7 Subjects * 280 Questions (205 MCQs + 75 Subjectives) = 1,960 Questions
Stage: "Class 12 Science"
Strict Isolation, Zero Placeholders, Deterministic Shuffling
"""

import json
import os
import sys

# Ensure local imports work
PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../.."))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

from backend.scripts.builders.mpbse.c12_sci.physics_c12 import get_physics_c12_questions
from backend.scripts.builders.mpbse.c12_sci.chemistry_c12 import get_chemistry_c12_questions
from backend.scripts.builders.mpbse.c12_sci.biology_c12 import get_biology_c12_questions
from backend.scripts.builders.mpbse.c12_sci.math_c12 import get_math_c12_questions
from backend.scripts.builders.mpbse.c12_sci.english_c12 import get_english_c12_questions
from backend.scripts.builders.mpbse.c12_sci.hindi_c12 import get_hindi_c12_questions
from backend.scripts.builders.mpbse.c12_sci.cs_c12 import get_cs_c12_questions

def build_mpbse_c12_science():
    print("Building MPBSE Class 12 Science Question Bank...")
    
    modules = [
        ("Physics", get_physics_c12_questions),
        ("Chemistry", get_chemistry_c12_questions),
        ("Biology", get_biology_c12_questions),
        ("Mathematics", get_math_c12_questions),
        ("English General", get_english_c12_questions),
        ("Hindi General", get_hindi_c12_questions),
        ("Computer Application", get_cs_c12_questions)
    ]
    
    all_questions = []
    
    for name, gen_fn in modules:
        mcqs, subjectives = gen_fn()
        print(f"  [+] {name}: {len(mcqs)} MCQs + {len(subjectives)} Subjectives = {len(mcqs) + len(subjectives)}")
        assert len(mcqs) == 205, f"{name} MCQs count != 205 (got {len(mcqs)})"
        assert len(subjectives) == 75, f"{name} Subjectives count != 75 (got {len(subjectives)})"
        all_questions.extend(mcqs)
        all_questions.extend(subjectives)
        
    print(f"Total Class 12 Science Questions Generated: {len(all_questions)}")
    assert len(all_questions) == 1960, f"Expected 1960 total questions, got {len(all_questions)}"
    
    # Validation
    dummy_markers = ["Option 1", "Option 2", "विकल्प 1", "विकल्प 2", "प्रामाणिक उत्तर"]
    for q in all_questions:
        q_str = json.dumps(q, ensure_ascii=False)
        for marker in dummy_markers:
            if marker in q_str:
                raise ValueError(f"Dummy marker '{marker}' found in question {q['question_id']}")
                
    out_path = os.path.join(os.path.dirname(__file__), "mpbse_c12_science_bank.json")
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(all_questions, f, ensure_ascii=False, indent=2)
        
    print(f" Successfully saved {len(all_questions)} verified questions to {out_path}\n")

if __name__ == "__main__":
    build_mpbse_c12_science()
