# -*- coding: utf-8 -*-
"""
UBSE Class 12 Commerce Master Builder
Compiles 6 Primary Class 12 Commerce Subjects (280 questions each = 205 MCQs + 75 Subjectives:
24 VSA [2m], 24 SA [3m], 12 CS [4m], 15 LA [5m])
Total = 1,680 Verified Curriculum Questions.
Zero dummy options. Deterministic shuffling. Strict script isolation.
"""

import json
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')

from c12_com.accounts_c12 import get_accounts_c12_questions
from c12_com.bst_c12 import get_bst_c12_questions
from c12_com.econ_c12 import get_econ_c12_questions
from c12_com.english_com_c12 import get_english_com_c12_questions
from c12_com.hindi_com_c12 import get_hindi_com_c12_questions
from c12_com.math_com_c12 import get_math_com_c12_questions

MODULE_GENERATORS = [
    ("ubse-accountancy-12", "Accountancy", get_accounts_c12_questions),
    ("ubse-business-12", "Business Studies", get_bst_c12_questions),
    ("ubse-economics-12", "Economics", get_econ_c12_questions),
    ("ubse-english-com-12", "English (Commerce)", get_english_com_c12_questions),
    ("ubse-hindi-com-12", "Hindi (Commerce)", get_hindi_com_c12_questions),
    ("ubse-math-com-12", "Business Mathematics", get_math_com_c12_questions)
]

def main():
    print("Building UBSE Class 12 Commerce Curriculum Bank (6 Primary Subjects)...")
    all_questions = []
    
    for sid, name, gen_func in MODULE_GENERATORS:
        mcqs, subjs = gen_func()
        print(f"  - {name} ({sid}): {len(mcqs)} MCQs + {len(subjs)} Subjectives = {len(mcqs) + len(subjs)} total")
        assert len(mcqs) == 205, f"{sid} MCQs count mismatch: {len(mcqs)}"
        assert len(subjs) == 75, f"{sid} Subjectives count mismatch: {len(subjs)}"
        all_questions.extend(mcqs)
        all_questions.extend(subjs)
        
    print(f"\nTotal Class 12 Commerce questions compiled: {len(all_questions)}")
    assert len(all_questions) == 1680, f"Expected 1680 total questions, got {len(all_questions)}"
    
    out_path = os.path.join(os.path.dirname(__file__), "ubse_c12_commerce_bank.json")
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(all_questions, f, ensure_ascii=False, indent=2)
        
    print(f" Successfully written {len(all_questions)} verified UBSE Class 12 Commerce questions to {out_path}.")

if __name__ == "__main__":
    main()
