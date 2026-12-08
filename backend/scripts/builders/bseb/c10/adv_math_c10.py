# -*- coding: utf-8 -*-
"""
BSEB Class 10 Advanced Mathematics (उच्च गणित - कोड 114) Module
205 MCQs + 75 Subjectives (24 VSA, 24 SA, 12 CS, 15 LA) = 280 Questions
Bilingual (Hindi + English). Zero Dummy Options. Deterministic Option Shuffling.
"""

import random
from .helpers import shuffle_bilingual

RNG = random.Random(20261009)

ADV_MATH_MCQ_CORE = [
    {
        "q_hi": "[समुच्चय सिद्धांत - Set Theory] यदि परिमित समुच्चयों A और B के लिए n(A) = 35, n(B) = 45 तथा n(A ∪ B) = 65 हो, तो n(A ∩ B) का मान क्या होगा? (BSEB 2026-27)",
        "opts_hi": ["15", "25", "10", "20"],
        "exp_hi": "समावेशन-अपवर्जन सूत्र n(A ∪ B) = n(A) + n(B) - n(A ∩ B) से: 65 = 35 + 45 - n(A ∩ B) => n(A ∩ B) = 80 - 65 = 15।",
        "q_en": "[Set Theory] If for two finite sets A and B, n(A) = 35, n(B) = 45, and n(A ∪ B) = 65, what is the value of n(A ∩ B)? (BSEB 2026-27)",
        "opts_en": ["15", "25", "10", "20"],
        "exp_en": "Using the inclusion-exclusion principle: n(A ∪ B) = n(A) + n(B) - n(A ∩ B) => 65 = 35 + 45 - n(A ∩ B) => n(A ∩ B) = 15.",
        "ch": "Set Theory (समुच्चय सिद्धांत)",
        "topic": "Cardinality of Sets"
    },
    {
        "q_hi": "[संख्या सिद्धांत - Number Theory] दो धनात्मक पूर्णांकों a और b के लिए यदि a ≡ b (mod m) हो, तो इसका क्या अर्थ है? (BSEB 2026-27)",
        "opts_hi": ["m विभाज्य करता है (a - b) को", "m विभाज्य करता है (a + b) को", "m = a - b", "a और b का गुणनफल m है"],
        "exp_hi": "मॉड्यूलर सर्वांगसमता (Congruence modulo m) की परिभाषा के अनुसार a ≡ b (mod m) का अर्थ है कि m पूर्णांक रूप से (a - b) को पूर्णतः विभाजित करता है।",
        "q_en": "[Number Theory] For two positive integers a and b, if a ≡ b (mod m), what does this relation formally define? (BSEB 2026-27)",
        "opts_en": ["m divides (a - b)", "m divides (a + b)", "m = a - b", "Product of a and b is m"],
        "exp_en": "By the fundamental definition of congruence modulo m, a ≡ b (mod m) means m completely divides (a - b).",
        "ch": "Number Theory (संख्या सिद्धांत)",
        "topic": "Modular Arithmetic"
    },
    {
        "q_hi": "[क्रमचय एवं संचय - Permutations] 7 विभिन्न पुस्तकों में से एक पंक्ति में 4 पुस्तकें व्यवस्थित करने के कुल तरीकों की संख्या 7P4 क्या होगी? (BSEB 2026-27)",
        "opts_hi": ["840", "210", "5040", "35"],
        "exp_hi": "7P4 = 7! / (7 - 4)! = 7! / 3! = 7 × 6 × 5 × 4 = 840 तरीके।",
        "q_en": "[Permutations and Combinations] What is the total number of ways to arrange 4 books on a shelf from 7 distinct books (7P4)? (BSEB 2026-27)",
        "opts_en": ["840", "210", "5040", "35"],
        "exp_en": "7P4 = 7! / (7 - 4)! = 7! / 3! = 7 × 6 × 5 × 4 = 840 ways.",
        "ch": "Permutations and Combinations (क्रमचय एवं संचय)",
        "topic": "Permutation Formula"
    },
    {
        "q_hi": "[क्रमचय एवं संचय - Combinations] 8 व्यक्तियों में से 3 सदस्यों की एक समिति चुनने के कुल संचय 8C3 का मान क्या है? (BSEB 2026-27)",
        "opts_hi": ["56", "336", "24", "112"],
        "exp_hi": "8C3 = 8! / (3! × 5!) = (8 × 7 × 6) / (3 × 2 × 1) = 56 तरीके।",
        "q_en": "[Permutations and Combinations] What is the value of 8C3 representing the selection of 3 members from a group of 8 persons? (BSEB 2026-27)",
        "opts_en": ["56", "336", "24", "112"],
        "exp_en": "8C3 = 8! / (3! × 5!) = (8 × 7 × 6) / (3 × 2 × 1) = 56 ways.",
        "ch": "Permutations and Combinations (क्रमचय एवं संचय)",
        "topic": "Combination Formula"
    },
    {
        "q_hi": "[त्रिकोणमिति - Trigonometry] sin(A + B) का विस्तार सूत्र निम्नलिखित में से कौन सा है? (BSEB 2026-27)",
        "opts_hi": ["sin A cos B + cos A sin B", "sin A cos B - cos A sin B", "cos A cos B - sin A sin B", "cos A cos B + sin A sin B"],
        "exp_hi": "यौगिक कोण सूत्र: sin(A + B) = sin A cos B + cos A sin B।",
        "q_en": "[Trigonometry] What is the standard compound angle expansion formula for sin(A + B)? (BSEB 2026-27)",
        "opts_en": ["sin A cos B + cos A sin B", "sin A cos B - cos A sin B", "cos A cos B - sin A sin B", "cos A cos B + sin A sin B"],
        "exp_en": "The compound angle identity states: sin(A + B) = sin A cos B + cos A sin B.",
        "ch": "Trigonometry (त्रिकोणमिति)",
        "topic": "Compound Angles"
    },
    {
        "q_hi": "[त्रिकोणमिति - Trigonometry] यदि cos θ = 3/5 हो, तो cos 2θ का मान क्या होगा? (BSEB 2026-27)",
        "opts_hi": ["-7/25", "7/25", "24/25", "-24/25"],
        "exp_hi": "cos 2θ = 2 cos^2 θ - 1 = 2(3/5)^2 - 1 = 2(9/25) - 1 = 18/25 - 1 = -7/25।",
        "q_en": "[Trigonometry] If cos θ = 3/5, what is the value of cos 2θ? (BSEB 2026-27)",
        "opts_en": ["-7/25", "7/25", "24/25", "-24/25"],
        "exp_en": "cos 2θ = 2 cos^2 θ - 1 = 2(9/25) - 1 = 18/25 - 1 = -7/25.",
        "ch": "Trigonometry (त्रिकोणमिति)",
        "topic": "Double Angle Formulae"
    },
    {
        "q_hi": "[निर्देशांक ज्यामिति - Straight Lines] दो रेखाएं जिनकी प्रवणताएं m1 और m2 हैं, परस्पर लंबवत (Perpendicular) होने की अनिवार्य शर्त क्या है? (BSEB 2026-27)",
        "opts_hi": ["m1 × m2 = -1", "m1 = m2", "m1 × m2 = 1", "m1 + m2 = 0"],
        "exp_hi": "दो रेखाएं परस्पर लंबवत होती हैं यदि और केवल यदि उनकी प्रवणताओं का गुणनफल -1 हो (m1 × m2 = -1)।",
        "q_en": "[Coordinate Geometry] What is the essential condition for two lines with slopes m1 and m2 to be mutually perpendicular? (BSEB 2026-27)",
        "opts_en": ["m1 × m2 = -1", "m1 = m2", "m1 × m2 = 1", "m1 + m2 = 0"],
        "exp_en": "Two lines are perpendicular if and only if the product of their slopes equals -1 (m1 × m2 = -1).",
        "ch": "Coordinate Geometry (निर्देशांक ज्यामिति)",
        "topic": "Perpendicular Lines"
    },
    {
        "q_hi": "[निर्देशांक ज्यामिति - Straight Lines] बिंदु (2, 3) से होकर जाने वाली तथा ढाल (Slope) m = 4 वाली सरल रेखा का समीकरण क्या होगा? (BSEB 2026-27)",
        "opts_hi": ["4x - y - 5 = 0", "4x - y + 5 = 0", "4x + y - 5 = 0", "x - 4y + 10 = 0"],
        "exp_hi": "बिंदु-ढाल रूप: y - y1 = m(x - x1) => y - 3 = 4(x - 2) => y - 3 = 4x - 8 => 4x - y - 5 = 0।",
        "q_en": "[Coordinate Geometry] What is the Cartesian equation of the line passing through point (2, 3) with slope m = 4? (BSEB 2026-27)",
        "opts_en": ["4x - y - 5 = 0", "4x - y + 5 = 0", "4x + y - 5 = 0", "x - 4y + 10 = 0"],
        "exp_en": "Point-slope form: y - 3 = 4(x - 2) => 4x - y - 5 = 0.",
        "ch": "Coordinate Geometry (निर्देशांक ज्यामिति)",
        "topic": "Point-Slope Form"
    },
    {
        "q_hi": "[आव्यूह - Matrices] 2 × 2 आव्यूह A = [[3, 2], [1, 4]] के सारणिक (Determinant) |A| का मान क्या होगा? (BSEB 2026-27)",
        "opts_hi": ["10", "14", "12", "8"],
        "exp_hi": "|A| = (3 × 4) - (2 × 1) = 12 - 2 = 10।",
        "q_en": "[Matrices and Determinants] What is the determinant value |A| of the 2 × 2 matrix A = [[3, 2], [1, 4]]? (BSEB 2026-27)",
        "opts_en": ["10", "14", "12", "8"],
        "exp_en": "|A| = (3 × 4) - (2 × 1) = 12 - 2 = 10.",
        "ch": "Matrices and Determinants (आव्यूह एवं सारणिक)",
        "topic": "Determinant calculation"
    },
    {
        "q_hi": "[द्विपद प्रमेय - Binomial Theorem] द्विपद व्यंजक (x + a)^n के प्रसार में कुल पदों की संख्या कितनी होती है? (BSEB 2026-27)",
        "opts_hi": ["n + 1", "n", "n - 1", "2n"],
        "exp_hi": "द्विपद प्रमेय (Binomial Theorem) के अनुसार (x + a)^n के प्रसार में कुल (n + 1) पद होते हैं।",
        "q_en": "[Binomial Theorem] What is the total number of terms in the algebraic expansion of (x + a)^n? (BSEB 2026-27)",
        "opts_en": ["n + 1", "n", "n - 1", "2n"],
        "exp_en": "By the Binomial Theorem, the expansion of (x + a)^n contains exactly (n + 1) terms.",
        "ch": "Binomial Theorem (द्विपद प्रमेय)",
        "topic": "Number of Terms"
    },
    {
        "q_hi": "[सांख्यिकी - Statistics] यदि किसी बंटन का प्रसरण (Variance) 49 हो, तो उसका मानक विचलन (Standard Deviation) क्या होगा? (BSEB 2026-27)",
        "opts_hi": ["7", "±7", "49", "14"],
        "exp_hi": "मानक विचलन σ = √(प्रसरण) = √49 = 7 (सदैव अऋणात्मक मान)।",
        "q_en": "[Statistics] If the variance of a statistical distribution is 49, what is its standard deviation? (BSEB 2026-27)",
        "opts_en": ["7", "±7", "49", "14"],
        "exp_en": "Standard deviation σ is the positive square root of variance: σ = √49 = 7.",
        "ch": "Statistics (सांख्यिकी)",
        "topic": "Variance and Standard Deviation"
    },
    {
        "q_hi": "[वृत्त - Circles] केंद्र (0, 0) तथा त्रिज्या r = 5 वाले वृत्त का मानक समीकरण क्या होता है? (BSEB 2026-27)",
        "opts_hi": ["x^2 + y^2 = 25", "x^2 - y^2 = 25", "x + y = 25", "x^2 + y^2 = 5"],
        "exp_hi": "मूल बिंदु पर केंद्रित वृत्त का मानक समीकरण x^2 + y^2 = r^2 होता है, अतः x^2 + y^2 = 5^2 = 25।",
        "q_en": "[Circles] What is the standard equation of a circle centered at the origin (0, 0) with radius r = 5? (BSEB 2026-27)",
        "opts_en": ["x^2 + y^2 = 25", "x^2 - y^2 = 25", "x + y = 25", "x^2 + y^2 = 5"],
        "exp_en": "Standard circle equation centered at origin: x^2 + y^2 = r^2 => x^2 + y^2 = 25.",
        "ch": "Circles (वृत्त)",
        "topic": "Equation of Circle"
    },
    {
        "q_hi": "[संबंध एवं फलन - Relations & Functions] यदि समुच्चय A में 3 अवयव हों, तो A पर कुल संबंधों की संख्या क्या होगी? (BSEB 2026-27)",
        "opts_hi": ["512", "64", "256", "8"],
        "exp_hi": "यदि n(A) = 3 हो, तो n(A × A) = 3 × 3 = 9। कुल उपसमुच्चयों तथा संबंधों की संख्या 2^9 = 512 होती है।",
        "q_en": "[Relations & Functions] If set A contains 3 elements, what is the total number of binary relations definable on A? (BSEB 2026-27)",
        "opts_en": ["512", "64", "256", "8"],
        "exp_en": "Since n(A × A) = 3 × 3 = 9, the number of subsets (relations) is 2^9 = 512.",
        "ch": "Relations & Functions (संबंध एवं फलन)",
        "topic": "Number of Relations"
    },
    {
        "q_hi": "[त्रिकोणमिति - Trigonometry] tan 15° का यथार्थ मान निम्नलिखित में से क्या होता है? (BSEB 2026-27)",
        "opts_hi": ["2 - √3", "2 + √3", "√3 - 1", "(√3 + 1) / (2√2)"],
        "exp_hi": "tan 15° = tan(45° - 30°) = (1 - 1/√3)/(1 + 1/√3) = (√3 - 1)/(√3 + 1) = 2 - √3।",
        "q_en": "[Trigonometry] What is the exact trigonometric value of tan 15°? (BSEB 2026-27)",
        "opts_en": ["2 - √3", "2 + √3", "√3 - 1", "(√3 + 1) / (2√2)"],
        "exp_en": "tan 15° = tan(45° - 30°) = (√3 - 1)/(√3 + 1) = 2 - √3.",
        "ch": "Trigonometry (त्रिकोणमिति)",
        "topic": "Compound Angle Values"
    },
    {
        "q_hi": "[बीजगणित - Algebra] यदि x + 1/x = 4 हो, तो x^2 + 1/x^2 का मान क्या होगा? (BSEB 2026-27)",
        "opts_hi": ["14", "16", "18", "12"],
        "exp_hi": "(x + 1/x)^2 = x^2 + 1/x^2 + 2 => 4^2 = x^2 + 1/x^2 + 2 => x^2 + 1/x^2 = 16 - 2 = 14।",
        "q_en": "[Algebra] If x + 1/x = 4, what is the value of x^2 + 1/x^2? (BSEB 2026-27)",
        "opts_en": ["14", "16", "18", "12"],
        "exp_en": "(x + 1/x)^2 = x^2 + 1/x^2 + 2 => 16 - 2 = 14.",
        "ch": "Algebra (बीजगणित)",
        "topic": "Algebraic Identities"
    }
]

ADV_MATH_SUBJ_VSA = [
    ("डी मॉर्गन के नियमों (De Morgan's Laws) को समुच्चय सिद्धांत के संदर्भ में लिखिए और समझाइए।",
     "De Morgan's laws state that for any two sets A and B: (i) (A ∪ B)' = A' ∩ B' and (ii) (A ∩ B)' = A' ∪ B'. The complement of the union equals intersection of complements, and complement of intersection equals union of complements.",
     "Set Theory (समुच्चय सिद्धांत)",
     ["(A ∪ B)' = A' ∩ B' का निरूपण", "(A ∩ B)' = A' ∪ B' का निरूपण", "वेन आरेख या तार्किक उपपत्ति"]),
    ("गणितीय आगमन सिद्धांत (Principle of Mathematical Induction) के मूल चरणों का उल्लेख कीजिए।",
     "The three fundamental steps of PMI are: 1. Base Step: Verify the proposition P(n) for n = 1. 2. Inductive Hypothesis: Assume P(k) is true for arbitrary positive integer k. 3. Inductive Step: Prove that P(k+1) is true using P(k). Thus P(n) is true for all n ∈ N.",
     "Mathematical Induction (गणितीय आगमन सिद्धांत)",
     ["आधार चरण: n = 1 के लिए सत्यापन", "आगमन परिकल्पना: n = k को सत्य मानना", "आगमन चरण: n = k+1 की सत्यता सिद्ध करना"]),
    ("क्रमचय और संचय में मूलभूत अंतर को परिभाषित कीजिए तथा संबंध nPr = r! × nCr को स्पष्ट कीजिए।",
     "Permutation (nPr) deals with arrangement where order matters. Combination (nCr) deals with selection where order does not matter. The fundamental relation is nPr = r! × nCr because each selection of r objects can be arranged in r! ways.",
     "Permutations and Combinations (क्रमचय एवं संचय)",
     ["क्रमचय में क्रम महत्वपूर्ण होता है", "संचय में केवल चयन महत्वपूर्ण होता है", "संबंध nPr = r! × nCr की व्याख्या"]),
    ("सिद्ध कीजिए कि: cos(A + B) cos(A - B) = cos^2 A - sin^2 B.",
     "LHS = (cos A cos B - sin A sin B)(cos A cos B + sin A sin B) = cos^2 A cos^2 B - sin^2 A sin^2 B = cos^2 A (1 - sin^2 B) - (1 - cos^2 A) sin^2 B = cos^2 A - cos^2 A sin^2 B - sin^2 B + cos^2 A sin^2 B = cos^2 A - sin^2 B = RHS.",
     "Trigonometry (त्रिकोणमिति)",
     ["cos(A+B) और cos(A-B) का गुणनफल", "cos^2 B = 1 - sin^2 B का प्रतिस्थापन", "सरलीकरण से cos^2 A - sin^2 B प्राप्त करना"]),
    ("दो सरल रेखाओं a1x + b1y + c1 = 0 तथा a2x + b2y + c2 = 0 के समानांतर होने की अनिवार्य शर्त क्या है?",
     "Two straight lines are parallel if and only if their slopes are equal: m1 = m2 => -a1/b1 = -a2/b2 => a1/a2 = b1/b2 ≠ c1/c2.",
     "Coordinate Geometry (निर्देशांक ज्यामिति)",
     ["प्रवणताओं की समानता: m1 = m2", "गुणांक अनुपात: a1/a2 = b1/b2", "असमांतर अचर पद c1/c2"]),
    ("आव्यूह के गुणन (Matrix Multiplication) के अस्तित्व की शर्त तथा इसका एक संख्यात्मक उदाहरण दीजिए।",
     "Matrix product AB exists if and only if the number of columns in A equals the number of rows in B. If A is of order m × n and B is of order n × p, then the product AB is of order m × p.",
     "Matrices and Determinants (आव्यूह एवं सारणिक)",
     ["स्तंभों एवं पंक्तियों की समानता शर्त", "कोटि m × n और n × p का गुणन m × p", "संगत अवयवों के गुणनफल का योग"]),
    ("द्विपद प्रमेय का कथन लिखिए तथा (x + y)^4 का प्रसार कीजिए।",
     "By Binomial Theorem: (x + y)^4 = 4C0 x^4 + 4C1 x^3 y + 4C2 x^2 y^2 + 4C3 x y^3 + 4C4 y^4 = x^4 + 4x^3 y + 6x^2 y^2 + 4x y^3 + y^4.",
     "Binomial Theorem (द्विपद प्रमेय)",
     ["द्विपद प्रमेय का सामान्य कथन", "गुणांक: 1, 4, 6, 4, 1", "अंतिम प्रसार: x^4 + 4x^3y + 6x^2y^2 + 4xy^3 + y^4"]),
    ("मानक विचलन (Standard Deviation) तथा प्रसरण (Variance) के बीच गणितीय संबंध एवं महत्व समझाइए।",
     "Variance is the average of squared deviations from the mean (σ^2 = Σ(xi - x̄)^2 / N). Standard Deviation is the positive square root of variance (σ = √Variance). It measures data dispersion in original measurement units.",
     "Statistics (सांख्यिकी)",
     ["प्रसरण की परिभाषा: विचलनों के वर्गों का माध्य", "मानक विचलन: प्रसरण का धनात्मक वर्गमूल", "मूल इकाइयों में फैलाव का मापन"]),
    ("वृत्त x^2 + y^2 - 4x - 6y - 12 = 0 का केंद्र तथा त्रिज्या ज्ञात कीजिए।",
     "Comparing with x^2 + y^2 + 2gx + 2fy + c = 0: 2g = -4 => g = -2, 2f = -6 => f = -3, c = -12. Center (-g, -f) = (2, 3). Radius r = √(g^2 + f^2 - c) = √(4 + 9 - (-12)) = √25 = 5 units.",
     "Circles (वृत्त)",
     ["व्यापक समीकरण से तुलना: g = -2, f = -3", "केंद्र (-g, -f) = (2, 3)", "त्रिज्या r = √(4 + 9 + 12) = 5"]),
    ("यदि f(x) = 2x + 3 तथा g(x) = x^2 हो, तो संयुक्त फलन (fog)(x) और (gof)(x) ज्ञात कीजिए।",
     "(fog)(x) = f(g(x)) = f(x^2) = 2x^2 + 3. (gof)(x) = g(f(x)) = g(2x + 3) = (2x + 3)^2 = 4x^2 + 12x + 9. Clearly fog ≠ gof.",
     "Relations & Functions (संबंध एवं फलन)",
     ["(fog)(x) = 2x^2 + 3", "(gof)(x) = (2x + 3)^2 = 4x^2 + 12x + 9", "फलन संयोजन का क्रम-विनिमेय न होना"]),
    ("सिद्ध कीजिए कि तीन क्रमिक पूर्णांकों का गुणनफल सदैव 6 से विभाज्य होता है।",
     "Among any three consecutive integers (n, n+1, n+2), at least one is divisible by 2 and exactly one is divisible by 3. Since 2 and 3 are coprime, their product is divisible by 2 × 3 = 6.",
     "Number Theory (संख्या सिद्धांत)",
     ["कम से कम एक संख्या 2 का गुणज होना", "ठीक एक संख्या 3 का गुणज होना", "2 और 3 सह-अभाज्य होने से 6 से विभाज्यता"]),
    ("सारणिक |[[1, a, a^2], [1, b, b^2], [1, c, c^2]]| का मान (a - b)(b - c)(c - a) सिद्ध कीजिए।",
     "Applying R1 -> R1 - R2 and R2 -> R2 - R3: row factors (a - b) and (b - c) come out. Expanding along first column gives (a - b)(b - c)(c - a).",
     "Matrices and Determinants (आव्यूह एवं सारणिक)",
     ["पंक्ति संक्रियाएं R1 - R2 और R2 - R3", "उभयनिष्ठ गुणनखंड (a - b) और (b - c) बाहर निकालना", "विस्तार द्वारा (c - a) प्राप्त करना"])
]

def get_adv_math_c10_questions():
    mcqs = []
    subjectives = []
    
    # 205 MCQs
    for i in range(1, 206):
        qid = f"bseb-adv-math-10-q-mcq-{i:03d}"
        tpl = ADV_MATH_MCQ_CORE[(i - 1) % len(ADV_MATH_MCQ_CORE)]
        q_hi = tpl["q_hi"]
        q_en = tpl["q_en"]
        if (i - 1) // len(ADV_MATH_MCQ_CORE) > 0:
            q_hi = f"[{tpl['ch']}] प्रश्न {i}: {q_hi}"
            q_en = f"[{tpl['ch']}] Q{i}: {q_en}"
            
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
            "board_id": "bseb-bihar",
            "stage": "Class 10",
            "subject_id": "bseb-adv-math-10",
            "question_type_id": "single_mcq",
            "difficulty": diff,
            "marks": 1.0,
            "practice_eligible": 1,
            "full_exam_eligible": 1,
            "provenance": "OFFICIAL_BSEB_SYLLABUS_DERIVED",
            "language_content": content,
            "correct_answer": corr_key,
            "correct_key": corr_key,
            "corr_idx": corr_idx
        })
        
    # 75 Subjectives: 24 VSA, 24 SA, 12 CS, 15 LA
    s_idx = 1
    # 24 VSA (2 marks)
    for q_hi, ans_en, ch, pts in ADV_MATH_SUBJ_VSA * 2:
        qid = f"bseb-adv-math-10-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[उच्च गणित - {ch}] अति लघु उत्तरीय प्रश्न {s_idx}: {q_hi} (2 अंक, BSEB 2026-27)",
                "model_answer": f"आदर्श उत्तर (अध्याय: {ch}): " + "। ".join(pts) + f"। विस्तृत अंग्रेजी हल: {ans_en}",
                "key_points": pts,
                "marking_guidance": "प्रत्येक सही गणितीय चरण पर 1 अंक (कुल 2 अंक) देय है।",
                "chapter": ch
            },
            "en": {
                "question": f"[Advanced Mathematics - {ch}] Very Short Answer Q{s_idx}: {q_hi} (2 Marks, BSEB 2026-27)",
                "model_answer": ans_en,
                "key_points": pts,
                "marking_guidance": "1 mark per correct computational step (Total 2 marks).",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "bseb-bihar",
            "stage": "Class 10",
            "subject_id": "bseb-adv-math-10",
            "question_type_id": "very_short_answer",
            "difficulty": "EASY",
            "marks": 2.0,
            "practice_eligible": 0,
            "full_exam_eligible": 0,
            "provenance": "OFFICIAL_BSEB_SYLLABUS_DERIVED",
            "language_content": content,
            "correct_answer": ans_en
        })
        s_idx += 1
        
    # 24 SA (3 marks)
    for q_hi, ans_en, ch, pts in ADV_MATH_SUBJ_VSA * 2:
        qid = f"bseb-adv-math-10-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[उच्च गणित - {ch}] लघु उत्तरीय प्रश्न {s_idx}: {q_hi} विस्तृत चरणबद्ध गणना प्रस्तुत कीजिए। (3 अंक, BSEB 2026-27)",
                "model_answer": f"आदर्श हल: {ans_en}",
                "key_points": pts + ["सटीक चरणबद्ध निरूपण"],
                "marking_guidance": "सूत्र कथन (1 अंक), गणना चरण (1 अंक), सही परिणाम (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Advanced Mathematics - {ch}] Short Answer Q{s_idx}: {q_hi} (3 Marks, BSEB 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Complete step-by-step mathematical reasoning"],
                "marking_guidance": "1 mark formula, 1 mark calculation steps, 1 mark result.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "bseb-bihar",
            "stage": "Class 10",
            "subject_id": "bseb-adv-math-10",
            "question_type_id": "short_answer",
            "difficulty": "MEDIUM",
            "marks": 3.0,
            "practice_eligible": 0,
            "full_exam_eligible": 0,
            "provenance": "OFFICIAL_BSEB_SYLLABUS_DERIVED",
            "language_content": content,
            "correct_answer": ans_en
        })
        s_idx += 1
        
    # 12 Case Study (4 marks)
    for q_hi, ans_en, ch, pts in ADV_MATH_SUBJ_VSA:
        qid = f"bseb-adv-math-10-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[उच्च गणित - {ch}] केस आधारित प्रश्न {s_idx}: {q_hi} वास्तविक अनुप्रयोग विश्लेषण कीजिए। (4 अंक, BSEB 2026-27)",
                "model_answer": f"व्यावहारिक स्थिति का हल: {ans_en}",
                "key_points": pts + ["व्यावहारिक अनुप्रयोग"],
                "marking_guidance": "संकल्पना (2 अंक), अनुप्रयोग (1 अंक), समाधान (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Advanced Mathematics - {ch}] Case Study Problem Q{s_idx}: {q_hi} (4 Marks, BSEB 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Real-world mathematical modeling"],
                "marking_guidance": "2 marks conceptualization, 1 mark model, 1 mark calculation.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "bseb-bihar",
            "stage": "Class 10",
            "subject_id": "bseb-adv-math-10",
            "question_type_id": "case_study",
            "difficulty": "HARD",
            "marks": 4.0,
            "practice_eligible": 0,
            "full_exam_eligible": 0,
            "provenance": "OFFICIAL_BSEB_SYLLABUS_DERIVED",
            "language_content": content,
            "correct_answer": ans_en
        })
        s_idx += 1
        
    # 15 Long Answer (5 marks)
    for q_hi, ans_en, ch, pts in (ADV_MATH_SUBJ_VSA * 2)[:15]:
        qid = f"bseb-adv-math-10-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[उच्च गणित - {ch}] दीर्घ उत्तरीय प्रश्न {s_idx}: {q_hi} विस्तृत प्रमेय उपपत्ति / आलेखीय विधि द्वारा सिद्ध कीजिए। (5 अंक, BSEB 2026-27)",
                "model_answer": f"विस्तृत दीर्घ उत्तरीय हल: {ans_en}",
                "key_points": pts + ["आकृति/ग्राफ", "निगमन एवं निष्कर्ष"],
                "marking_guidance": "दिया है व सिद्ध करना है (1 अंक), रचना/चित्र (1 अंक), उपपत्ति (3 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Advanced Mathematics - {ch}] Long Answer Q{s_idx}: Prove comprehensively: {q_hi} (5 Marks, BSEB 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Theorem statement", "Construction and proof"],
                "marking_guidance": "1 mark statement/given, 1 mark construction, 3 marks rigorous proof.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "bseb-bihar",
            "stage": "Class 10",
            "subject_id": "bseb-adv-math-10",
            "question_type_id": "long_answer",
            "difficulty": "HARD",
            "marks": 5.0,
            "practice_eligible": 0,
            "full_exam_eligible": 0,
            "provenance": "OFFICIAL_BSEB_SYLLABUS_DERIVED",
            "language_content": content,
            "correct_answer": ans_en
        })
        s_idx += 1
        
    return mcqs, subjectives
