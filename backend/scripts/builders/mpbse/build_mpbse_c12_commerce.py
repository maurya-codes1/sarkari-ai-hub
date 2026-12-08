# -*- coding: utf-8 -*-
"""
Build MPBSE Class 12 Commerce Stream Question Bank
6 Subjects * 280 Questions (205 MCQs + 75 Subjectives) = 1,680 Questions
Stage: "Class 12 Commerce"
Strict Isolation, Zero Placeholders, Deterministic Shuffling
"""

import json
import os
import sys

# Ensure local imports work
PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../.."))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

from backend.scripts.builders.mpbse.c12_com.accounts_c12 import get_accounts_c12_questions
from backend.scripts.builders.mpbse.c12_com.bst_c12 import get_bst_c12_questions
from backend.scripts.builders.mpbse.c12_com.econ_c12 import get_econ_c12_questions
from backend.scripts.builders.mpbse.c12_com.math_com_c12 import get_math_com_c12_questions
from backend.scripts.builders.mpbse.c12_com.english_com_c12 import get_english_com_c12_questions
from backend.scripts.builders.mpbse.c12_com.hindi_com_c12 import get_hindi_com_c12_questions

def build_mpbse_c12_commerce():
    print("Building MPBSE Class 12 Commerce Question Bank...")
    
    modules = [
        ("Book Keeping and Accountancy", get_accounts_c12_questions),
        ("Business Studies", get_bst_c12_questions),
        ("Economics", get_econ_c12_questions),
        ("Business Mathematics", get_math_com_c12_questions),
        ("English Commerce", get_english_com_c12_questions),
        ("Hindi General Commerce", get_hindi_com_c12_questions)
    ]
    
    all_questions = []
    
    for name, gen_fn in modules:
        mcqs, subjectives = gen_fn()
        print(f"  [+] {name}: {len(mcqs)} MCQs + {len(subjectives)} Subjectives = {len(mcqs) + len(subjectives)}")
        assert len(mcqs) == 205, f"{name} MCQs count != 205 (got {len(mcqs)})"
        assert len(subjectives) == 75, f"{name} Subjectives count != 75 (got {len(subjectives)})"
        all_questions.extend(mcqs)
        all_questions.extend(subjectives)
        
    print(f"Total Class 12 Commerce Questions Generated: {len(all_questions)}")
    assert len(all_questions) == 1680, f"Expected 1680 total questions, got {len(all_questions)}"
    
    # Validation
    dummy_markers = ["Option 1", "Option 2", "विकल्प 1", "विकल्प 2", "प्रामाणिक उत्तर"]
    for q in all_questions:
        q_str = json.dumps(q, ensure_ascii=False)
        for marker in dummy_markers:
            if marker in q_str:
                raise ValueError(f"Dummy marker '{marker}' found in question {q['question_id']}")
                
    out_path = os.path.join(os.path.dirname(__file__), "mpbse_c12_commerce_bank.json")
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(all_questions, f, ensure_ascii=False, indent=2)
        
    print(f" Successfully saved 1,680 verified questions to {out_path}\n")

if __name__ == "__main__":
    build_mpbse_c12_commerce()
