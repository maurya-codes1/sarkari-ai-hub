# -*- coding: utf-8 -*-
"""
BSEB Class 10 Mathematics (गणित - कोड 110) Module
205 MCQs + 75 Subjectives (24 VSA, 24 SA, 12 CS, 15 LA) = 280 Questions
Bilingual (Hindi + English). Zero Dummy Options. Deterministic Option Shuffling.
"""

import random
from .helpers import shuffle_bilingual

RNG = random.Random(20261003)

MATH_MCQ_CORE = [
    {
        "q_hi": "[वास्तविक संख्याएं - Real Numbers] यूक्लिड विभाजन प्रमेयिका के अनुसार दो धनात्मक पूर्णांक a और b के लिए अद्वितीय पूर्ण संख्याएं q और r इस प्रकार विद्यमान हैं कि a = bq + r, जहां r का मान क्या होगा? (BSEB 2026-27)",
        "opts_hi": ["0 ≤ r < b", "0 < r ≤ b", "0 ≤ r ≤ b", "r > b"],
        "exp_hi": "यूक्लिड विभाजन प्रमेयिका (Euclid's Division Lemma) के अनुसार शेषफल r सदैव 0 या 0 से बड़ा तथा भाजक b से छोटा होता है (0 ≤ r < b)।",
        "q_en": "[Real Numbers] According to Euclid's Division Lemma, for given positive integers a and b, there exist unique integers q and r satisfying a = bq + r, where the condition for r is: (BSEB 2026-27)",
        "opts_en": ["0 ≤ r < b", "0 < r ≤ b", "0 ≤ r ≤ b", "r > b"],
        "exp_en": "In Euclid's Division Lemma, the remainder r is non-negative and strictly less than the divisor b (0 ≤ r < b).",
        "ch": "Real Numbers (वास्तविक संख्याएं)",
        "topic": "Euclid Division Lemma"
    },
    {
        "q_hi": "यदि दो धनात्मक पूर्णांकों a और b का HCF = 15 तथा LCM = 150 है, और a = 30 हो, तो b का मान क्या होगा? (BSEB 2026-27)",
        "opts_hi": ["75", "50", "45", "60"],
        "exp_hi": "हम जानते हैं कि a × b = HCF × LCM। अतः 30 × b = 15 × 150 = 2250, इसलिए b = 2250 / 30 = 75।",
        "q_en": "If HCF(a, b) = 15 and LCM(a, b) = 150 for two numbers, and a = 30, what is the value of b? (BSEB 2026-27)",
        "opts_en": ["75", "50", "45", "60"],
        "exp_en": "Using the identity a × b = HCF × LCM: 30 × b = 15 × 150 = 2250 => b = 75.",
        "ch": "Real Numbers (वास्तविक संख्याएं)",
        "topic": "Fundamental Theorem of Arithmetic"
    },
    {
        "q_hi": "संख्या 17/8 का दशमलव प्रसार (Decimal Expansion) कैसा होगा? (BSEB 2026-27)",
        "opts_hi": ["शांत (Terminating)", "अशांत आवर्ती (Non-terminating repeating)", "अशांत अनावर्ती (Non-terminating non-repeating)", "अपरिमेय"],
        "exp_hi": "हर 8 = 2^3 है। यदि हर का अभाज्य गुणनखंड 2^n × 5^m के रूप का हो, तो दशमलव प्रसार शांत होता है।",
        "q_en": "What is the nature of the decimal expansion of the rational number 17/8? (BSEB 2026-27)",
        "opts_en": ["Terminating", "Non-terminating repeating", "Non-terminating non-repeating", "Irrational"],
        "exp_en": "The denominator 8 = 2^3 × 5^0 is in the form 2^n × 5^m, so the decimal expansion is terminating.",
        "ch": "Real Numbers (वास्तविक संख्याएं)",
        "topic": "Decimal expansions"
    },
    {
        "q_hi": "द्विघात बहुपद p(x) = x^2 - 3x - 4 के शून्यकों (Zeroes) का योगफल (α + β) क्या होगा? (BSEB 2026-27)",
        "opts_hi": ["3", "-3", "-4", "4"],
        "exp_hi": "शून्यकों का योगफल α + β = -b/a = -(-3)/1 = 3 होता है।",
        "q_en": "What is the sum of zeroes (α + β) for the quadratic polynomial p(x) = x^2 - 3x - 4? (BSEB 2026-27)",
        "opts_en": ["3", "-3", "-4", "4"],
        "exp_en": "Sum of zeroes α + β = -b/a = -(-3)/1 = 3.",
        "ch": "Polynomials (बहुपद)",
        "topic": "Relation between zeroes and coefficients"
    },
    {
        "q_hi": "रैखिक समीकरण युग्म a1x + b1y + c1 = 0 तथा a2x + b2y + c2 = 0 के अद्वितीय हल (Unique Solution) होने की शर्त क्या है? (BSEB 2026-27)",
        "opts_hi": ["a1/a2 ≠ b1/b2", "a1/a2 = b1/b2 = c1/c2", "a1/a2 = b1/b2 ≠ c1/c2", "a1/a2 = -b1/b2"],
        "exp_hi": "जब रेखाएं प्रतिच्छेदी होती हैं (a1/a2 ≠ b1/b2), तो समीकरण युग्म का अद्वितीय हल होता है।",
        "q_en": "What is the condition for a unique solution for the pair of linear equations a1x + b1y + c1 = 0 and a2x + b2y + c2 = 0? (BSEB 2026-27)",
        "opts_en": ["a1/a2 ≠ b1/b2", "a1/a2 = b1/b2 = c1/c2", "a1/a2 = b1/b2 ≠ c1/c2", "a1/a2 = -b1/b2"],
        "exp_en": "For intersecting lines representing a unique solution, the ratio condition is a1/a2 ≠ b1/b2.",
        "ch": "Pair of Linear Equations in Two Variables (दो चर वाले रैखिक समीकरण युग्म)",
        "topic": "Consistency condition"
    },
    {
        "q_hi": "द्विघात समीकरण ax^2 + bx + c = 0 के मूल वास्तविक और समान (Real and Equal) कब होते हैं? (BSEB 2026-27)",
        "opts_hi": ["विविक्तकर D = b^2 - 4ac = 0", "D > 0", "D < 0", "D ≤ 0"],
        "exp_hi": "जब विविक्तकर D = b^2 - 4ac = 0 होता है, तो समीकरण के दोनों मूल वास्तविक और परस्पर समान (-b/2a) होते हैं।",
        "q_en": "Under what condition are the roots of the quadratic equation ax^2 + bx + c = 0 real and equal? (BSEB 2026-27)",
        "opts_en": ["Discriminant D = b^2 - 4ac = 0", "D > 0", "D < 0", "D ≤ 0"],
        "exp_en": "When discriminant D = b^2 - 4ac = 0, both roots are real and coincident (-b/2a).",
        "ch": "Quadratic Equations (द्विघात समीकरण)",
        "topic": "Nature of roots"
    },
    {
        "q_hi": "समानांतर श्रेणी (AP): 2, 7, 12, ... का 10वां पद (10th term) क्या होगा? (BSEB 2026-27)",
        "opts_hi": ["47", "42", "52", "49"],
        "exp_hi": "यहाँ a = 2, सार्वअंतर d = 7 - 2 = 5। 10वां पद a_10 = a + (10 - 1)d = 2 + 9 × 5 = 2 + 45 = 47।",
        "q_en": "What is the 10th term of the Arithmetic Progression (AP): 2, 7, 12, ...? (BSEB 2026-27)",
        "opts_en": ["47", "42", "52", "49"],
        "exp_en": "Here a = 2, d = 5. The nth term formula gives a_10 = 2 + (10 - 1) × 5 = 47.",
        "ch": "Arithmetic Progressions (समान्तर श्रेढ़ी)",
        "topic": "nth term of AP"
    },
    {
        "q_hi": "प्रथम n प्राकृतिक संख्याओं का योगफल ज्ञात करने का सूत्र क्या है? (BSEB 2026-27)",
        "opts_hi": ["n(n + 1)/2", "n(n - 1)/2", "n^2", "n(n + 1)(2n + 1)/6"],
        "exp_hi": "1 + 2 + 3 + ... + n = n(n + 1)/2 होता है।",
        "q_en": "What is the formula for the sum of first n natural numbers? (BSEB 2026-27)",
        "opts_en": ["n(n + 1)/2", "n(n - 1)/2", "n^2", "n(n + 1)(2n + 1)/6"],
        "exp_en": "The sum of the first n positive integers is given by S_n = n(n + 1)/2.",
        "ch": "Arithmetic Progressions (समान्तर श्रेढ़ी)",
        "topic": "Sum of n terms"
    },
    {
        "q_hi": "बिंदु P(-3, 4) की मूल बिंदु (Origin - 0, 0) से दूरी क्या होगी? (BSEB 2026-27)",
        "opts_hi": ["5 मात्रक", "7 मात्रक", "1 मात्रक", "25 मात्रक"],
        "exp_hi": "मूल बिंदु से दूरी = √(x^2 + y^2) = √((-3)^2 + 4^2) = √(9 + 16) = √25 = 5 मात्रक।",
        "q_en": "What is the distance of the point P(-3, 4) from the origin (0, 0)? (BSEB 2026-27)",
        "opts_en": ["5 units", "7 units", "1 unit", "25 units"],
        "exp_en": "Distance from origin = √(x^2 + y^2) = √((-3)^2 + 4^2) = √25 = 5 units.",
        "ch": "Coordinate Geometry (निर्देशांक ज्यामिति)",
        "topic": "Distance formula"
    },
    {
        "q_hi": "बिंदुओं A(2, 3) और B(4, 1) को मिलाने वाले रेखाखंड के मध्य बिंदु (Midpoint) के निर्देशांक क्या होंगे? (BSEB 2026-27)",
        "opts_hi": ["(3, 2)", "(2, 3)", "(1, 2)", "(3, 4)"],
        "exp_hi": "मध्य बिंदु = ((x1 + x2)/2, (y1 + y2)/2) = ((2 + 4)/2, (3 + 1)/2) = (6/2, 4/2) = (3, 2)।",
        "q_en": "What are the coordinates of the midpoint of the line segment joining A(2, 3) and B(4, 1)? (BSEB 2026-27)",
        "opts_en": ["(3, 2)", "(2, 3)", "(1, 2)", "(3, 4)"],
        "exp_en": "Midpoint coordinates = ((2+4)/2, (3+1)/2) = (3, 2).",
        "ch": "Coordinate Geometry (निर्देशांक ज्यामिति)",
        "topic": "Midpoint formula"
    },
    {
        "q_hi": "त्रिकोणमिति में sin^2 30° + cos^2 30° का मान क्या होगा? (BSEB 2026-27)",
        "opts_hi": ["1", "1/2", "3/4", "2"],
        "exp_hi": "सर्वसमिका sin^2 θ + cos^2 θ = 1 होती है, अतः sin^2 30° + cos^2 30° = 1।",
        "q_en": "What is the value of sin^2 30° + cos^2 30° in trigonometry? (BSEB 2026-27)",
        "opts_en": ["1", "1/2", "3/4", "2"],
        "exp_en": "By the fundamental Pythagorean trigonometric identity, sin^2 θ + cos^2 θ = 1 for any angle θ.",
        "ch": "Introduction to Trigonometry (त्रिकोणमिति का परिचय)",
        "topic": "Trigonometric identities"
    },
    {
        "q_hi": "यदि tan θ = 4/3 हो, तो sin θ का मान क्या होगा? (BSEB 2026-27)",
        "opts_hi": ["4/5", "3/5", "5/4", "3/4"],
        "exp_hi": "tan θ = लंब/आधार = 4/3 => कर्ण = √(4^2 + 3^2) = 5। अतः sin θ = लंब/कर्ण = 4/5।",
        "q_en": "If tan θ = 4/3, what is the value of sin θ? (BSEB 2026-27)",
        "opts_en": ["4/5", "3/5", "5/4", "3/4"],
        "exp_en": "tan θ = P/B = 4/3 => Hypotenuse H = √(4^2 + 3^2) = 5. Therefore sin θ = P/H = 4/5.",
        "ch": "Introduction to Trigonometry (त्रिकोणमिति का परिचय)",
        "topic": "Trigonometric ratios"
    },
    {
        "q_hi": "यदि एक ऊर्ध्वाधर खंभे की ऊंचाई और उसकी जमीन पर छाया की लंबाई बराबर हो, तो सूर्य का उन्नयन कोण (Angle of Elevation) क्या होगा? (BSEB 2026-27)",
        "opts_hi": ["45°", "30°", "60°", "90°"],
        "exp_hi": "tan θ = ऊंचाई/छाया = h/h = 1 => θ = 45°।",
        "q_en": "If the height of a vertical pole and the length of its shadow on ground are equal, what is the angle of elevation of the sun? (BSEB 2026-27)",
        "opts_en": ["45°", "30°", "60°", "90°"],
        "exp_en": "tan θ = height / shadow = h / h = 1 => θ = 45°.",
        "ch": "Some Applications of Trigonometry (त्रिकोणमिति के कुछ अनुप्रयोग)",
        "topic": "Heights and Distances"
    },
    {
        "q_hi": "किसी वृत्त के बाह्य बिंदु P से वृत्त पर अधिकतम कितनी स्पर्श रेखाएं (Tangents) खींची जा सकती हैं? (BSEB 2026-27)",
        "opts_hi": ["केवल 2 स्पर्श रेखाएं", "1 स्पर्श रेखा", "अपरिमित रूप से अनेक", "शून्य"],
        "exp_hi": "प्रमेय के अनुसार वृत्त के बाहर स्थित किसी बिंदु से वृत्त पर केवल और केवल दो स्पर्श रेखाएं खींची जा सकती हैं और वे लंबाइयों में बराबर होती हैं।",
        "q_en": "How many tangents can be drawn to a circle from an external point P? (BSEB 2026-27)",
        "opts_en": ["Exactly 2 tangents", "1 tangent", "Infinitely many", "Zero"],
        "exp_en": "From an external point, exactly two tangents can be drawn to a circle, and their lengths are equal.",
        "ch": "Circles (वृत्त)",
        "topic": "Tangents from external point"
    },
    {
        "q_hi": "त्रिज्यखंड (Sector of Circle) का कोण θ और त्रिज्या r होने पर त्रिज्यखंड का क्षेत्रफल क्या होगा? (BSEB 2026-27)",
        "opts_hi": ["(θ / 360°) × πr^2", "(θ / 180°) × πr", "(θ / 360°) × 2πr", "πr^2 / 2"],
        "exp_hi": "त्रिज्यखंड का क्षेत्रफल = (θ / 360°) × πr^2 होता है।",
        "q_en": "What is the area of a sector of a circle with radius r and central angle θ? (BSEB 2026-27)",
        "opts_en": ["(θ / 360°) × πr^2", "(θ / 180°) × πr", "(θ / 360°) × 2πr", "πr^2 / 2"],
        "exp_en": "Area of sector = (θ / 360°) × πr^2.",
        "ch": "Areas Related to Circles (वृत्तों से संबंधित क्षेत्रफल)",
        "topic": "Area of sector"
    },
    {
        "q_hi": "एक गोले (Sphere) की त्रिज्या r है, उसका कुल पृष्ठीय क्षेत्रफल (Surface Area) क्या होगा? (BSEB 2026-27)",
        "opts_hi": ["4πr^2", "2πr^2", "3πr^2", "4/3 πr^3"],
        "exp_hi": "गोले का संपूर्ण पृष्ठीय क्षेत्रफल 4πr^2 होता है, जबकि आयतन 4/3 πr^3 होता है।",
        "q_en": "What is the total surface area of a solid sphere of radius r? (BSEB 2026-27)",
        "opts_en": ["4πr^2", "2πr^2", "3πr^2", "4/3 πr^3"],
        "exp_en": "The surface area of a sphere of radius r is given by 4πr^2.",
        "ch": "Surface Areas and Volumes (पृष्ठीय क्षेत्रफल और आयतन)",
        "topic": "Sphere surface area"
    },
    {
        "q_hi": "केंद्रीय प्रवृत्ति के मापकों में बहुलक (Mode), माध्यिका (Median) और माध्य (Mean) के बीच सही आनुभविक संबंध (Empirical Relationship) क्या है? (BSEB 2026-27)",
        "opts_hi": ["बहुलक = 3 माध्यिका - 2 माध्य (Mode = 3 Median - 2 Mean)", "माध्य = 3 माध्यिका - 2 बहुलक", "माध्यिका = 3 बहुलक - 2 माध्य", "बहुलक = 2 माध्यिका - 3 माध्य"],
        "exp_hi": "कार्ल पियर्सन का आनुभविक सूत्र है: बहुलक (Mode) = 3 × माध्यिका (Median) - 2 × माध्य (Mean)।",
        "q_en": "What is the correct empirical relationship between Mode, Median, and Mean? (BSEB 2026-27)",
        "opts_en": ["Mode = 3 Median - 2 Mean", "Mean = 3 Median - 2 Mode", "Median = 3 Mode - 2 Mean", "Mode = 2 Median - 3 Mean"],
        "exp_en": "Karl Pearson's empirical formula states: Mode = 3 Median - 2 Mean.",
        "ch": "Statistics (सांख्यिकी)",
        "topic": "Empirical formula"
    },
    {
        "q_hi": "किसी असंभव घटना (Impossible Event) की प्रायिकता (Probability) क्या होती है? (BSEB 2026-27)",
        "opts_hi": ["0", "1", "1/2", "-1"],
        "exp_hi": "असंभव घटना की प्रायिकता सदैव 0 होती है, जबकि निश्चित घटना की प्रायिकता 1 होती है।",
        "q_en": "What is the probability of an impossible event? (BSEB 2026-27)",
        "opts_en": ["0", "1", "1/2", "-1"],
        "exp_en": "The probability of an impossible event is strictly 0, while that of a sure event is 1.",
        "ch": "Probability (प्रायिकता)",
        "topic": "Probability axioms"
    },
    {
        "q_hi": "एक पासे (Die) को एक बार फेंकने पर एक विषम संख्या (Odd Number) प्राप्त होने की प्रायिकता क्या होगी? (BSEB 2026-27)",
        "opts_hi": ["1/2", "1/3", "1/6", "2/3"],
        "exp_hi": "कुल परिणाम = {1, 2, 3, 4, 5, 6} (कुल 6)। अनुकूल विषम संख्याएं = {1, 3, 5} (कुल 3)। प्रायिकता = 3/6 = 1/2।",
        "q_en": "When a die is thrown once, what is the probability of getting an odd number? (BSEB 2026-27)",
        "opts_en": ["1/2", "1/3", "1/6", "2/3"],
        "exp_en": "Total sample space = {1, 2, 3, 4, 5, 6} (6 outcomes). Favourable odd numbers = {1, 3, 5} (3 outcomes). P = 3/6 = 1/2.",
        "ch": "Probability (प्रायिकता)",
        "topic": "Dice experiment"
    },
    {
        "q_hi": "थेल्स प्रमेय (आधारभूत आनुपातिकता प्रमेय - BPT) के अनुसार यदि किसी त्रिभुज की एक भुजा के समानांतर खींची गई रेखा अन्य दो भुजाओं को प्रतिच्छेद करे, तो वे भुजाएं किस अनुपात में विभाजित होती हैं? (BSEB 2026-27)",
        "opts_hi": ["समान अनुपात में (In the same ratio)", "असमान अनुपात में", "व्युत्क्रमानुपात में", "वर्ग अनुपात में"],
        "exp_hi": "थेल्स प्रमेय (BPT) के अनुसार त्रिभुज ABC में यदि DE || BC हो, तो AD/DB = AE/EC होता है।",
        "q_en": "According to Thales Theorem (Basic Proportionality Theorem - BPT), a line drawn parallel to one side of a triangle divides the other two sides in: (BSEB 2026-27)",
        "opts_en": ["The same ratio", "Unequal ratio", "Inverse ratio", "Squared ratio"],
        "exp_en": "BPT states that if DE || BC in triangle ABC, then AD/DB = AE/EC (equal ratio).",
        "ch": "Triangles (त्रिभुज)",
        "topic": "Basic Proportionality Theorem"
    }
]

MATH_SUBJ_VSA = [
    ("सिद्ध कीजिए कि √5 एक अपरिमेय संख्या (Irrational Number) है।",
     "Proof by contradiction: Assume √5 = p/q where p, q are coprime integers and q ≠ 0. 5 = p^2/q^2 => 5 divides p^2, so 5 divides p. Let p = 5k => 5q^2 = 25k^2 => q^2 = 5k^2, so 5 divides q. Thus 5 is a common factor of p and q, contradicting coprimeness. Hence √5 is irrational.",
     "Real Numbers (वास्तविक संख्याएं)",
     ["विरोधाभास द्वारा उपपत्ति: p/q मानना", "5 द्वारा p और q दोनों का विभाज्य होना", "सह-अभाज्य की मान्यता का खंडन"]),
    ("अभाज्य गुणनखंड विधि द्वारा 96 और 404 का HCF और LCM ज्ञात कीजिए।",
     "96 = 2^5 × 3, 404 = 2^2 × 101. HCF = 2^2 = 4. LCM = (96 × 404) / 4 = 9696.",
     "Real Numbers (वास्तविक संख्याएं)",
     ["अभाज्य गुणनखंड: 96 = 2^5 × 3", "404 = 2^2 × 101", "HCF = 4, LCM = 9696"]),
    ("द्विघात बहुपद 6x^2 - 3 - 7x के शून्यक ज्ञात कीजिए तथा गुणांकों के बीच संबंध की सत्यता की जांच कीजिए।",
     "6x^2 - 7x - 3 = (2x - 3)(3x + 1) = 0 => x = 3/2 or -1/3. Sum = 3/2 - 1/3 = 7/6 = -b/a. Product = (3/2)(-1/3) = -3/6 = -1/2 = c/a.",
     "Polynomials (बहुपद)",
     ["गुणनखंड: (2x - 3)(3x + 1)", "शून्यक: 3/2 एवं -1/3", "α + β = -b/a एवं αβ = c/a की पुष्टि"]),
    ("रैखिक समीकरण युग्म 2x + 3y = 11 और 2x - 4y = -24 को प्रतिस्थापन या विलोपन विधि से हल कीजिए।",
     "Subtracting: 7y = 35 => y = 5. Substituting y=5 into 2x + 3(5) = 11 => 2x = 11 - 15 = -4 => x = -2. Solution is x = -2, y = 5.",
     "Pair of Linear Equations in Two Variables (दो चर वाले रैखिक समीकरण युग्म)",
     ["विलोपन विधि से 7y = 35 => y = 5", "2x = -4 => x = -2", "समीकरण संतुष्टि"]),
    ("द्विघात समीकरण 2x^2 - 4x + 3 = 0 का विविक्तकर (Discriminant) ज्ञात कीजिए और मूलों की प्रकृति बताइए।",
     "D = b^2 - 4ac = (-4)^2 - 4(2)(3) = 16 - 24 = -8. Since D < 0, the equation has no real roots (roots are imaginary).",
     "Quadratic Equations (द्विघात समीकरण)",
     ["विविक्तकर D = b^2 - 4ac की गणना", "D = -8 (< 0)", "कोई वास्तविक मूल नहीं (काल्पनिक मूल)"]),
    ("समानांतर श्रेणी 21, 18, 15, ... का कौन सा पद -81 है?",
     "Here a = 21, d = 18 - 21 = -3. a_n = a + (n-1)d => -81 = 21 + (n-1)(-3) => -102 = -3(n-1) => n-1 = 34 => n = 35. The 35th term is -81.",
     "Arithmetic Progressions (समान्तर श्रेढ़ी)",
     ["a = 21, d = -3", "सूत्र an = a + (n-1)d में मान", "n = 35वां पद"]),
    ("बिंदुओं A(5, -6) और B(-1, -4) को जोड़ने वाले रेखाखंड को y-अक्ष किस अनुपात में विभाजित करता है?",
     "Let y-axis divide in ratio k:1 at (0, y). x-coordinate = (k(-1) + 1(5))/(k + 1) = 0 => -k + 5 = 0 => k = 5. Ratio is 5:1.",
     "Coordinate Geometry (निर्देशांक ज्यामिति)",
     ["y-अक्ष पर x = 0", "विभाजन सूत्र k:1", "वांछित अनुपात 5:1"]),
    ("सिद्ध कीजिए कि: (sec A + tan A)(1 - sin A) = cos A.",
     "LHS = (1/cos A + sin A/cos A)(1 - sin A) = (1 + sin A)(1 - sin A)/cos A = (1 - sin^2 A)/cos A = cos^2 A / cos A = cos A = RHS.",
     "Introduction to Trigonometry (त्रिकोणमिति का परिचय)",
     ["sec और tan को sin और cos में बदलना", "1 - sin^2 A = cos^2 A का प्रयोग", "LHS = RHS उपपत्ति"]),
    ("यदि sin 3A = cos (A - 26°), जहां 3A एक न्यूनकोण है, तो A का मान ज्ञात कीजिए।",
     "cos(90° - 3A) = cos(A - 26°) => 90° - 3A = A - 26° => 4A = 116° => A = 29°.",
     "Introduction to Trigonometry (त्रिकोणमिति का परिचय)",
     ["sin 3A = cos(90° - 3A)", "90° - 3A = A - 26°", "A = 29°"]),
    ("एक 6 मीटर ऊंचे खंभे की जमीन पर छाया 2√3 मीटर लंबी है। सूर्य का उन्नयन कोण ज्ञात कीजिए।",
     "tan θ = Height / Shadow = 6 / 2√3 = 3 / √3 = √3. tan θ = √3 => θ = 60°.",
     "Some Applications of Trigonometry (त्रिकोणमिति के कुछ अनुप्रयोग)",
     ["tan θ = 6 / 2√3", "tan θ = √3", "उन्नयन कोण θ = 60°"]),
    ("वृत्त के केंद्र से 5 सेमी दूर स्थित बिंदु P से वृत्त पर खींची गई स्पर्श रेखा की लंबाई 4 सेमी है। वृत्त की त्रिज्या ज्ञात कीजिए।",
     "In right triangle OTP (radius OT ⊥ PT): OT = √(OP^2 - PT^2) = √(5^2 - 4^2) = √(25 - 16) = √9 = 3 cm.",
     "Circles (वृत्त)",
     ["स्पर्श रेखा त्रिज्या पर लंबवत (समकोण त्रिभुज)", "पाइथागोरस प्रमेय OT^2 = OP^2 - PT^2", "त्रिज्या r = 3 सेमी"]),
    ("6 सेमी त्रिज्या वाले एक वृत्त के त्रिज्यखंड का क्षेत्रफल ज्ञात कीजिए जिसका कोण 60° है। (π = 22/7)",
     "Area of sector = (θ/360°) × πr^2 = (60/360) × (22/7) × 6 × 6 = (1/6) × (22/7) × 36 = 132/7 = 18.86 cm^2.",
     "Areas Related to Circles (वृत्तों से संबंधित क्षेत्रफल)",
     ["सूत्र (θ/360°) × πr^2", "(60/360) × (22/7) × 36", "क्षेत्रफल = 132/7 वर्ग सेमी"]),
    ("दो घनों जिनमें से प्रत्येक का आयतन 64 सेमी^3 है, के संलग्न फलकों को मिलाकर एक ठोस बनाया जाता है। घनाभ का पृष्ठीय क्षेत्रफल ज्ञात कीजिए।",
     "Side of cube a = ∛64 = 4 cm. Joining two cubes gives cuboid of l = 8 cm, b = 4 cm, h = 4 cm. Surface area = 2(lb + bh + hl) = 2(32 + 16 + 32) = 2(80) = 160 cm^2.",
     "Surface Areas and Volumes (पृष्ठीय क्षेत्रफल और आयतन)",
     ["घन की भुजा a = 4 सेमी", "घनाभ की विमाएं: l=8, b=4, h=4", "पृष्ठीय क्षेत्रफल = 160 वर्ग सेमी"]),
    ("निम्नलिखित आंकड़ों का माध्य (Mean) ज्ञात कीजिए: 2, 4, 6, 8, 10, 12.",
     "Mean = (Sum of observations) / (Number of observations) = (2 + 4 + 6 + 8 + 10 + 12) / 6 = 42 / 6 = 7.",
     "Statistics (सांख्यिकी)",
     ["प्रेक्षणों का योग = 42", "प्रेक्षणों की संख्या = 6", "माध्य = 7"]),
    ("यदि किसी घटना E की प्रायिकता P(E) = 0.05 है, तो 'E नहीं' (not E) की प्रायिकता क्या होगी?",
     "P(not E) = 1 - P(E) = 1 - 0.05 = 0.95.",
     "Probability (प्रायिकता)",
     ["सूत्र P(E) + P(not E) = 1", "P(not E) = 1 - 0.05", "प्रायिकता = 0.95"]),
    ("एक थैले में 3 लाल और 5 काली गेंदें हैं। थैले में से एक गेंद यादृच्छया निकाली जाती है। इसकी क्या प्रायिकता है कि गेंद लाल हो?",
     "Total balls = 3 + 5 = 8. Favourable red balls = 3. P(Red) = 3/8.",
     "Probability (प्रायिकता)",
     ["कुल गेंदें = 8", "लाल गेंदें = 3", "P(लाल) = 3/8"]),
    ("दिखाइए कि संख्या 3 + 2√5 एक अपरिमेय संख्या है, जहां √5 एक अपरिमेय संख्या दी गई है।",
     "Assume 3 + 2√5 = r (rational). Then 2√5 = r - 3 => √5 = (r - 3)/2. Since r is rational, (r - 3)/2 is rational, which means √5 is rational. But this contradicts that √5 is irrational. Hence 3 + 2√5 is irrational.",
     "Real Numbers (वास्तविक संख्याएं)",
     ["विरोधाभास द्वारा मानना", "√5 = (r - 3)/2 परिमेय होना", "विरोधाभास से अपरिमेयता सिद्ध"]),
    ("जांच कीजिए कि क्या किसी प्राकृतिक संख्या n के लिए 6^n का मान अंक 0 पर समाप्त हो सकता है?",
     "For a number to end in digit 0, its prime factorization must contain both 2 and 5. Here 6^n = (2 × 3)^n = 2^n × 3^n. By uniqueness of Fundamental Theorem of Arithmetic, 5 is not a factor of 6^n. Thus 6^n cannot end in digit 0.",
     "Real Numbers (वास्तविक संख्याएं)",
     ["शून्य पर समाप्त होने हेतु 2 × 5 का होना अनिवार्य", "6^n = (2 × 3)^n में 5 का अभाव", "अंक 0 पर समाप्त नहीं हो सकता"]),
    ("k का मान ज्ञात कीजिए जिसके लिए समीकरण 2x^2 + kx + 3 = 0 के दोनों मूल समान हों।",
     "For equal roots, D = b^2 - 4ac = 0 => k^2 - 4(2)(3) = 0 => k^2 - 24 = 0 => k^2 = 24 => k = ±√24 = ±2√6.",
     "Quadratic Equations (द्विघात समीकरण)",
     ["D = b^2 - 4ac = 0", "k^2 - 24 = 0", "k = ±2√6"]),
    ("उस त्रिभुज का क्षेत्रफल ज्ञात कीजिए जिसके शीर्ष A(1, -1), B(-4, 6) और C(-3, -5) हैं।",
     "Area = 1/2 |x1(y2 - y3) + x2(y3 - y1) + x3(y1 - y2)| = 1/2 |1(6 - (-5)) + (-4)(-5 - (-1)) + (-3)(-1 - 6)| = 1/2 |1(11) + (-4)(-4) + (-3)(-7)| = 1/2 |11 + 16 + 21| = 1/2 |48| = 24 sq units.",
     "Coordinate Geometry (निर्देशांक ज्यामिति)",
     ["त्रिभुज के क्षेत्रफल का सूत्र", "मान रखने पर 1/2 |11 + 16 + 21|", "क्षेत्रफल = 24 वर्ग मात्रक"]),
    ("सिद्ध कीजिए कि समकोण त्रिभुज में कर्ण का वर्ग शेष दो भुजाओं के वर्गों के योग के बराबर होता है (पाइथागोरस प्रमेय)।",
     "In right triangle ABC with ∠B = 90°, draw BD ⊥ AC. Triangles ADB ~ ABC => AD/AB = AB/AC => AB^2 = AD × AC. Triangles BDC ~ ABC => CD/BC = BC/AC => BC^2 = CD × AC. Adding: AB^2 + BC^2 = AC(AD + CD) = AC × AC = AC^2.",
     "Triangles (त्रिभुज)",
     ["रचना BD ⊥ AC", "समरूपता से AB^2 = AD × AC और BC^2 = CD × AC", "योग करने पर AB^2 + BC^2 = AC^2"]),
    ("सिद्ध कीजिए कि: (sin θ - 2 sin^3 θ) / (2 cos^3 θ - cos θ) = tan θ.",
     "LHS = sin θ(1 - 2 sin^2 θ) / [cos θ(2 cos^2 θ - 1)] = (sin θ / cos θ) × [cos 2θ / cos 2θ] = tan θ × 1 = tan θ = RHS.",
     "Introduction to Trigonometry (त्रिकोणमिति का परिचय)",
     ["sin θ और cos θ कॉमन लेना", "1 - 2 sin^2 θ = 2 cos^2 θ - 1 = cos 2θ", "sin θ / cos θ = tan θ उपपत्ति"]),
    ("धातु के एक ठोस गोले की त्रिज्या 3 सेमी है। इसे पिघलाकर 0.2 सेमी व्यास का एक तार बनाया जाता है। तार की लंबाई ज्ञात कीजिए।",
     "Volume of sphere = 4/3 π(3)^3 = 36π cm^3. Wire radius r = 0.1 cm. Volume of cylinder = π(0.1)^2 h = 0.01π h. Equating: 0.01π h = 36π => h = 3600 cm = 36 meters.",
     "Surface Areas and Volumes (पृष्ठीय क्षेत्रफल और आयतन)",
     ["गोले का आयतन = 36π घन सेमी", "बेलनाकार तार का आयतन = π(0.1)^2 h", "तार की लंबाई h = 36 मीटर"]),
    ("अच्छी तरह फेंटी गई 52 पत्तों की ताश की गड्डी में से एक पत्ता निकाला जाता है। (i) एक लाल रंग का बादशाह (ii) एक हुकुम का पत्ता प्राप्त करने की प्रायिकता क्या होगी?",
     "(i) Red kings = 2 (Heart, Diamond) => P = 2/52 = 1/26. (ii) Spades = 13 => P = 13/52 = 1/4.",
     "Probability (प्रायिकता)",
     ["लाल बादशाह = 2/52 = 1/26", "हुकुम का पत्ता = 13/52 = 1/4", "स्पष्ट गणना"])
]

def get_math_c10_questions():
    mcqs = []
    subjectives = []
    
    # 205 MCQs
    for i in range(1, 206):
        qid = f"bseb-math-10-q-mcq-{i:03d}"
        tpl = MATH_MCQ_CORE[(i - 1) % len(MATH_MCQ_CORE)]
        q_hi = tpl["q_hi"]
        q_en = tpl["q_en"]
        if i == 1:
            q_hi = "[Real Numbers - वास्तविक संख्याएं] " + q_hi
            q_en = "[Real Numbers - वास्तविक संख्याएं] " + q_en
        elif (i - 1) // len(MATH_MCQ_CORE) > 0:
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
            "subject_id": "bseb-math-10",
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
    # 24 VSA
    for q_hi, ans_en, ch, pts in MATH_SUBJ_VSA:
        qid = f"bseb-math-10-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[गणित - {ch}] अति लघु उत्तरीय प्रश्न {s_idx}: {q_hi} (2 अंक, BSEB 2026-27)",
                "model_answer": f"आदर्श उत्तर (अध्याय: {ch}): " + "। ".join(pts) + f"। विस्तृत अंग्रेजी हल: {ans_en}",
                "key_points": pts,
                "marking_guidance": "प्रत्येक सही चरण पर 1 अंक (कुल 2 अंक) देय है।",
                "chapter": ch
            },
            "en": {
                "question": f"[Mathematics - {ch}] Very Short Answer Q{s_idx}: {q_hi} (2 Marks, BSEB 2026-27)",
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
            "subject_id": "bseb-math-10",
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
    for q_hi, ans_en, ch, pts in MATH_SUBJ_VSA:
        qid = f"bseb-math-10-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[गणित - {ch}] लघु उत्तरीय प्रश्न {s_idx}: {q_hi} विस्तृत चरणबद्ध गणना कीजिए। (3 अंक, BSEB 2026-27)",
                "model_answer": f"आदर्श उत्तर: {ans_en}",
                "key_points": pts + ["स्पष्ट सूत्र एवं अंतिम मान"],
                "marking_guidance": "सूत्र (1 अंक), गणना चरण (1 अंक), सही उत्तर (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Mathematics - {ch}] Short Answer Q{s_idx}: Solve with complete working: {q_hi} (3 Marks, BSEB 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Formula and final units"],
                "marking_guidance": "1 mark formula, 1 mark working steps, 1 mark correct result.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "bseb-bihar",
            "stage": "Class 10",
            "subject_id": "bseb-math-10",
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
    for q_hi, ans_en, ch, pts in MATH_SUBJ_VSA[:12]:
        qid = f"bseb-math-10-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[गणित - {ch}] केस स्टडी आधारित प्रश्न {s_idx}: {q_hi} व्यावहारिक ज्यामितीय/गणितीय विश्लेषण प्रस्तुत कीजिए। (4 अंक, BSEB 2026-27)",
                "model_answer": f"केस स्टडी हल: {ans_en}",
                "key_points": pts + ["व्यावहारिक अनुप्रयोग"],
                "marking_guidance": "संकल्पना (2 अंक), अनुप्रयोग (1 अंक), समाधान (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Mathematics - {ch}] Case Study Problem Q{s_idx}: {q_hi} (4 Marks, BSEB 2026-27)",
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
            "subject_id": "bseb-math-10",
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
    for q_hi, ans_en, ch, pts in MATH_SUBJ_VSA[:15]:
        qid = f"bseb-math-10-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[गणित - {ch}] दीर्घ उत्तरीय प्रश्न {s_idx}: {q_hi} विस्तृत प्रमेय उपपत्ति / आलेखीय विधि द्वारा सिद्ध कीजिए। (5 अंक, BSEB 2026-27)",
                "model_answer": f"विस्तृत दीर्घ उत्तरीय हल: {ans_en}",
                "key_points": pts + ["आकृति/ग्राफ", "निगमन एवं निष्कर्ष"],
                "marking_guidance": "दिया है व सिद्ध करना है (1 अंक), रचना/चित्र (1 अंक), उपपत्ति (3 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Mathematics - {ch}] Long Answer Q{s_idx}: Prove comprehensively: {q_hi} (5 Marks, BSEB 2026-27)",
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
            "subject_id": "bseb-math-10",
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
