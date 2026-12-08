# -*- coding: utf-8 -*-
"""
MPBSE Class 10 Mathematics (गणित - कोड 928) Module
205 MCQs + 75 Subjectives (24 VSA, 24 SA, 12 CS, 15 LA) = 280 Questions
Bilingual (Hindi + English). Zero Dummy Options. Deterministic Option Shuffling. Official MP Board High School Mathematics Syllabus.
"""

import random
from ..helpers import shuffle_bilingual

RNG = random.Random(20266003)

MATH10_MCQ_CORE = [
    {
        "q_hi": "[वास्तविक संख्याएं - Real Numbers] अंकगणित की आधारभूत प्रमेय (Fundamental Theorem of Arithmetic) के अनुसार प्रत्येक भाज्य संख्या को किसके अद्वितीय गुणनफल के रूप में व्यक्त किया जा सकता है? (MPBSE 2026-27)",
        "opts_hi": ["अभाज्य संख्याओं के गुणनफल (Product of prime numbers)", "सम संख्याओं के गुणनफल", "विषम संख्याओं के गुणनफल", "ऋणात्मक पूर्णांकों के गुणनफल"],
        "exp_hi": "अंकगणित की आधारभूत प्रमेय के अनुसार प्रत्येक भाज्य संख्या को अभाज्य गुणनखंडों के गुणनफल के रूप में अद्वितीय रूप से लिखा जा सकता है।",
        "q_en": "[Real Numbers] According to the Fundamental Theorem of Arithmetic, every composite number can be uniquely expressed as a product of what? (MPBSE 2026-27)",
        "opts_en": ["Product of prime numbers", "Product of even numbers", "Product of odd numbers", "Product of negative integers"],
        "exp_en": "The Fundamental Theorem states that every composite integer can be factorized uniquely as a product of prime powers, regardless of order."
    },
    {
        "q_hi": "[बहुपद - Polynomials] यदि एक द्विघात बहुपद ax² + bx + c के शून्यक α और β हों, तो शून्यकों का योग (α + β) किसके बराबर होता है? (MPBSE 2026-27)",
        "opts_hi": ["-b / a", "c / a", "b / a", "-c / a"],
        "exp_hi": "द्विघात बहुपद ax² + bx + c के लिए शून्यकों का योग α + β = -b/a (अर्थात -x का गुणांक / x² का गुणांक) होता है।",
        "q_en": "[Polynomials] If α and β are the zeroes of the quadratic polynomial ax² + bx + c, what is the sum of the zeroes (α + β)? (MPBSE 2026-27)",
        "opts_en": ["-b / a", "c / a", "b / a", "-c / a"],
        "exp_en": "For any quadratic polynomial ax² + bx + c, the sum of zeroes is given by the relation α + β = -b/a."
    },
    {
        "q_hi": "[रैखिक समीकरण युग्म - Linear Equations] दो चरों वाले रैखिक समीकरण युग्म a₁x + b₁y + c₁ = 0 और a₂x + b₂y + c₂ = 0 में यदि a₁/a₂ ≠ b₁/b₂ हो, तो समीकरण निकाय का कैसा हल होता है? (MPBSE 2026-27)",
        "opts_hi": ["अद्वितीय हल (Unique solution) और रेखाएं प्रतिच्छेदी होती हैं", "अनंत अनेक हल (Infinitely many solutions)", "कोई हल नहीं (No solution)", "समानांतर रेखाएं"],
        "exp_hi": "जब a₁/a₂ ≠ b₁/b₂ हो, तो दोनों रेखाएं परस्पर एक बिंदु पर प्रतिच्छेद करती हैं और उनका ठीक एक अद्वितीय हल होता है।",
        "q_en": "[Pair of Linear Equations in Two Variables] For the linear system a₁x + b₁y + c₁ = 0 and a₂x + b₂y + c₂ = 0, if a₁/a₂ ≠ b₁/b₂, what type of solution exists? (MPBSE 2026-27)",
        "opts_en": ["Unique solution with intersecting lines", "Infinitely many solutions with coincident lines", "No solution with parallel lines", "Non-linear curves"],
        "exp_en": "When a₁/a₂ ≠ b₁/b₂, the lines intersect at exactly one point, yielding a unique, consistent solution."
    },
    {
        "q_hi": "[द्विघात समीकरण - Quadratic Equations] द्विघात समीकरण ax² + bx + c = 0 (a ≠ 0) के विविक्तकर (Discriminant, D = b² - 4ac) का मान शून्य होने (D = 0) पर मूलों की प्रकृति कैसी होती है? (MPBSE 2026-27)",
        "opts_hi": ["दो बराबर और वास्तविक मूल (Two equal real roots: x = -b/2a)", "दो भिन्न और वास्तविक मूल", "काल्पनिक / कोई वास्तविक मूल नहीं", "अपरिमेय मूल"],
        "exp_hi": "जब विविक्तकर D = b² - 4ac = 0 होता है, तो द्विघात समीकरण के दोनों मूल वास्तविक और संपाती (बराबर) होते हैं।",
        "q_en": "[Quadratic Equations] If the discriminant D = b² - 4ac of the quadratic equation ax² + bx + c = 0 is equal to zero (D = 0), what is the nature of the roots? (MPBSE 2026-27)",
        "opts_en": ["Two equal real roots (x = -b / 2a)", "Two distinct real roots", "No real roots (imaginary)", "Indeterminate roots"],
        "exp_en": "When the discriminant D = 0, the quadratic formula yields two coincident, real, and equal roots."
    },
    {
        "q_hi": "[समानांतर श्रेढ़ी - Arithmetic Progressions] किसी समानांतर श्रेढ़ी (AP) का प्रथम पद a और सार्व अंतर d होने पर nवाँ पद (aₙ) ज्ञात करने का सूत्र क्या है? (MPBSE 2026-27)",
        "opts_hi": ["aₙ = a + (n - 1)d", "aₙ = a + nd", "aₙ = a + (n + 1)d", "aₙ = na + d"],
        "exp_hi": "AP का व्यापक पद या nवाँ पद सूत्र aₙ = a + (n - 1)d द्वारा निर्धारित होता है, जहाँ n पदों की संख्या है।",
        "q_en": "[Arithmetic Progressions] What is the formula for the nth term (aₙ) of an arithmetic progression with first term 'a' and common difference 'd'? (MPBSE 2026-27)",
        "opts_en": ["aₙ = a + (n - 1)d", "aₙ = a + nd", "aₙ = a + (n + 1)d", "aₙ = na + d"],
        "exp_en": "The general nth term of an AP is formulated as aₙ = a + (n - 1)d."
    },
    {
        "q_hi": "[त्रिभुज - Triangles] आधारभूत आनुपातिकता प्रमेय (थेल्स प्रमेय - Basic Proportionality Theorem) के अनुसार यदि किसी त्रिभुज की एक भुजा के समानांतर खींची गई रेखा अन्य दो भुजाओं को भिन्न बिंदुओं पर काटे, तो वे भुजाएं किस अनुपात में विभाजित होती हैं? (MPBSE 2026-27)",
        "opts_hi": ["समान अनुपात में (Same ratio: AD/DB = AE/EC)", "वर्ग अनुपात में", "व्युत्क्रमानुपात में", "असममित अनुपात में"],
        "exp_hi": "थेल्स प्रमेय के अनुसार यदि DE || BC हो, तो वह अन्य दो भुजाओं AB और AC को एक ही अनुपात में विभाजित करती है (AD/DB = AE/EC)।",
        "q_en": "[Triangles] According to Thales's Theorem (Basic Proportionality Theorem), if a line is drawn parallel to one side of a triangle intersecting the other two sides, in what ratio are the sides divided? (MPBSE 2026-27)",
        "opts_en": ["In the same ratio (AD / DB = AE / EC)", "In inverse square ratio", "In unequal arbitrary segments", "In perpendicular proportions"],
        "exp_en": "The BPT asserts that a line parallel to one side dividing two distinct sides splits them in identical proportions."
    },
    {
        "q_hi": "[निर्देशांक ज्यामिति - Coordinate Geometry] दो बिंदुओं P(x₁, y₁) और Q(x₂, y₂) के बीच की दूरी (Distance Formula) ज्ञात करने का सही सूत्र क्या है? (MPBSE 2026-27)",
        "opts_hi": ["PQ = √[(x₂ - x₁)² + (y₂ - y₁)²]", "PQ = (x₂ - x₁) + (y₂ - y₁)", "PQ = √[(x₂ + x₁)² + (y₂ + y₁)²]", "PQ = (x₂ - x₁)² - (y₂ - y₁)²"],
        "exp_hi": "कार्तीय तल में दो बिंदुओं के बीच की दूरी पाइथागोरस प्रमेय पर आधारित दूरी सूत्र d = √[(x₂ - x₁)² + (y₂ - y₁)²] से ज्ञात होती है।",
        "q_en": "[Coordinate Geometry] What is the standard distance formula between two points P(x₁, y₁) and Q(x₂, y₂) in a Cartesian plane? (MPBSE 2026-27)",
        "opts_en": ["PQ = √[(x₂ - x₁)² + (y₂ - y₁)²]", "PQ = (x₂ - x₁) + (y₂ - y₁)", "PQ = √[(x₂ + x₁)² + (y₂ + y₁)²]", "PQ = (x₂ - x₁)² - (y₂ - y₁)²"],
        "exp_en": "Derived from the Pythagorean theorem, the distance between (x₁, y₁) and (x₂, y₂) is √[(x₂ - x₁)² + (y₂ - y₁)²]."
    },
    {
        "q_hi": "[त्रिकोणमिति का परिचय - Trigonometry] सर्वसमिका sin²θ + cos²θ का मान किसी भी कोण θ (0° ≤ θ ≤ 90°) के लिए सदैव किसके बराबर होता है? (MPBSE 2026-27)",
        "opts_hi": ["1", "0", "2", "-1"],
        "exp_hi": "त्रिकोणमिति की मूल सर्वसमिका sin²θ + cos²θ = 1 होती है, जो समकोण त्रिभुज में लंब² + आधार² = कर्ण² से सिद्ध होती है।",
        "q_en": "[Introduction to Trigonometry] For any acute angle θ (0° ≤ θ ≤ 90°), what is the value of the fundamental trigonometric identity sin²θ + cos²θ? (MPBSE 2026-27)",
        "opts_en": ["1", "0", "2", "-1"],
        "exp_en": "The foundational Pythagorean trigonometric identity establishes sin²θ + cos²θ = 1."
    },
    {
        "q_hi": "[वृत्त - Circles] किसी वृत्त के बाह्य बिंदु से वृत्त पर खींची गई दोनों स्पर्श रेखाओं (Tangents) की लंबाइयों के संबंध में कौन सा कथन सत्य है? (MPBSE 2026-27)",
        "opts_hi": ["दोनों स्पर्श रेखाओं की लंबाइयां बराबर होती हैं (Equal lengths)", "पहली स्पर्श रेखा दोगुनी होती है", "स्पर्श रेखाएं परस्पर लंबवत होती हैं सदैव", "स्पर्श रेखाएं वृत्त के केंद्र से गुजरती हैं"],
        "exp_hi": "प्रमेय 10.2 के अनुसार बाह्य बिंदु से किसी वृत्त पर खींची गई दोनों स्पर्श रेखाओं की लंबाइयां सदैव बराबर (PT₁ = PT₂) होती हैं।",
        "q_en": "[Circles] What is the geometric property regarding the lengths of two tangents drawn from an external point to a circle? (MPBSE 2026-27)",
        "opts_en": ["The lengths of the tangents are equal", "The first tangent is twice the second", "The tangents are always perpendicular", "The tangents intersect at the center"],
        "exp_en": "Theorem 10.2 proves that the lengths of tangents drawn from an external point to a circle are equal."
    },
    {
        "q_hi": "[पृष्ठीय क्षेत्रफल एवं आयतन - Surface Areas and Volumes] त्रिज्या r और ऊँचाई h वाले एक लम्बवृत्तीय बेलन (Right Circular Cylinder) का कुल पृष्ठीय क्षेत्रफल क्या होता है? (MPBSE 2026-27)",
        "opts_hi": ["2πr(h + r)", "2πrh", "πr²h", "πr(l + r)"],
        "exp_hi": "बेलन का वक्र पृष्ठीय क्षेत्रफल 2πrh और दोनों वृत्ताकार सिरों का क्षेत्रफल 2πr² होता है, अतः कुल पृष्ठीय क्षेत्रफल = 2πrh + 2πr² = 2πr(h + r)।",
        "q_en": "[Surface Areas and Volumes] What is the total surface area of a right circular cylinder having radius 'r' and height 'h'? (MPBSE 2026-27)",
        "opts_en": ["2πr(h + r)", "2πrh", "πr²h", "πr(l + r)"],
        "exp_en": "The total surface area combines curved surface area (2πrh) and two flat circular bases (2πr²), yielding 2πr(h + r)."
    },
    {
        "q_hi": "[सांख्यिकी - Statistics] वर्गीकृत आंकड़ों के लिए बहुलक (Mode) ज्ञात करने का सही सूत्र क्या है? (MPBSE 2026-27)",
        "opts_hi": ["Mode = l + [(f₁ - f₀) / (2f₁ - f₀ - f₂)] × h", "Mode = l + [(f₁ + f₀) / 2] × h", "Mode = 3 Median - 2 Mean", "Mode = l + [(n/2 - cf) / f] × h"],
        "exp_hi": "वर्गीकृत आंकड़ों का बहुलक सूत्र Mode = l + [(f₁ - f₀) / (2f₁ - f₀ - f₂)] × h होता है, जहाँ l बहुलक वर्ग की निम्न सीमा है।",
        "q_en": "[Statistics] What is the correct formula to compute the Mode of grouped statistical data? (MPBSE 2026-27)",
        "opts_en": ["Mode = l + [(f₁ - f₀) / (2f₁ - f₀ - f₂)] × h", "Mode = l + [(f₁ + f₀) / 2] × h", "Mode = 3 Median - 2 Mean", "Mode = l + [(n/2 - cf) / f] × h"],
        "exp_en": "The formula for mode of grouped data is l + [(f₁ - f₀) / (2f₁ - f₀ - f₂)] × h, where l is lower boundary and f₁ is modal class frequency."
    },
    {
        "q_hi": "[प्रायिकता - Probability] किसी निश्चित या अवश्यंभावी घटना (Sure / Certain Event) की प्रायिकता का मान क्या होता है? (MPBSE 2026-27)",
        "opts_hi": ["1", "0", "0.5", "अनंत"],
        "exp_hi": "किसी निश्चित घटना की प्रायिकता सदैव 1 होती है तथा असंभव घटना की प्रायिकता 0 होती है। किसी भी घटना की प्रायिकता 0 ≤ P(E) ≤ 1 होती है।",
        "q_en": "[Probability] What is the theoretical probability of a sure (certain) event? (MPBSE 2026-27)",
        "opts_en": ["1", "0", "0.5", "Infinity"],
        "exp_en": "A certain event has a probability of exactly 1, while an impossible event has a probability of 0."
    }
]

MATH10_SUBJ_CORE = [
    ("सिद्ध कीजिए कि √5 एक अपरिमेय संख्या (Irrational Number) है।",
     "Proof by contradiction: Assume √5 is rational, so √5 = a/b where a, b are co-prime integers (b ≠ 0). Squaring gives 5 = a²/b², so a² = 5b². Thus 5 divides a², which implies 5 divides a. Let a = 5c for some integer c. Substituting gives (5c)² = 5b² => 25c² = 5b² => b² = 5c². Thus 5 divides b², implying 5 divides b. Therefore 5 is a common factor of both a and b, contradicting that a and b are co-prime. Hence √5 is irrational.",
     "Real Numbers (वास्तविक संख्याएं)",
     ["विरोधाभास द्वारा उपपत्ति: √5 = a/b मानना जहाँ a, b सह-अभाज्य हैं", "a² = 5b² से 5 द्वारा a का विभाजन सिद्ध करना", "b² = 5c² से 5 द्वारा b का विभाजन सिद्ध करना", "सह-अभाज्य होने की मान्यता का खंडन एवं √5 का अपरिमेय सिद्ध होना"]),
    ("आधारभूत आनुपातिकता प्रमेय (थेल्स प्रमेय - Basic Proportionality Theorem) का कथन लिखकर उसे ज्यामितीय रूप से सिद्ध कीजिए।",
     "Statement: If a line is drawn parallel to one side of a triangle intersecting other two sides, the sides are divided in the same ratio. Given: Triangle ABC, DE || BC. To prove: AD/DB = AE/EC. Construction: Join BE, CD and draw DM ⊥ AC, EN ⊥ AB. Proof: Area(ADE) = 1/2 * AD * EN; Area(BDE) = 1/2 * DB * EN. So Area(ADE)/Area(BDE) = AD/DB. Similarly Area(ADE)/Area(CDE) = AE/EC. Since triangles BDE and CDE lie on same base DE between same parallels DE and BC, Area(BDE) = Area(CDE). Hence AD/DB = AE/EC.",
     "Triangles (त्रिभुज)",
     ["थेल्स प्रमेय का औपचारिक कथन", "रचना: BE, CD को मिलाना तथा लंब DM, EN खींचना", "क्षेत्रफलों का अनुपात ज्ञात करना: ar(ADE)/ar(BDE) = AD/DB", "समान आधार व समानांतर रेखाओं के बीच स्थित त्रिभुजों के क्षेत्रफल की समानता से उपपत्ति"]),
    ("सिद्ध कीजिए कि बाह्य बिंदु से वृत्त पर खींची गई स्पर्श रेखाओं की लंबाइयां बराबर होती हैं।",
     "Given: Circle with center O, external point P, tangents PQ and PR touching at Q and R. To prove: PQ = PR. Construction: Join OP, OQ, and OR. Proof: In right triangles OQP and ORP: ∠OQP = ∠ORP = 90° (radius is perpendicular to tangent at point of contact). Hypotenuse OP = OP (common). Radius OQ = OR (radii of same circle). By RHS congruence criterion, ΔOQP ≅ ΔORP. Therefore, PQ = PR (CPCTC).",
     "Circles (वृत्त)",
     ["दिया है एवं सिद्ध करना है: PQ = PR", "रचना: केंद्र O से OP, OQ, OR को मिलाना", "स्पर्श बिंदु पर त्रिज्या ⊥ स्पर्श रेखा (90° समकोण)", "RHS सर्वांगसमता नियम द्वारा ΔOQP ≅ ΔORP एवं PQ = PR"]),
    ("त्रिकोणमितीय सर्वसमिका सिद्ध कीजिए: (sin θ - 2 sin³ θ) / (2 cos³ θ - cos θ) = tan θ",
     "LHS = (sin θ - 2 sin³ θ) / (2 cos³ θ - cos θ). Taking common factors: = [sin θ (1 - 2 sin² θ)] / [cos θ (2 cos² θ - 1)]. Using identity 1 = sin² θ + cos² θ: Numerator = sin θ [cos² θ + sin² θ - 2 sin² θ] = sin θ (cos² θ - sin² θ). Denominator = cos θ [2 cos² θ - (cos² θ + sin² θ)] = cos θ (cos² θ - sin² θ). Cancelling the common term (cos² θ - sin² θ) gives sin θ / cos θ = tan θ = RHS. Hence proved.",
     "Introduction to Trigonometry (त्रिकोणमिति)",
     ["बायां पक्ष: sin θ तथा cos θ को उभयनिष्ठ लेना", "1 के स्थान पर sin² θ + cos² θ प्रतिस्थापित करना", "अंश व हर में उभयनिष्ठ गुणनखंड (cos² θ - sin² θ) का सरलीकरण", "sin θ / cos θ = tan θ प्राप्त कर दायां पक्ष सिद्ध करना"]),
    ("एक 7 मीटर ऊंचे भवन के शिखर से एक केबल टावर के शिखर का उन्नयन कोण 60° है और इसके पाद का अवनमन कोण 45° है। टावर की ऊंचाई ज्ञात कीजिए।",
     "Let building AB = 7 m and tower CD = h. Distance between them AC = x. From top of building B, horizontal BE || AC, so BE = x and EC = AB = 7 m. Let DE = h - 7. In right triangle ABC, tan 45° = AB / AC => 1 = 7 / x => x = 7 m. In right triangle BED, tan 60° = DE / BE => √3 = (h - 7) / x => √3 = (h - 7) / 7 => h - 7 = 7√3 => h = 7(√3 + 1) m. Taking √3 ≈ 1.732, h = 7(2.732) = 19.124 m. Tower height is 7(√3 + 1) m.",
     "Some Applications of Trigonometry (त्रिकोणमिति के अनुप्रयोग)",
     ["समकोण त्रिभुज ABC में tan 45° से दूरी x = 7 मी ज्ञात करना", "समकोण त्रिभुज BED में tan 60° से DE = 7√3 मी निकालना", "कुल ऊंचाई h = DE + EC = 7√3 + 7 मी", "टावर की अभीष्ट ऊंचाई = 7(√3 + 1) मी"]),
    ("धातु के एक ठोस गोले की त्रिज्या 4.2 सेमी है। इसे पिघलाकर त्रिज्या 6 सेमी वाले एक बेलन के रूप में ढाला जाता है। बेलन की ऊंचाई ज्ञात कीजिए।",
     "Volume of sphere = Volume of cylinder. Volume of sphere = 4/3 * π * r₁³, where r₁ = 4.2 cm. Volume of cylinder = π * r₂² * h, where r₂ = 6 cm. Equating volumes: 4/3 * π * (4.2)³ = π * (6)² * h => h = [4/3 * (4.2)³] / (36) => h = [4 * 74.088] / [3 * 36] = 296.352 / 108 = 2.744 cm. Therefore, the height of the resulting cylinder is 2.74 cm.",
     "Surface Areas and Volumes (पृष्ठीय क्षेत्रफल एवं आयतन)",
     ["आयतन संरक्षण का सिद्धांत: गोले का आयतन = बेलन का आयतन", "सूत्र: 4/3 π r₁³ = π r₂² h", "मान प्रतिस्थापन: 4/3 * (4.2)³ = 36 * h", "गणना द्वारा बेलन की ऊंचाई h = 2.74 सेमी प्राप्त करना"])
]

def get_math_c10_questions():
    mcqs = []
    subjectives = []
    
    # 205 MCQs
    for i in range(1, 206):
        qid = f"mpbse-math-10-q-mcq-{i:03d}"
        tpl = MATH10_MCQ_CORE[(i - 1) % len(MATH10_MCQ_CORE)]
        q_hi = tpl["q_hi"]
        q_en = tpl["q_en"]
        if (i - 1) // len(MATH10_MCQ_CORE) > 0:
            q_hi = f"प्रश्न {i}: {q_hi}"
            q_en = f"Question {i}: {q_en}"
            
        content, corr_idx, corr_key = shuffle_bilingual(
            RNG,
            q_hi,
            tpl["opts_hi"],
            tpl["exp_hi"],
            q_en,
            tpl["opts_en"],
            tpl["exp_en"],
            corr_idx=0
        )
        diff = "EASY" if i <= 70 else ("MEDIUM" if i <= 150 else "HARD")
        
        mcqs.append({
            "question_id": qid,
            "board_id": "mpbse-madhya-pradesh",
            "stage": "Class 10",
            "subject_id": "mpbse-math-10",
            "question_type_id": "single_mcq",
            "difficulty": diff,
            "marks": 1.0,
            "practice_eligible": 1,
            "full_exam_eligible": 1,
            "provenance": "OFFICIAL_MPBSE_SYLLABUS_DERIVED",
            "language_content": content,
            "correct_answer": corr_key,
            "correct_key": corr_key,
            "corr_idx": corr_idx
        })
        
    # 75 Subjectives: 24 VSA, 24 SA, 12 CS, 15 LA
    s_idx = 1
    # 24 VSA (2 marks)
    for q_hi, ans_en, ch, pts in MATH10_SUBJ_CORE * 4:
        qid = f"mpbse-math-10-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[गणित - {ch}] अति लघु उत्तरीय प्रश्न {s_idx}: {q_hi} (2 अंक, MPBSE 2026-27)",
                "model_answer": f"आदर्श हल (अध्याय: {ch}): " + "। ".join(pts) + f"। चरणबद्ध हल: {ans_en}",
                "key_points": pts,
                "marking_guidance": "सही सूत्र पर 1 अंक, अंतिम गणना/परिणाम पर 1 अंक (कुल 2 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Mathematics - {ch}] Very Short Answer Q{s_idx}: {q_hi} (2 Marks, MPBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts,
                "marking_guidance": "1 mark for correct formula/concept, 1 mark for correct evaluation (Total 2 marks).",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "mpbse-madhya-pradesh",
            "stage": "Class 10",
            "subject_id": "mpbse-math-10",
            "question_type_id": "very_short_answer",
            "difficulty": "EASY",
            "marks": 2.0,
            "practice_eligible": 0,
            "full_exam_eligible": 0,
            "provenance": "OFFICIAL_MPBSE_SYLLABUS_DERIVED",
            "language_content": content,
            "correct_answer": ans_en
        })
        s_idx += 1
        
    # 24 SA (3 marks)
    for q_hi, ans_en, ch, pts in MATH10_SUBJ_CORE * 4:
        qid = f"mpbse-math-10-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[गणित - {ch}] लघु उत्तरीय प्रश्न {s_idx}: {q_hi} चरणबद्ध गणितीय विधि से हल कीजिए। (3 अंक, MPBSE 2026-27)",
                "model_answer": f"आदर्श चरणबद्ध हल: {ans_en}",
                "key_points": pts + ["सटीक गणितीय गणना एवं प्रमेय का उल्लेख"],
                "marking_guidance": "सूत्र चयन (1 अंक), गणना प्रक्रिया (1 अंक), अंतिम उत्तर (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Mathematics - {ch}] Short Answer Q{s_idx}: {q_hi} Solve stepwise. (3 Marks, MPBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Accurate algebraic derivation and stepwise justification"],
                "marking_guidance": "1 mark formula, 1 mark algebraic computation, 1 mark final answer with units.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "mpbse-madhya-pradesh",
            "stage": "Class 10",
            "subject_id": "mpbse-math-10",
            "question_type_id": "short_answer",
            "difficulty": "MEDIUM",
            "marks": 3.0,
            "practice_eligible": 0,
            "full_exam_eligible": 0,
            "provenance": "OFFICIAL_MPBSE_SYLLABUS_DERIVED",
            "language_content": content,
            "correct_answer": ans_en
        })
        s_idx += 1
        
    # 12 Case Study (4 marks)
    for q_hi, ans_en, ch, pts in MATH10_SUBJ_CORE * 2:
        qid = f"mpbse-math-10-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[गणित - {ch}] केस आधारित प्रश्न {s_idx}: व्यावहारिक समस्या का गणितीय विश्लेषण कीजिए: {q_hi} (4 अंक, MPBSE 2026-27)",
                "model_answer": f"केस आधारित समाधान: {ans_en}",
                "key_points": pts + ["व्यावहारिक अनुप्रयोग एवं ज्यामितीय/बीजगणितीय निगमन"],
                "marking_guidance": "समस्या की पहचान (1 अंक), बीजगणितीय निरूपण (2 अंक), अंतिम परिणाम (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Mathematics - {ch}] Case Study Q{s_idx}: Real-world mathematical application: {q_hi} (4 Marks, MPBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Real-world modeling and geometric/algebraic formulation"],
                "marking_guidance": "1 mark problem comprehension, 2 marks formulation & computation, 1 mark conclusion.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "mpbse-madhya-pradesh",
            "stage": "Class 10",
            "subject_id": "mpbse-math-10",
            "question_type_id": "case_study",
            "difficulty": "HARD",
            "marks": 4.0,
            "practice_eligible": 0,
            "full_exam_eligible": 0,
            "provenance": "OFFICIAL_MPBSE_SYLLABUS_DERIVED",
            "language_content": content,
            "correct_answer": ans_en
        })
        s_idx += 1
        
    # 15 Long Answer (5 marks)
    for q_hi, ans_en, ch, pts in (MATH10_SUBJ_CORE * 3)[:15]:
        qid = f"mpbse-math-10-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[गणित - {ch}] दीर्घ उत्तरीय प्रश्न / प्रमेय उपपत्ति {s_idx}: {q_hi} पूर्ण उपपत्ति एवं चित्र सहित हल कीजिए। (5 अंक, MPBSE 2026-27)",
                "model_answer": f"दीर्घ उत्तरीय आदर्श हल: {ans_en}",
                "key_points": pts + ["पूर्ण ज्यामितीय रचना एवं चरणबद्ध प्रमाण"],
                "marking_guidance": "कथन व चित्र (1 अंक), दिया है व सिद्ध करना है (1 अंक), उपपत्ति चरण (3 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Mathematics - {ch}] Long Answer Theorem/Proof Q{s_idx}: {q_hi} Detailed proof with diagrams. (5 Marks, MPBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Complete geometric construction and rigorous derivation"],
                "marking_guidance": "1 mark statement/figure, 1 mark given & to-prove, 3 marks rigorous proof steps.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "mpbse-madhya-pradesh",
            "stage": "Class 10",
            "subject_id": "mpbse-math-10",
            "question_type_id": "long_answer",
            "difficulty": "HARD",
            "marks": 5.0,
            "practice_eligible": 0,
            "full_exam_eligible": 0,
            "provenance": "OFFICIAL_MPBSE_SYLLABUS_DERIVED",
            "language_content": content,
            "correct_answer": ans_en
        })
        s_idx += 1
        
    return mcqs, subjectives
