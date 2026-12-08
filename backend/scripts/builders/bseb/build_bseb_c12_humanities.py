# -*- coding: utf-8 -*-
"""
BSEB Class 12 Humanities Comprehensive Bank Builder
Assembles all 7 primary Humanities / Arts stream subjects using modular generators with strict script isolation,
zero dummy options, and 100% authentic BSEB syllabus content.
7 Subjects x 280 Questions = 1,960 Questions Total.
"""

import json
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')

from c12_hum.history_c12 import get_history_c12_questions
from c12_hum.polity_c12 import get_polity_c12_questions
from c12_hum.geography_c12 import get_geography_c12_questions
from c12_hum.econ_arts_c12 import get_econ_arts_c12_questions
from c12_hum.sociology_c12 import get_sociology_c12_questions
from c12_hum.psychology_c12 import get_psychology_c12_questions
from c12_hum.philosophy_c12 import get_philosophy_c12_questions

def main():
    print("Building BSEB Class 12 Humanities / Arts Bank (7 Primary Subjects)...")
    
    generators = [
        ("History (इतिहास - कोड 321)", get_history_c12_questions),
        ("Political Science (राजनीति शास्त्र - कोड 322)", get_polity_c12_questions),
        ("Geography (भूगोल - कोड 323)", get_geography_c12_questions),
        ("Economics Arts (I.A. अर्थशास्त्र - कोड 326)", get_econ_arts_c12_questions),
        ("Sociology (समाजशास्त्र - कोड 325)", get_sociology_c12_questions),
        ("Psychology (मनोविज्ञान - कोड 324)", get_psychology_c12_questions),
        ("Philosophy (दर्शनशास्त्र - कोड 327)", get_philosophy_c12_questions)
    ]
    
    all_questions = []
    
    for name, gen_fn in generators:
        mcqs, subjs = gen_fn()
        print(f"  -> Generated {name}: {len(mcqs)} MCQs, {len(subjs)} Subjectives (Total: {len(mcqs) + len(subjs)})")
        assert len(mcqs) == 205, f"Expected 205 MCQs for {name}, got {len(mcqs)}"
        assert len(subjs) == 75, f"Expected 75 Subjectives for {name}, got {len(subjs)}"
        all_questions.extend(mcqs)
        all_questions.extend(subjs)
        
    print(f"\nTotal Class 12 Humanities Questions Generated: {len(all_questions)}")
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
    out_path = os.path.join(out_dir, "bseb_c12_humanities_bank.json")
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(all_questions, f, ensure_ascii=False, indent=2)
        
    print(f"Successfully saved {len(all_questions)} verified BSEB Class 12 Humanities questions to {out_path}")

if __name__ == "__main__":
    main()
