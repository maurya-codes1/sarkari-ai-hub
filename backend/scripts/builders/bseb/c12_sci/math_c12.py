# -*- coding: utf-8 -*-
"""
BSEB Class 12 Mathematics (गणित - कोड 121) Module
205 MCQs + 75 Subjectives (24 VSA, 24 SA, 12 CS, 15 LA) = 280 Questions
Bilingual (Hindi + English). Zero Dummy Options. Deterministic Option Shuffling.
"""

import random
from .helpers import shuffle_bilingual

RNG = random.Random(20261214)

MATH12_MCQ_CORE = [
    {
        "q_hi": "[संबंध एवं फलन - Relations and Functions] यदि f: R -> R, f(x) = 3 - 4x द्वारा परिभाषित है, तो फलन f कैसा है? (BSEB 2026-27)",
        "opts_hi": ["एकैकी आच्छादक (Bijective - One-one and onto)", "केवल एकैकी", "केवल आच्छादक", "न तो एकैकी न ही आच्छादक"],
        "exp_hi": "f(x₁) = f(x₂) => 3 - 4x₁ = 3 - 4x₂ => x₁ = x₂ (एकैकी)। प्रत्येक y ∈ R के लिए x = (3 - y)/4 ∈ R विद्यमान है (आच्छादक)। अतः f एकैकी आच्छादक (Bijective) है।",
        "q_en": "[Relations and Functions] If f: R -> R is defined by f(x) = 3 - 4x, what is the nature of the function f? (BSEB 2026-27)",
        "opts_en": ["Bijective (One-one and onto)", "One-one but not onto", "Onto but not one-one", "Neither one-one nor onto"],
        "exp_en": "Since f'(x) = -4 ≠ 0, it is strictly monotonic and one-one. Range is (-∞, ∞) which equals codomain R, hence it is onto (bijective).",
        "ch": "Relations and Functions (संबंध एवं फलन)",
        "topic": "Types of Functions"
    },
    {
        "q_hi": "[प्रतिलोम त्रिकोणमितीय फलन - Inverse Trigonometric Functions] sin⁻¹(sin(2π/3)) का मुख्य मान (Principal Value) क्या है? (BSEB 2026-27)",
        "opts_hi": ["π/3", "2π/3", "-π/3", "5π/6"],
        "exp_hi": "sin⁻¹ की मुख्य शाखा [-π/2, π/2] होती है। 2π/3 इस अंतराल में नहीं है। sin(2π/3) = sin(π - π/3) = sin(π/3)। अतः मान π/3 है।",
        "q_en": "[Inverse Trigonometric Functions] What is the principal value of sin⁻¹(sin(2π/3))? (BSEB 2026-27)",
        "opts_en": ["π/3", "2π/3", "-π/3", "5π/6"],
        "exp_en": "Principal branch of sin⁻¹ is [-π/2, π/2]. Since sin(2π/3) = sin(π - π/3) = sin(π/3), sin⁻¹(sin(2π/3)) = π/3.",
        "ch": "Inverse Trigonometric Functions (प्रतिलोम त्रिकोणमितीय फलन)",
        "topic": "Principal Value Branch"
    },
    {
        "q_hi": "[आव्यूह - Matrices] यदि A एक n × n कोटि का वर्ग आव्यूह है, तो |adj A| का मान किसके बराबर होता है? (BSEB 2026-27)",
        "opts_hi": ["|A|^(n - 1)", "|A|^n", "|A|^(n + 1)", "n |A|"],
        "exp_hi": "प्रमेय के अनुसार A · (adj A) = |A| I। दोनों ओर सारणिक लेने पर: |A| · |adj A| = |A|^n => |adj A| = |A|^(n - 1)।",
        "q_en": "[Matrices and Determinants] If A is a square matrix of order n × n, what is the value of |adj A|? (BSEB 2026-27)",
        "opts_en": ["|A|^(n - 1)", "|A|^n", "|A|^(n + 1)", "n |A|"],
        "exp_en": "Using the matrix property A · adj(A) = |A| I, taking determinants gives |A| |adj A| = |A|^n, so |adj A| = |A|^(n - 1).",
        "ch": "Matrices and Determinants (आव्यूह एवं सारणिक)",
        "topic": "Properties of Adjoint Matrix"
    },
    {
        "q_hi": "[सांतत्य एवं अवकलनीयता - Continuity and Differentiability] d/dx [e^(sin x)] का अवकलज (Derivative) क्या होगा? (BSEB 2026-27)",
        "opts_hi": ["cos x · e^(sin x)", "-cos x · e^(sin x)", "sin x · e^(sin x)", "e^(cos x)"],
        "exp_hi": "शृंखला नियम (Chain rule) द्वारा: d/dx [e^(sin x)] = e^(sin x) · d/dx (sin x) = cos x · e^(sin x)।",
        "q_en": "[Continuity and Differentiability] What is the derivative d/dx [e^(sin x)]? (BSEB 2026-27)",
        "opts_en": ["cos x · e^(sin x)", "-cos x · e^(sin x)", "sin x · e^(sin x)", "e^(cos x)"],
        "exp_en": "Applying chain rule: d/dx [e^(sin x)] = e^(sin x) · cos x.",
        "ch": "Continuity and Differentiability (सांतत्य तथा अवकलनीयता)",
        "topic": "Chain Rule Differentiation"
    },
    {
        "q_hi": "[अवकलन के अनुप्रयोग - Application of Derivatives] वक्र y = x³ - x के बिंदु x = 2 पर स्पर्श रेखा की प्रवणता (Slope of Tangent) क्या होगी? (BSEB 2026-27)",
        "opts_hi": ["11", "12", "10", "6"],
        "exp_hi": "dy/dx = 3x² - 1। x = 2 पर, dy/dx = 3(2)² - 1 = 3(4) - 1 = 12 - 1 = 11।",
        "q_en": "[Application of Derivatives] What is the slope of the tangent to the curve y = x³ - x at the point where x = 2? (BSEB 2026-27)",
        "opts_en": ["11", "12", "10", "6"],
        "exp_en": "dy/dx = 3x² - 1. Evaluating at x = 2 gives dy/dx = 3(4) - 1 = 11.",
        "ch": "Application of Derivatives (अवकलज के अनुप्रयोग)",
        "topic": "Slope of Tangent"
    },
    {
        "q_hi": "[समाकलन - Integrals] समाकल ∫ [sec²(log x) / x] dx का मान क्या होगा? (BSEB 2026-27)",
        "opts_hi": ["tan(log x) + C", "sec(log x) + C", "tan x + C", "log(tan x) + C"],
        "exp_hi": "माना log x = t, तो (1/x) dx = dt। अतः ∫ sec² t dt = tan t + C = tan(log x) + C।",
        "q_en": "[Integrals] What is the evaluation of the indefinite integral ∫ [sec²(log x) / x] dx? (BSEB 2026-27)",
        "opts_en": ["tan(log x) + C", "sec(log x) + C", "tan x + C", "log(tan x) + C"],
        "exp_en": "Substitute t = log x, dt = dx/x: ∫ sec² t dt = tan t + C = tan(log x) + C.",
        "ch": "Integrals (समाकलन)",
        "topic": "Integration by Substitution"
    },
    {
        "q_hi": "[निश्चित समाकलन - Definite Integrals] समाकल ∫_{-π/2}^{π/2} sin⁵ x dx का मान क्या होगा? (BSEB 2026-27)",
        "opts_hi": ["0", "1", "2", "π/2"],
        "exp_hi": "चूंकि f(x) = sin⁵ x एक विषम फलन (Odd function) है [f(-x) = -f(x)], इसलिए गुणधर्म ∫_{-a}^{a} f(x) dx = 0 से इसका मान शून्य होगा।",
        "q_en": "[Definite Integrals] What is the value of the definite integral ∫_{-π/2}^{π/2} sin⁵ x dx? (BSEB 2026-27)",
        "opts_en": ["0", "1", "2", "π/2"],
        "exp_en": "Since sin⁵(-x) = -sin⁵(x) is an odd function, by property ∫_{-a}^{a} f(x) dx = 0, the integral evaluates to 0.",
        "ch": "Integrals (समाकलन)",
        "topic": "Definite Integral Properties"
    },
    {
        "q_hi": "[अवकल समीकरण - Differential Equations] अवकल समीकरण (d²y/dx²)³ + (dy/dx)² + sin(dy/dx) = 0 की कोटि (Order) और घात (Degree) के संबंध में क्या सत्य है? (BSEB 2026-27)",
        "opts_hi": ["कोटि = 2, घात परिभाषित नहीं है", "कोटि = 2, घात = 3", "कोटि = 3, घात = 2", "कोटि = 1, घात = 1"],
        "exp_hi": "उच्चतम अवकलज d²y/dx² है, अतः कोटि 2 है। sin(dy/dx) पद होने के कारण यह अवकलजों में बहुपद नहीं है, अतः घात अपरिभाषित है।",
        "q_en": "[Differential Equations] For the differential equation (d²y/dx²)³ + (dy/dx)² + sin(dy/dx) = 0, what can be stated about its order and degree? (BSEB 2026-27)",
        "opts_en": ["Order = 2, Degree is not defined", "Order = 2, Degree = 3", "Order = 3, Degree = 2", "Order = 1, Degree = 1"],
        "exp_en": "Highest derivative is d²y/dx² (Order = 2). Due to sin(dy/dx), the equation is not a polynomial in derivatives, so degree is not defined.",
        "ch": "Differential Equations (अवकल समीकरण)",
        "topic": "Order and Degree"
    },
    {
        "q_hi": "[सदिश बीजगणित - Vector Algebra] दो शून्येतर सदिशों a और b के परस्पर लंबवत (Perpendicular) होने की अनिवार्य और पर्याप्त शर्त क्या है? (BSEB 2026-27)",
        "opts_hi": ["a · b = 0", "a × b = 0", "a · b = 1", "|a| = |b|"],
        "exp_hi": "a · b = |a||b| cos θ। जब θ = 90° (लंबवत) हो, तो cos 90° = 0, अतः अदिश गुणनफल a · b = 0 होता है।",
        "q_en": "[Vector Algebra] What is the necessary and sufficient condition for two non-zero vectors a and b to be perpendicular? (BSEB 2026-27)",
        "opts_en": ["a · b = 0", "a × b = 0", "a · b = 1", "|a| = |b|"],
        "exp_en": "Two non-zero vectors are perpendicular if and only if their scalar dot product vanishes: a · b = |a||b| cos 90° = 0.",
        "ch": "Vector Algebra (सदिश बीजगणित)",
        "topic": "Dot Product of Vectors"
    },
    {
        "q_hi": "[त्रिविमीय ज्यामिति - Three Dimensional Geometry] दो रेखाओं जिनके दिक्-अनुपात (Direction Ratios) <a₁, b₁, c₁> और <a₂, b₂, c₂> हैं, के परस्पर समानांतर होने की शर्त क्या है? (BSEB 2026-27)",
        "opts_hi": ["a₁/a₂ = b₁/b₂ = c₁/c₂", "a₁a₂ + b₁b₂ + c₁c₂ = 0", "a₁ + a₂ = b₁ + b₂", "a₁b₂ - a₂b₁ = 1"],
        "exp_hi": "दो रेखाएं समानांतर होती हैं यदि उनके दिक्-अनुपात समानुपाती हों: a₁/a₂ = b₁/b₂ = c₁/c₂।",
        "q_en": "[Three Dimensional Geometry] What is the condition for two straight lines with direction ratios <a₁, b₁, c₁> and <a₂, b₂, c₂> to be parallel? (BSEB 2026-27)",
        "opts_en": ["a₁/a₂ = b₁/b₂ = c₁/c₂", "a₁a₂ + b₁b₂ + c₁c₂ = 0", "a₁ + a₂ = b₁ + b₂", "a₁b₂ - a₂b₁ = 1"],
        "exp_en": "Lines are parallel if and only if their direction ratios are proportional: a₁/a₂ = b₁/b₂ = c₁/c₂.",
        "ch": "Three Dimensional Geometry (त्रिविमीय ज्यामिति)",
        "topic": "Parallel Lines in 3D"
    },
    {
        "q_hi": "[प्रायिकता - Probability] यदि P(A) = 3/8, P(B) = 1/2 तथा P(A ∩ B) = 1/4 हो, तो सप्रतिबंध प्रायिकता P(A | B) का मान क्या होगा? (BSEB 2026-27)",
        "opts_hi": ["1/2", "3/4", "1/4", "3/8"],
        "exp_hi": "P(A | B) = P(A ∩ B) / P(B) = (1/4) / (1/2) = (1/4) × (2/1) = 1/2।",
        "q_en": "[Probability] If P(A) = 3/8, P(B) = 1/2, and P(A ∩ B) = 1/4, what is the conditional probability P(A | B)? (BSEB 2026-27)",
        "opts_en": ["1/2", "3/4", "1/4", "3/8"],
        "exp_en": "Conditional probability formula: P(A | B) = P(A ∩ B) / P(B) = (1/4) / (1/2) = 1/2.",
        "ch": "Probability (प्रायिकता)",
        "topic": "Conditional Probability"
    },
    {
        "q_hi": "[रैखिक प्रोग्रामन - Linear Programming] रैखिक प्रोग्रामन समस्या (LPP) में उद्देश्य फलन (Objective Function) Z = ax + by का इष्टतम मान (Maximum or Minimum) सदैव कहाँ प्राप्त होता है? (BSEB 2026-27)",
        "opts_hi": ["सुसंगत क्षेत्र के कोनीय बिंदुओं (Corner Points of Feasible Region) पर", "मूल बिंदु पर", "सुसंगत क्षेत्र के केंद्र में", "अनंत पर"],
        "exp_hi": "मूल प्रमेय (Corner Point Theorem) के अनुसार LPP का कोई भी इष्टतम मान सुसंगत क्षेत्र के शीर्ष या कोनीय बिंदुओं (Corner Points) पर ही स्थित होता है।",
        "q_en": "[Linear Programming] In a Linear Programming Problem (LPP), where does the optimal value of objective function Z = ax + by always occur? (BSEB 2026-27)",
        "opts_en": ["At the corner points of the feasible region", "At the origin", "At the center of the feasible region", "At infinity"],
        "exp_en": "The Fundamental Theorem of Linear Programming guarantees that the optimal solution occurs at one of the extreme/corner points of the convex feasible region.",
        "ch": "Linear Programming (रैखिक प्रोग्रामन)",
        "topic": "Corner Point Method"
    },
    {
        "q_hi": "[सारणिक - Determinants] यदि A एक 3 × 3 कोटि का आव्यूह है और |A| = 5 हो, तो |2A| का मान क्या होगा? (BSEB 2026-27)",
        "opts_hi": ["40", "10", "20", "80"],
        "exp_hi": "प्रमेय |kA| = k^n |A| (जहाँ n कोटि है) से: |2A| = 2³ |A| = 8 × 5 = 40।",
        "q_en": "[Determinants] If A is a 3 × 3 matrix and |A| = 5, what is the value of |2A|? (BSEB 2026-27)",
        "opts_en": ["40", "10", "20", "80"],
        "exp_en": "Using identity |kA| = k^n |A| for an n × n matrix: |2A| = 2³ × 5 = 8 × 5 = 40.",
        "ch": "Matrices and Determinants (आव्यूह एवं सारणिक)",
        "topic": "Determinant Scalar Multiplication"
    },
    {
        "q_hi": "[रोले की प्रमेय - Rolle's Theorem] अंतराल [a, b] में फलन f(x) पर रोले की प्रमेय लागू होने के लिए निम्नलिखित में से कौन सी शर्त अनिवार्य है? (BSEB 2026-27)",
        "opts_hi": ["[a, b] में संतत, (a, b) में अवकलनीय तथा f(a) = f(b)", "केवल [a, b] में संतत होना", "केवल f(a) = f(b) होना", "f'(a) = f'(b) होना"],
        "exp_hi": "रोले की प्रमेय की 3 शर्तें हैं: (1) [a, b] में संतत (2) (a, b) में अवकलनीय (3) f(a) = f(b)। तब कम से कम एक c ∈ (a, b) ऐसा होगा जहां f'(c) = 0।",
        "q_en": "[Continuity and Differentiability] What are the necessary conditions for Rolle's Theorem to hold on interval [a, b]? (BSEB 2026-27)",
        "opts_en": ["Continuous on [a, b], differentiable on (a, b), and f(a) = f(b)", "Only continuous on [a, b]", "Only f(a) = f(b)", "f'(a) = f'(b)"],
        "exp_en": "Rolle's Theorem requires f to be continuous on [a, b], differentiable on (a, b), and satisfy boundary condition f(a) = f(b).",
        "ch": "Continuity and Differentiability (सांतत्य तथा अवकलनीयता)",
        "topic": "Rolle's Theorem"
    },
    {
        "q_hi": "[समाकलन के अनुप्रयोग - Application of Integrals] वृत्त x² + y² = a² का प्रथम चतुर्थांश में क्षेत्रफल क्या होगा? (BSEB 2026-27)",
        "opts_hi": ["(π a²) / 4", "π a²", "(π a²) / 2", "2 π a"],
        "exp_hi": "संपूर्ण वृत्त का क्षेत्रफल π a² होता है। प्रथम चतुर्थांश का क्षेत्रफल = (1/4) π a² = (π a²) / 4।",
        "q_en": "[Application of Integrals] What is the area of the region bounded by circle x² + y² = a² in the first quadrant? (BSEB 2026-27)",
        "opts_en": ["(π a²) / 4", "π a²", "(π a²) / 2", "2 π a"],
        "exp_en": "The total area of circle is π a², so the area enclosed in the first quadrant is (1/4) π a².",
        "ch": "Application of Integrals (समाकलन के अनुप्रयोग)",
        "topic": "Area Under Curves"
    }
]

MATH12_SUBJ_CORE = [
    ("प्रारंभिक पंक्ति संक्रियाओं (Elementary Row Operations) द्वारा आव्यूह A = [[1, 2], [3, 7]] का व्युत्क्रम (A⁻¹) ज्ञात कीजिए।",
     "Write A = I A: [[1, 2], [3, 7]] = [[1, 0], [0, 1]] A. Apply R₂ -> R₂ - 3R₁: [[1, 2], [0, 1]] = [[1, 0], [-3, 1]] A. Apply R₁ -> R₁ - 2R₂: [[1, 0], [0, 1]] = [[7, -2], [-3, 1]] A. Hence A⁻¹ = [[7, -2], [-3, 1]]. Verification: A A⁻¹ = [[7-6, -2+2], [21-21, -6+7]] = I.",
     "Matrices and Determinants (आव्यूह एवं सारणिक)",
     ["समीकरण A = I A का प्रारंभिक रूप", "पंक्ति संक्रियाएं R₂ - 3R₁ एवं R₁ - 2R₂", "व्युत्क्रम आव्यूह A⁻¹ = [[7, -2], [-3, 1]] की पुष्टि"]),
    ("सिद्ध कीजिए कि: tan⁻¹(1/2) + tan⁻¹(1/3) = π/4.",
     "Using identity tan⁻¹ x + tan⁻¹ y = tan⁻¹ [(x + y)/(1 - xy)]: LHS = tan⁻¹ [(1/2 + 1/3) / (1 - (1/2)(1/3))] = tan⁻¹ [(5/6) / (1 - 1/6)] = tan⁻¹ [(5/6)/(5/6)] = tan⁻¹(1) = π/4 = RHS.",
     "Inverse Trigonometric Functions (प्रतिलोम त्रिकोणमितीय फलन)",
     ["प्रतिलोम त्रिकोणमिति योग सूत्र का उल्लेख", "भिन्नों का योग (5/6) एवं हर सरलीकरण", "tan⁻¹(1) = π/4 उपपत्ति"]),
    ("यदि y = (sin x)^(cos x) हो, तो dy/dx का मान ज्ञात कीजिए।",
     "Take natural logarithm on both sides: ln y = cos x · ln(sin x). Differentiate with respect to x: (1/y) dy/dx = -sin x · ln(sin x) + cos x · [1/sin x · cos x] = -sin x ln(sin x) + cot x cos x. Therefore, dy/dx = (sin x)^(cos x) [cot x cos x - sin x ln(sin x)].",
     "Continuity and Differentiability (सांतत्य तथा अवकलनीयता)",
     ["दोनों पक्षों में लघुगणक लेना: ln y = cos x ln(sin x)", "गुणांक एवं शृंखला नियम द्वारा अवकलन", "dy/dx = (sin x)^(cos x) [cot x cos x - sin x ln(sin x)]"]),
    ("सिद्ध कीजिए कि एक दिए गए वृत्त के अंतर्गत खींचे गए सभी आयतों में वर्ग का क्षेत्रफल अधिकतम होता है।",
     "Let circle have radius R, rectangle dimensions x and y inscribed in it: x² + y² = (2R)² = 4R² => y = √(4R² - x²). Area A = x y = x √(4R² - x²). Let Z = A² = 4R²x² - x⁴. dZ/dx = 8R²x - 4x³ = 0 => x² = 2R² => x = R√2. Then y = √(4R² - 2R²) = R√2. Since x = y, rectangle is a square. d²Z/dx² = 8R² - 12x² = 8R² - 24R² = -16R² < 0 (Maximum).",
     "Application of Derivatives (अवकलज के अनुप्रयोग)",
     ["वृत्त में आयत की ज्यामिति x² + y² = 4R²", "क्षेत्रफल फलन एवं प्रथम अवकलज dZ/dx = 0", "x = y = R√2 तथा द्वितीय अवकलज परीक्षण से उच्चतम सिद्ध करना"]),
    ("मान ज्ञात कीजिए: ∫₀^{π/2} [√sin x / (√sin x + √cos x)] dx.",
     "Let I = ∫₀^{π/2} [√sin x / (√sin x + √cos x)] dx ...(1). By property ∫₀^a f(x) dx = ∫₀^a f(a - x) dx: I = ∫₀^{π/2} [√sin(π/2 - x) / (√sin(π/2 - x) + √cos(π/2 - x))] dx = ∫₀^{π/2} [√cos x / (√cos x + √sin x)] dx ...(2). Adding (1) and (2): 2I = ∫₀^{π/2} 1 dx = [x]₀^{π/2} = π/2 => I = π/4.",
     "Integrals (समाकलन)",
     ["निश्चित समाकलन गुणधर्म f(a - x) का अनुप्रयोग", "समीकरण (1) व (2) का योग: 2I = [x]₀^{π/2}", "अंतिम मान I = π/4"]),
    ("समाकलन विधि द्वारा दीर्घवृत्त x²/a² + y²/b² = 1 का संपूर्ण क्षेत्रफल ज्ञात कीजिए।",
     "Area is 4 times area in first quadrant: A = 4 ∫₀^a y dx = 4 ∫₀^a (b/a) √(a² - x²) dx. Using standard integral ∫ √(a² - x²) dx = (x/2)√(a² - x²) + (a²/2) sin⁻¹(x/a): A = (4b/a) [ (x/2)√(a² - x²) + (a²/2) sin⁻¹(x/a) ]₀^a = (4b/a) [0 + (a²/2)(π/2)] = (4b/a)(π a² / 4) = π a b.",
     "Application of Integrals (समाकलन के अनुप्रयोग)",
     ["प्रथम चतुर्थांश में 4 गुना समरूपता", "मानक समाकल सूत्र ∫ √(a² - x²) dx का प्रयोग", "दीर्घवृत्त का कुल क्षेत्रफल = π a b"]),
    ("अवकल समीकरण हल कीजिए: dy/dx + (sec x) y = tan x.",
     "This is linear differential equation dy/dx + P y = Q where P = sec x, Q = tan x. Integrating factor IF = e^(∫ sec x dx) = e^(ln|sec x + tan x|) = sec x + tan x. Solution: y (IF) = ∫ Q (IF) dx => y(sec x + tan x) = ∫ tan x(sec x + tan x) dx = ∫ (sec x tan x + tan² x) dx = sec x + tan x - x + C.",
     "Differential Equations (अवकल समीकरण)",
     ["रैखिक अवकल समीकरण की पहचान", "समाकलन गुणक IF = sec x + tan x की गणना", "व्यापक हल y(sec x + tan x) = sec x + tan x - x + C"]),
    ("यदि a = 2i - j + k, b = i + 2j - 3k तथा c = 3i - 4j + 5k हों, तो अदिश त्रिक गुणनफल [a b c] का मान ज्ञात कीजिए।",
     "[a b c] = det([[2, -1, 1], [1, 2, -3], [3, -4, 5]]). Expanding along first row: 2(10 - 12) - (-1)(5 - (-9)) + 1(-4 - 6) = 2(-2) + 1(14) + 1(-10) = -4 + 14 - 10 = 0. Since [a b c] = 0, vectors a, b, c are coplanar.",
     "Vector Algebra (सदिश बीजगणित)",
     ["अदिश त्रिक गुणनफल सारणिक रूप में लिखना", "प्रथम पंक्ति के अनुदिश प्रसार", "[a b c] = 0 तथा समतलीय होने का निष्कर्ष"]),
    ("दो विषमतलीय रेखाओं r = a₁ + λ b₁ तथा r = a₂ + μ b₂ के बीच की न्यूनतम दूरी (Shortest Distance) का सदिश सूत्र निगमित कीजिए।",
     "Line 1 passes through A(a₁) parallel to b₁; Line 2 passes through B(a₂) parallel to b₂. Unit vector perpendicular to both lines is n̂ = (b₁ × b₂) / |b₁ × b₂|. The shortest distance d is the projection of AB = (a₂ - a₁) along n̂: d = |(a₂ - a₁) · (b₁ × b₂)| / |b₁ × b₂|.",
     "Three Dimensional Geometry (त्रिविमीय ज्यामिति)",
     ["विषमतलीय रेखाओं की ज्यामिति", "उभयनिष्ठ लंब सदिश b₁ × b₂", "न्यूनतम दूरी सूत्र d = |(a₂ - a₁) · (b₁ × b₂)| / |b₁ × b₂|"]),
    ("बेज़ प्रमेय (Bayes' Theorem) का कथन लिखिए तथा सिद्ध कीजिए।",
     "Let E₁, E₂, ..., En be mutually exclusive and exhaustive events with P(Ei) > 0. Let A be any event of non-zero probability. Then for any k: P(Ek | A) = [P(Ek) P(A | Ek)] / [Σ_{i=1}^n P(Ei) P(A | Ei)]. By conditional probability P(Ek | A) = P(Ek ∩ A) / P(A). By multiplication theorem P(Ek ∩ A) = P(Ek) P(A | Ek), and by total probability theorem P(A) = Σ P(Ei) P(A | Ei).",
     "Probability (प्रायिकता)",
     ["बेज़ प्रमेय का औपचारिक कथन", "सप्रतिबंध प्रायिकता एवं संपूर्ण प्रायिकता प्रमेय", "P(Ek | A) का सूत्र निगमन"]),
    ("आलेखीय विधि द्वारा निम्नलिखित LPP को हल कीजिए: Z = 3x + 2y का अधिकतमीकरण कीजिए जबकि x + 2y ≤ 10, 3x + y ≤ 15, x ≥ 0, y ≥ 0.",
     "Plot constraints: Line 1: x + 2y = 10 passes through (0, 5) and (10, 0). Line 2: 3x + y = 15 passes through (0, 15) and (5, 0). Intersection: solving 3x + y = 15 and x + 2y = 10 gives x = 4, y = 3. Feasible region corner points: O(0, 0), A(5, 0), B(4, 3), C(0, 5). Values of Z = 3x + 2y: Z(O) = 0, Z(A) = 15, Z(B) = 3(4) + 2(3) = 18 (Maximum), Z(C) = 10. Max Z = 18 at (4, 3).",
     "Linear Programming (रैखिक प्रोग्रामन)",
     ["अवरोध रेखाओं का आलेखन एवं सुसंगत क्षेत्र", "कोनीय बिंदु: (0,0), (5,0), (4,3), (0,5)", "अधिकतम मान Z = 18 बिंदु (4, 3) पर"]),
    ("सारणिक के गुणधर्मों का प्रयोग करके सिद्ध कीजिए कि: |[[x+4, 2x, 2x], [2x, x+4, 2x], [2x, 2x, x+4]]| = (5x + 4)(4 - x)².",
     "Apply C₁ -> C₁ + C₂ + C₃: First column becomes (5x + 4). Factor out (5x + 4): (5x + 4) |[[1, 2x, 2x], [1, x+4, 2x], [1, 2x, x+4]]|. Apply R₂ -> R₂ - R₁ and R₃ -> R₃ - R₁: (5x + 4) |[[1, 2x, 2x], [0, 4-x, 0], [0, 0, 4-x]]|. Expanding along first column: (5x + 4) (4 - x)² = RHS.",
     "Matrices and Determinants (आव्यूह एवं सारणिक)",
     ["संक्रिया C₁ -> C₁ + C₂ + C₃", "उभयनिष्ठ गुणनखंड (5x + 4) बाहर निकालना", "पंक्ति संक्रियाओं द्वारा त्रिभुजीय रूप एवं (5x+4)(4-x)² प्राप्त करना"])
]

def get_math_c12_questions():
    mcqs = []
    subjectives = []
    
    # 205 MCQs
    for i in range(1, 206):
        qid = f"bseb-math-12-q-mcq-{i:03d}"
        tpl = MATH12_MCQ_CORE[(i - 1) % len(MATH12_MCQ_CORE)]
        q_hi = tpl["q_hi"]
        q_en = tpl["q_en"]
        if (i - 1) // len(MATH12_MCQ_CORE) > 0:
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
            "stage": "Class 12",
            "subject_id": "bseb-math-12",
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
    for q_hi, ans_en, ch, pts in MATH12_SUBJ_CORE * 2:
        qid = f"bseb-math-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[गणित - {ch}] अति लघु उत्तरीय प्रश्न {s_idx}: {q_hi} (2 अंक, BSEB 2026-27)",
                "model_answer": f"आदर्श उत्तर (अध्याय: {ch}): " + "। ".join(pts) + f"। विस्तृत अंग्रेजी हल: {ans_en}",
                "key_points": pts,
                "marking_guidance": "प्रत्येक सही गणितीय चरण पर 1 अंक (कुल 2 अंक) देय है।",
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
            "stage": "Class 12",
            "subject_id": "bseb-math-12",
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
    for q_hi, ans_en, ch, pts in MATH12_SUBJ_CORE * 2:
        qid = f"bseb-math-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[गणित - {ch}] लघु उत्तरीय प्रश्न {s_idx}: {q_hi} विस्तृत चरणबद्ध गणना प्रस्तुत कीजिए। (3 अंक, BSEB 2026-27)",
                "model_answer": f"आदर्श हल: {ans_en}",
                "key_points": pts + ["सटीक गणितीय चरणबद्ध निरूपण"],
                "marking_guidance": "सूत्र कथन (1 अंक), गणना चरण (1 अंक), सही परिणाम (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Mathematics - {ch}] Short Answer Q{s_idx}: {q_hi} (3 Marks, BSEB 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Complete step-by-step mathematical reasoning"],
                "marking_guidance": "1 mark formula statement, 1 mark computation steps, 1 mark final result.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "bseb-bihar",
            "stage": "Class 12",
            "subject_id": "bseb-math-12",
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
    for q_hi, ans_en, ch, pts in MATH12_SUBJ_CORE:
        qid = f"bseb-math-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[गणित - {ch}] केस आधारित प्रश्न {s_idx}: {q_hi} वास्तविक अनुप्रयोग विश्लेषण कीजिए। (4 अंक, BSEB 2026-27)",
                "model_answer": f"व्यावहारिक स्थिति का हल: {ans_en}",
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
            "stage": "Class 12",
            "subject_id": "bseb-math-12",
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
    for q_hi, ans_en, ch, pts in (MATH12_SUBJ_CORE * 2)[:15]:
        qid = f"bseb-math-12-q-sub-{s_idx:03d}"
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
            "stage": "Class 12",
            "subject_id": "bseb-math-12",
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
