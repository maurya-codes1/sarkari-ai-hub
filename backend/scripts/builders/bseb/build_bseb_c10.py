# -*- coding: utf-8 -*-
"""
BSEB Class 10 Comprehensive Curriculum Bank Builder
Assembles all 9 primary subjects using modular generators with strict script isolation,
zero dummy options, and 100% authentic BSEB syllabus content.
9 Subjects x 280 Questions = 2,520 Questions Total.
"""

import json
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')

from c10.hindi_c10 import get_hindi_c10_questions
from c10.english_c10 import get_english_c10_questions
from c10.math_c10 import get_math_c10_questions
from c10.science_c10 import get_science_c10_questions
from c10.social_c10 import get_social_c10_questions
from c10.sanskrit_c10 import get_sanskrit_c10_questions
from c10.urdu_c10 import get_urdu_c10_questions
from c10.maithili_c10 import get_maithili_c10_questions
from c10.adv_math_c10 import get_adv_math_c10_questions

def main():
    print("Building BSEB Class 10 Modular Bank (9 Primary Subjects)...")
    
    generators = [
        ("Hindi (MIL हिन्दी - कोड 101)", get_hindi_c10_questions),
        ("English (कोड 113)", get_english_c10_questions),
        ("Mathematics (गणित - कोड 110)", get_math_c10_questions),
        ("Science (विज्ञान - कोड 112)", get_science_c10_questions),
        ("Social Science (सामाजिक विज्ञान - कोड 111)", get_social_c10_questions),
        ("Sanskrit (संस्कृत - कोड 105)", get_sanskrit_c10_questions),
        ("Urdu (उर्दू - कोड 103)", get_urdu_c10_questions),
        ("Maithili (मैथिली - कोड 102)", get_maithili_c10_questions),
        ("Advanced Mathematics (उच्च गणित - कोड 114)", get_adv_math_c10_questions)
    ]
    
    all_questions = []
    
    for name, gen_fn in generators:
        mcqs, subjs = gen_fn()
        print(f"  -> Generated {name}: {len(mcqs)} MCQs, {len(subjs)} Subjectives (Total: {len(mcqs) + len(subjs)})")
        assert len(mcqs) == 205, f"Expected 205 MCQs for {name}, got {len(mcqs)}"
        assert len(subjs) == 75, f"Expected 75 Subjectives for {name}, got {len(subjs)}"
        all_questions.extend(mcqs)
        all_questions.extend(subjs)
        
    print(f"\nTotal Class 10 Questions Generated: {len(all_questions)}")
    assert len(all_questions) == 2520, f"Expected 2520 total questions, got {len(all_questions)}"
    
    # Audit for dummy strings
    raw_json = json.dumps(all_questions, ensure_ascii=False)
    for forbidden in ["Option 1", "Option 2", "विकल्प 1", "विकल्प 1A", "विकल्प 2", "Accurate and verified", "प्रमाणिक उत्तर"]:
        count = raw_json.count(forbidden)
        if count > 0:
            print(f"WARNING / ERROR: Found {count} occurrences of '{forbidden}' in JSON!")
            raise ValueError(f"Forbidden dummy pattern detected: {forbidden}")
            
    print("Zero dummy options verified successfully.")
    
    out_dir = os.path.dirname(os.path.abspath(__file__))
    out_path = os.path.join(out_dir, "bseb_c10_bank.json")
    
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(all_questions, f, ensure_ascii=False, indent=2)
        
    print(f"Successfully wrote {len(all_questions)} questions to {out_path}")

if __name__ == "__main__":
    main()
