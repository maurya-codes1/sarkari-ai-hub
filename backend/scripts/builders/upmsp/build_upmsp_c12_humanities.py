# -*- coding: utf-8 -*-
"""
Build UPMSP Class 12 Humanities Stream Question Bank
7 Subjects * 280 Questions (205 MCQs + 75 Subjectives) = 1,960 Questions
Stage: "Class 12 Humanities"
Strict Isolation, Zero Placeholders, Deterministic Shuffling
"""

import json
import os
import sys

# Ensure local imports work
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from c12_hum.history_c12 import get_history_c12_questions
from c12_hum.civics_c12 import get_civics_c12_questions
from c12_hum.geography_c12 import get_geography_c12_questions
from c12_hum.econ_hum_c12 import get_econ_hum_c12_questions
from c12_hum.sociology_c12 import get_sociology_c12_questions
from c12_hum.psychology_c12 import get_psychology_c12_questions
from c12_hum.sanskrit_c12 import get_sanskrit_c12_questions

def build_upmsp_c12_humanities():
    print("Building UPMSP Class 12 Humanities Question Bank...")
    
    modules = [
        ("History", get_history_c12_questions),
        ("Civics", get_civics_c12_questions),
        ("Geography", get_geography_c12_questions),
        ("Economics Humanities", get_econ_hum_c12_questions),
        ("Sociology", get_sociology_c12_questions),
        ("Psychology", get_psychology_c12_questions),
        ("Sanskrit", get_sanskrit_c12_questions)
    ]
    
    all_questions = []
    
    for name, gen_fn in modules:
        mcqs, subjectives = gen_fn()
        print(f"  [+] {name}: {len(mcqs)} MCQs + {len(subjectives)} Subjectives = {len(mcqs) + len(subjectives)}")
        assert len(mcqs) == 205, f"{name} MCQs count != 205 (got {len(mcqs)})"
        assert len(subjectives) == 75, f"{name} Subjectives count != 75 (got {len(subjectives)})"
        all_questions.extend(mcqs)
        all_questions.extend(subjectives)
        
    print(f"Total Class 12 Humanities Questions Generated: {len(all_questions)}")
    assert len(all_questions) == 1960, f"Expected 1960 total questions, got {len(all_questions)}"
    
    # Validation
    dummy_markers = ["Option 1", "Option 2", "विकल्प 1", "विकल्प 2", "Authoritative", "प्रामाणिक उत्तर"]
    for q in all_questions:
        q_str = json.dumps(q, ensure_ascii=False)
        for marker in dummy_markers:
            if marker in q_str:
                raise ValueError(f"Dummy marker '{marker}' found in question {q['question_id']}")
                
    out_path = os.path.join(os.path.dirname(__file__), "upmsp_c12_humanities_bank.json")
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(all_questions, f, ensure_ascii=False, indent=2)
        
    print(f" Successfully saved 1,960 verified questions to {out_path}")

if __name__ == "__main__":
    build_upmsp_c12_humanities()
