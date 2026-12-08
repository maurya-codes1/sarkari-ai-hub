# -*- coding: utf-8 -*-
"""
BSEB Class 12 Science Comprehensive Bank Builder
Assembles all 7 primary Science stream subjects using modular generators with strict script isolation,
zero dummy options, and 100% authentic BSEB syllabus content.
7 Subjects x 280 Questions = 1,960 Questions Total.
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

def main():
    print("Building BSEB Class 12 Science Bank (7 Primary Subjects)...")
    
    generators = [
        ("Physics (भौतिकी - कोड 117)", get_physics_c12_questions),
        ("Chemistry (रसायन शास्त्र - कोड 118)", get_chemistry_c12_questions),
        ("Biology (जीव विज्ञान - कोड 119)", get_biology_c12_questions),
        ("Mathematics (गणित - कोड 121)", get_math_c12_questions),
        ("English (I.Sc. - कोड 105)", get_english_c12_questions),
        ("Hindi (I.Sc. हिन्दी - कोड 106)", get_hindi_c12_questions),
        ("Computer Science (I.Sc. - कोड 122)", get_cs_c12_questions)
    ]
    
    all_questions = []
    
    for name, gen_fn in generators:
        mcqs, subjs = gen_fn()
        print(f"  -> Generated {name}: {len(mcqs)} MCQs, {len(subjs)} Subjectives (Total: {len(mcqs) + len(subjs)})")
        assert len(mcqs) == 205, f"Expected 205 MCQs for {name}, got {len(mcqs)}"
        assert len(subjs) == 75, f"Expected 75 Subjectives for {name}, got {len(subjs)}"
        all_questions.extend(mcqs)
        all_questions.extend(subjs)
        
    print(f"\nTotal Class 12 Science Questions Generated: {len(all_questions)}")
    assert len(all_questions) == 1960, f"Expected 1960 total questions, got {len(all_questions)}"
    
    # Audit for dummy strings
    raw_json = json.dumps(all_questions, ensure_ascii=False)
    for forbidden in ["Option 1", "Option 2", "विकल्प 1", "विकल्प 1A", "विकल्प 2", "Accurate and verified", "प्रमाणिक उत्तर", "Authoritative Answer"]:
        count = raw_json.count(forbidden)
        if count > 0:
            print(f"WARNING / ERROR: Found {count} occurrences of '{forbidden}' in JSON!")
            raise ValueError(f"Forbidden dummy pattern detected: {forbidden}")
            
    print("Zero dummy options verified successfully.")
    
    out_dir = os.path.dirname(os.path.abspath(__file__))
    out_path = os.path.join(out_dir, "bseb_c12_science_bank.json")
    
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(all_questions, f, ensure_ascii=False, indent=2)
        
    print(f"Successfully wrote {len(all_questions)} questions to {out_path}")

if __name__ == "__main__":
    main()
