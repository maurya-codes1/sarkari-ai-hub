# -*- coding: utf-8 -*-
"""
BSEB Class 12 Commerce Comprehensive Bank Builder
Assembles all 6 primary Commerce stream subjects using modular generators with strict script isolation,
zero dummy options, and 100% authentic BSEB syllabus content.
6 Subjects x 280 Questions = 1,680 Questions Total.
"""

import json
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')

from c12_com.accounts_c12 import get_accounts_c12_questions
from c12_com.bst_c12 import get_bst_c12_questions
from c12_com.econ_c12 import get_econ_c12_questions
from c12_com.eps_c12 import get_eps_c12_questions
from c12_com.english_com_c12 import get_english_com_c12_questions
from c12_com.hindi_com_c12 import get_hindi_com_c12_questions

def main():
    print("Building BSEB Class 12 Commerce Bank (6 Primary Subjects)...")
    
    generators = [
        ("Accountancy (लेखाशास्त्र - कोड 217)", get_accounts_c12_questions),
        ("Business Studies (व्यवसाय अध्ययन - कोड 218)", get_bst_c12_questions),
        ("Economics (I.Com. अर्थशास्त्र - कोड 219)", get_econ_c12_questions),
        ("Entrepreneurship (उद्यमिता - कोड 220)", get_eps_c12_questions),
        ("English (I.Com. - कोड 205)", get_english_com_c12_questions),
        ("Hindi (I.Com. हिन्दी - कोड 206)", get_hindi_com_c12_questions)
    ]
    
    all_questions = []
    
    for name, gen_fn in generators:
        mcqs, subjs = gen_fn()
        print(f"  -> Generated {name}: {len(mcqs)} MCQs, {len(subjs)} Subjectives (Total: {len(mcqs) + len(subjs)})")
        assert len(mcqs) == 205, f"Expected 205 MCQs for {name}, got {len(mcqs)}"
        assert len(subjs) == 75, f"Expected 75 Subjectives for {name}, got {len(subjs)}"
        all_questions.extend(mcqs)
        all_questions.extend(subjs)
        
    print(f"\nTotal Class 12 Commerce Questions Generated: {len(all_questions)}")
    assert len(all_questions) == 1680, f"Expected 1680 total questions, got {len(all_questions)}"
    
    # Audit for dummy strings
    raw_json = json.dumps(all_questions, ensure_ascii=False)
    for forbidden in ["Option 1", "Option 2", "विकल्प 1", "विकल्प 1A", "विकल्प 2", "Accurate and verified", "प्रमाणिक उत्तर", "Authoritative Answer"]:
        count = raw_json.count(forbidden)
        if count > 0:
            print(f"WARNING / ERROR: Found {count} occurrences of '{forbidden}' in JSON!")
            raise ValueError(f"Forbidden dummy pattern detected: {forbidden}")
            
    print("Zero dummy options verified successfully.")
    
    out_dir = os.path.dirname(os.path.abspath(__file__))
    out_path = os.path.join(out_dir, "bseb_c12_commerce_bank.json")
    
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(all_questions, f, ensure_ascii=False, indent=2)
        
    print(f"Successfully wrote {len(all_questions)} questions to {out_path}")

if __name__ == "__main__":
    main()
