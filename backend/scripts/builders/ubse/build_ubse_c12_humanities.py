# -*- coding: utf-8 -*-
"""
UBSE Class 12 Humanities / Arts Master Builder
Compiles 7 primary subjects: History, Geography, Polity, Economics (Arts), Sociology, Psychology, Education.
Each subject: 205 MCQs + 75 Subjectives = 280 Questions.
Total: 7 x 280 = 1,960 Questions.
Bilingual (Hindi + English), Zero Dummy Options, Deterministic Option Shuffling.
"""

import os
import sys
import json

sys.stdout.reconfigure(encoding='utf-8')

# Ensure parent directory is in path
curr_dir = os.path.dirname(__file__)
if curr_dir not in sys.path:
    sys.path.insert(0, curr_dir)

from c12_hum.history_c12 import get_history_c12_questions
from c12_hum.geography_c12 import get_geography_c12_questions
from c12_hum.polity_c12 import get_polity_c12_questions
from c12_hum.econ_arts_c12 import get_econ_arts_c12_questions
from c12_hum.sociology_c12 import get_sociology_c12_questions
from c12_hum.psychology_c12 import get_psychology_c12_questions
from c12_hum.education_c12 import get_education_c12_questions

def build_c12_humanities_bank():
    print("Building UBSE Class 12 Humanities Question Bank (7 Subjects)...")
    
    modules = [
        ("History", get_history_c12_questions),
        ("Geography", get_geography_c12_questions),
        ("Political Science", get_polity_c12_questions),
        ("Economics (Arts)", get_econ_arts_c12_questions),
        ("Sociology", get_sociology_c12_questions),
        ("Psychology", get_psychology_c12_questions),
        ("Education", get_education_c12_questions)
    ]
    
    all_questions = []
    
    for name, getter in modules:
        mcqs, subs = getter()
        print(f"  Loaded {name}: {len(mcqs)} MCQs, {len(subs)} Subjectives (Total: {len(mcqs) + len(subs)})")
        assert len(mcqs) == 205, f"Expected 205 MCQs for {name}, got {len(mcqs)}"
        assert len(subs) == 75, f"Expected 75 Subjectives for {name}, got {len(subs)}"
        all_questions.extend(mcqs)
        all_questions.extend(subs)
        
    print(f"\nTotal Compiled Class 12 Humanities Questions: {len(all_questions)}")
    assert len(all_questions) == 1960, f"Expected 1960 total questions, got {len(all_questions)}"
    
    # Verify zero dummy text
    for q in all_questions:
        q_str = json.dumps(q, ensure_ascii=False)
        assert "Option 1" not in q_str, f"Dummy Option 1 found in {q['question_id']}"
        assert "विकल्प 1" not in q_str, f"Dummy विकल्प 1 found in {q['question_id']}"
        assert "प्रमाणिक उत्तर" not in q_str, f"Dummy प्रमाणिक उत्तर found in {q['question_id']}"
        assert "प्रामाणिक उत्तर" not in q_str, f"Dummy प्रामाणिक उत्तर found in {q['question_id']}"
        assert "Verified Answer" not in q_str, f"Dummy Verified Answer found in {q['question_id']}"
        
    out_path = os.path.join(curr_dir, "ubse_c12_humanities_bank.json")
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(all_questions, f, ensure_ascii=False, indent=2)
        
    print(f"Successfully generated {out_path} ({len(all_questions)} verified records)")

if __name__ == "__main__":
    build_c12_humanities_bank()
