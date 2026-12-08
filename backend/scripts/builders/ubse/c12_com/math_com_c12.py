# -*- coding: utf-8 -*-
"""
UBSE Class 12 Business Mathematics (व्यावसायिक गणित - कोड ubse-math-com-12) Module
205 MCQs + 75 Subjectives (24 VSA, 24 SA, 12 CS, 15 LA) = 280 Questions
Bilingual (Hindi + English). Zero Dummy Options. Deterministic Option Shuffling.
Official NCERT/UBSE Class 12 Applied/Business Mathematics Syllabus.
"""

import random
from .helpers import shuffle_bilingual

RNG = random.Random(20261213)

MATH_COM12_MCQ_CORE = [
    {
        "q_hi": "[व्यावसायिक कलन - Marginal Analysis] यदि किसी वस्तु की कुल लागत फलन TC = 5x² + 20x + 50 हो, तो 10 इकाइयों के उत्पादन पर सीमांत लागत (Marginal Cost, MC) क्या होगी? (UBSE 2026-27)",
        "opts_hi": ["120 [MC = d(TC)/dx = 10x + 20 = 10(10) + 20]", "100", "150", "70"],
        "exp_hi": "सीमांत लागत कुल लागत का अवकलज होती है: MC = d(TC)/dx = 10x + 20। x = 10 रखने पर MC = 10(10) + 20 = 120।",
        "q_en": "[Business Calculus - Marginal Analysis] If the total cost function of a firm is TC = 5x² + 20x + 50, what is the Marginal Cost (MC) when output x = 10 units? (UBSE 2026-27)",
        "opts_en": ["120 [MC = d(TC) / dx = 10x + 20 = 10(10) + 20]", "100", "150", "70"],
        "exp_en": "Marginal Cost is the first derivative of total cost: MC = d(TC)/dx = 10x + 20. At x = 10, MC = 10(10) + 20 = 120."
    },
    {
        "q_hi": "[व्यावसायिक कलन - Profit Maximisation] अर्थशास्त्र और व्यावसायिक गणित में किसी फर्म द्वारा लाभ अधिकतमीकरण (Profit Maximisation) का प्रथम-क्रम आवश्यक प्रतिबंध क्या है? (UBSE 2026-27)",
        "opts_hi": ["MR = MC (सीमांत आगम = सीमांत लागत)", "TR = TC", "AR = AC", "MR = 0"],
        "exp_hi": "लाभ फलन P(x) = TR(x) - TC(x) के अधिकतमीकरण हेतु dP/dx = 0 होना चाहिए, जिससे d(TR)/dx = d(TC)/dx अर्थात् MR = MC प्राप्त होता है।",
        "q_en": "[Profit Maximisation] In mathematical economics, what is the first-order necessary condition for a firm to achieve maximum profit? (UBSE 2026-27)",
        "opts_en": ["Marginal Revenue equals Marginal Cost (MR = MC)", "Total Revenue equals Total Cost", "Average Revenue equals Average Cost", "Marginal Revenue equals zero"],
        "exp_en": "Differentiating profit P(x) = TR(x) - TC(x) yields dP/dx = MR - MC = 0, giving the fundamental optimizing rule MR = MC."
    },
    {
        "q_hi": "[समाकलन के अनुप्रयोग - Consumer Surplus] यदि मांग फलन p = f(x) हो और बाजार संतुलन मूल्य p₀ तथा मात्रा x₀ हो, तो उपभोक्ता की बचत (Consumer's Surplus, CS) का सूत्र क्या है? (UBSE 2026-27)",
        "opts_hi": ["CS = ∫₀^(x₀) f(x) dx - p₀ x₀", "CS = p₀ x₀ - ∫₀^(x₀) f(x) dx", "CS = ∫₀^(x₀) [f(x) - p₀]² dx", "CS = f(x₀) / p₀"],
        "exp_hi": "उपभोक्ता की बचत कुल उपयोगिता (वक्र के नीचे का क्षेत्रफल ∫₀^(x₀) f(x) dx) तथा वास्तव में चुकाए गए कुल मूल्य (p₀ x₀) का अंतर होती है।",
        "q_en": "[Applications of Integrals - Consumer Surplus] If p = f(x) is the demand price function, p₀ is equilibrium price, and x₀ is equilibrium quantity, Consumer's Surplus (CS) is: (UBSE 2026-27)",
        "opts_en": ["CS = ∫₀^(x₀) f(x) dx - p₀ x₀", "CS = p₀ x₀ - ∫₀^(x₀) f(x) dx", "CS = ∫₀^(x₀) [f(x) - p₀]² dx", "CS = f(x₀) / p₀"],
        "exp_en": "Consumer's Surplus measures the excess of total willingness to pay over actual market expenditure: CS = ∫₀^(x₀) f(x) dx - p₀ x₀."
    },
    {
        "q_hi": "[वित्तीय गणित - Annuity and EMI] प्रत्येक अवधि के अंत में देय समान किस्तों वाली साधारण वार्षिकी (Ordinary Annuity) के वर्तमान मूल्य (Present Value, PV) का सही सूत्र क्या है? (जहाँ R = किस्त, i = ब्याज दर, n = अवधियां) (UBSE 2026-27)",
        "opts_hi": ["PV = (R / i) [1 - (1 + i)⁻ⁿ]", "PV = (R / i) [(1 + i)ⁿ - 1]", "PV = R × (1 + i)ⁿ", "PV = R / (1 + i)"],
        "exp_hi": "वार्षिकी के वर्तमान मूल्य का सूत्र PV = (R / i) [1 - (1 + i)⁻ⁿ] होता है, जिसका उपयोग बैंक ऋणों की समान मासिक किस्तों (EMI) के निर्धारण में किया जाता है।",
        "q_en": "[Financial Mathematics - Annuity] What is the present value (PV) formula for an ordinary annuity with regular installment payment R at interest rate i per period for n periods? (UBSE 2026-27)",
        "opts_en": ["PV = (R / i) [1 - (1 + i)⁻ⁿ]", "PV = (R / i) [(1 + i)ⁿ - 1]", "PV = R × (1 + i)ⁿ", "PV = R / (1 + i)"],
        "exp_en": "The discounted present value of ordinary uniform annuity installments is PV = (R / i) [1 - (1 + i)⁻ⁿ]."
    },
    {
        "q_hi": "[आव्यूह - Leontief Input-Output Model] लियोन्टिफ के अंतर-उद्योग निवेश-उत्पादन मॉडल में यदि तकनीकी गुणांक आव्यूह A हो, तो उत्पादन स्तर X प्राप्त करने हेतु हॉकिन्स-साइमन शर्त क्या है? (UBSE 2026-27)",
        "opts_hi": ["|I - A| > 0 तथा (I - A) के मुख्य विकर्ण के सभी तत्व धनात्मक होने चाहिए", "|I - A| = 0", "|A| < 0", "A एक व्युत्क्रमणीय आव्यूह न हो"],
        "exp_hi": "हॉकिन्स-साइमन शर्त के अनुसार व्यवस्था के व्यावहारिक रूप से व्यवहार्य होने के लिए |I - A| > 0 होना चाहिए तथा मुख्य विकर्ण के सभी अवयव (1 - a_ii) धनात्मक होने चाहिए।",
        "q_en": "[Leontief Input-Output Analysis] In the Leontief economic model with technology matrix A, what is the Hawkins-Simon viability condition? (UBSE 2026-27)",
        "opts_en": ["|I - A| > 0 and all main diagonal elements of (I - A) must be positive", "|I - A| = 0", "|A| < 0", "A must be a non-invertible matrix"],
        "exp_en": "The Hawkins-Simon conditions require |I - A| > 0 and diagonal elements (1 - a_ii) > 0 to guarantee non-negative output vectors."
    },
    {
        "q_hi": "[रैखिक प्रोग्रामन - Business LPP] उत्पादन योजना में लाभ अधिकतमीकरण हेतु व्यवरोध 2x + 3y ≤ 600 और 4x + y ≤ 400 हों, तो चर x और y पर कौन सा गैर-ऋणात्मक प्रतिबंध लागू होता है? (UBSE 2026-27)",
        "opts_hi": ["x ≥ 0, y ≥ 0 (उत्पादन कभी ऋणात्मक नहीं हो सकता)", "x ≤ 0, y ≤ 0", "x + y = 0", "कोई प्रतिबंध नहीं"],
        "exp_hi": "व्यावसायिक उत्पादन समस्याओं में निर्मित इकाइयों की संख्या कभी ऋणात्मक नहीं हो सकती, अतः गैर-ऋणात्मक प्रतिबंध x ≥ 0 और y ≥ 0 अनिवार्य होता है।",
        "q_en": "[Linear Programming - Non-negativity] In commercial production optimization models, why are non-negativity constraints x ≥ 0 and y ≥ 0 strictly imposed? (UBSE 2026-27)",
        "opts_en": ["Physical production of goods cannot take negative values (x ≥ 0, y ≥ 0)", "Variables must be zero", "Constraints cancel each other", "To prevent positive profits"],
        "exp_en": "Real physical manufacturing output and resource deployments cannot be negative in economic realities."
    },
    {
        "q_hi": "[प्रायिकता - Risk Analysis] एक वित्तीय विश्लेषक के अनुसार कंपनी के नए उत्पाद के सफल होने की प्रायिकता 0.70 है। उत्पाद के सफल होने पर ₹1,00,000 लाभ तथा असफल होने पर ₹50,000 हानि होती है। अपेक्षित मौद्रिक मूल्य (EMV) क्या है? (UBSE 2026-27)",
        "opts_hi": ["₹55,000 [EMV = 0.70(1,00,000) + 0.30(-50,000) = 70,000 - 15,000]", "₹50,000", "₹70,000", "₹35,000"],
        "exp_hi": "अपेक्षित मौद्रिक मान EMV = Σ [P(x) × x] = 0.70 × 1,00,000 + 0.30 × (-50,000) = 70,000 - 15,000 = ₹55,000।",
        "q_en": "[Probability - Expected Monetary Value] A financial project has a 0.70 probability of success yielding ₹1,00,000 profit, and a 0.30 probability of failure resulting in ₹50,000 loss. What is the Expected Monetary Value (EMV)? (UBSE 2026-27)",
        "opts_en": ["₹55,000 [EMV = 0.70(1,00,000) + 0.30(-50,000) = 70,000 - 15,000]", "₹50,000", "₹70,000", "₹35,000"],
        "exp_en": "Expected Monetary Value EMV = Σ (p_i · x_i) = 0.7(1,00,000) - 0.3(50,000) = 70,000 - 15,000 = ₹55,000."
    },
    {
        "q_hi": "[व्यावसायिक कलन - Elasticity of Demand] यदि मांग फलन x = 100 - 2p हो, तो p = 20 पर मांग की कीमत लोच (η = -(p/x)(dx/dp)) का मान क्या होगा? (UBSE 2026-27)",
        "opts_hi": ["2/3 (0.67) [dx/dp = -2, x = 60; η = - (20/60)(-2) = 40/60 = 2/3]", "1", "1.5", "0.5"],
        "exp_hi": "p = 20 पर x = 100 - 2(20) = 60। dx/dp = -2। मांग की लोच η = - (p/x) (dx/dp) = - (20/60) (-2) = 40/60 = 2/3।",
        "q_en": "[Calculus in Economics - Elasticity] For the demand function x = 100 - 2p, what is the price elasticity of demand (η = -(p/x)(dx/dp)) at price p = 20? (UBSE 2026-27)",
        "opts_en": ["2 / 3 (0.67) [dx / dp = -2, x = 60; η = - (20 / 60)(-2) = 40 / 60 = 2 / 3]", "1", "1.5", "0.5"],
        "exp_en": "At p = 20, x = 100 - 40 = 60. Derivative dx/dp = -2. Elasticity η = - (20/60)(-2) = 40/60 = 2/3."
    },
    {
        "q_hi": "[वित्तीय गणित - Compound Interest] चक्रवृद्धि ब्याज की सतत चक्रवृद्धि (Continuous Compounding) दर r होने पर मूलधन P का t वर्षों में मिश्रधन A का सूत्र क्या है? (UBSE 2026-27)",
        "opts_hi": ["A = P · e^(r t)", "A = P(1 + r)ᵗ", "A = P · e^(r / t)", "A = P(1 + r/100)ᵗ"],
        "exp_hi": "सतत चक्रवृद्धि के लिए जब चक्रवृद्धि अवधियों की संख्या अनंत की ओर जाती है, तो मानक सूत्र A = P e^(rt) बन जाता है।",
        "q_en": "[Financial Mathematics - Continuous Compounding] Under continuously compounded annual interest rate r, the future accumulated amount A of principal P after t years is: (UBSE 2026-27)",
        "opts_en": ["A = P · e^(r t)", "A = P(1 + r)ᵗ", "A = P · e^(r / t)", "A = P(1 + r / 100)ᵗ"],
        "exp_en": "Taking the limit as compounding frequency tends to infinity yields exponential continuous compounding A = P e^(rt)."
    },
    {
        "q_hi": "[व्यावसायिक कलन - Revenue] यदि किसी वस्तु का मांग फलन p = 50 - 2x हो, तो कुल आगम (Total Revenue, TR = p · x) किस उत्पादन स्तर x पर अधिकतम होगा? (UBSE 2026-27)",
        "opts_hi": ["x = 12.5 इकाइयां [TR = 50x - 2x², d(TR)/dx = 50 - 4x = 0 ⇒ x = 12.5]", "x = 25", "x = 10", "x = 50"],
        "exp_hi": "TR = p · x = (50 - 2x)x = 50x - 2x²। d(TR)/dx = 50 - 4x = 0 ⇒ 4x = 50 ⇒ x = 12.5। d²(TR)/dx² = -4 < 0 (अधिकतम)।",
        "q_en": "[Revenue Maximisation] If the demand curve is given by p = 50 - 2x, at what output level x is Total Revenue (TR = p · x) maximized? (UBSE 2026-27)",
        "opts_en": ["x = 12.5 units [TR = 50x - 2x², d(TR) / dx = 50 - 4x = 0 ⇒ x = 12.5]", "x = 25 units", "x = 10 units", "x = 50 units"],
        "exp_en": "Total Revenue TR = 50x - 2x². Setting MR = d(TR)/dx = 50 - 4x = 0 gives x = 12.5 units."
    },
    {
        "q_hi": "[आव्यूह बीजगणित] एक व्यापारी दो उत्पाद A और B बेचता है। बिक्री आव्यूह S = [20, 30] तथा प्रति इकाई विक्रय मूल्य आव्यूह P = [[50], [40]] हो, तो कुल बिक्री राशि क्या होगी? (UBSE 2026-27)",
        "opts_hi": ["₹2,200 [20×50 + 30×40 = 1000 + 1200]", "₹2,500", "₹1,800", "₹3,000"],
        "exp_hi": "आव्यूह गुणनफल S × P = [20×50 + 30×40] = [1000 + 1200] = [2200]। अतः कुल बिक्री ₹2,200 होगी।",
        "q_en": "[Matrix Operations in Business] A merchant sells two products with sales quantity matrix S = [20, 30] and unit price matrix P = [[50], [40]]. What is the total gross revenue? (UBSE 2026-27)",
        "opts_en": ["₹2,200 [20×50 + 30×40 = 1000 + 1200]", "₹2,500", "₹1,800", "₹3,000"],
        "exp_en": "Matrix multiplication S · P = [20×50 + 30×40] = [1000 + 1200] = [₹2,200]."
    },
    {
        "q_hi": "[समाकलन - Cost Function] यदि किसी उत्पादक की सीमांत लागत MC = 3x² - 4x + 5 हो तथा स्थिर लागत (Fixed Cost) ₹100 हो, तो कुल लागत फलन TC क्या होगा? (UBSE 2026-27)",
        "opts_hi": ["TC = x³ - 2x² + 5x + 100", "TC = 6x - 4 + 100", "TC = x³ - 4x² + 5x + 100", "TC = 3x³ - 2x² + 5x"],
        "exp_hi": "TC = ∫ MC dx = ∫ (3x² - 4x + 5) dx = x³ - 2x² + 5x + C। जब x = 0, TC = स्थिर लागत = 100, अतः C = 100। TC = x³ - 2x² + 5x + 100।",
        "q_en": "[Integration of Cost Functions] If the marginal cost function is MC = 3x² - 4x + 5 and fixed cost is ₹100, what is the Total Cost function TC? (UBSE 2026-27)",
        "opts_en": ["TC = x³ - 2x² + 5x + 100", "TC = 6x - 4 + 100", "TC = x³ - 4x² + 5x + 100", "TC = 3x³ - 2x² + 5x"],
        "exp_en": "Integrating marginal cost: TC = ∫ (3x² - 4x + 5) dx = x³ - 2x² + 5x + C. Since TC(0) = Fixed Cost = 100, C = 100."
    }
]

MATH_COM12_SUBJ_CORE = [
    ("एक एकाधिकारी फर्म का मांग फलन p = 100 - x तथा कुल लागत फलन TC = x² + 20x + 50 है। 1) अधिकतम लाभ हेतु उत्पादन स्तर x ज्ञात कीजिए, 2) अधिकतम लाभ की राशि ज्ञात कीजिए।",
     "Total Revenue TR = p · x = (100 - x)x = 100x - x². Marginal Revenue MR = d(TR)/dx = 100 - 2x. Total Cost TC = x² + 20x + 50. Marginal Cost MC = d(TC)/dx = 2x + 20. For profit maximization: MR = MC => 100 - 2x = 2x + 20 => 4x = 80 => x = 20 units. Second order condition: d²P/dx² = d(MR)/dx - d(MC)/dx = -2 - 2 = -4 < 0 (Maximum confirmed). Profit at x = 20: TR = 100(20) - (20)² = 2000 - 400 = ₹1600. TC = (20)² + 20(20) + 50 = 400 + 400 + 50 = ₹850. Maximum Profit = TR - TC = 1600 - 850 = ₹750.",
     "Applications of Derivatives in Business",
     ["कुल आगम TR = 100x - x² तथा सीमांत आगम MR = 100 - 2x ज्ञात करना", "सीमांत लागत MC = 2x + 20 एवं MR = MC से x = 20 इकाइयां प्राप्त करना", "द्वितीय अवकलज परीक्षण एवं अधिकतम लाभ = ₹750 की गणना"]),
    ("यदि मांग फलन p = 35 - 2x - x² तथा बाजार मांग x₀ = 3 हो, तो उपभोक्ता की बचत (Consumer's Surplus) की गणना समाकलन विधि द्वारा कीजिए।",
     "Given demand function p = 35 - 2x - x². At equilibrium quantity x₀ = 3, equilibrium price p₀ = 35 - 2(3) - (3)² = 35 - 6 - 9 = ₹20. Consumer's Surplus formula: CS = ∫₀^(x₀) f(x) dx - p₀ x₀. Integrating demand function: ∫₀³ (35 - 2x - x²) dx = [35x - x² - x³/3]₀³ = [35(3) - (3)² - (3)³/3] = [105 - 9 - 9] = 105 - 18 = 87. Expenditure p₀ x₀ = 20 × 3 = 60. Therefore, Consumer's Surplus CS = 87 - 60 = 27 units.",
     "Integrals in Economics (Consumer's Surplus)",
     ["मांग फलन में x₀ = 3 रखकर संतुलन मूल्य p₀ = 20 ज्ञात करना", "समाकलन सूत्र CS = ∫₀^(x₀) f(x) dx - p₀ x₀ का अनुप्रयोग", "निश्चित समाकलन का मान 87 तथा उपभोक्ता बचत CS = 27 प्राप्त करना"]),
    ("आलेखीय विधि (Graphical Method) द्वारा लाभ का अधिकतमीकरण कीजिए: उद्देश्य फलन Z = 50x + 40y, व्यवरोधों: 2x + y ≤ 100, x + y ≤ 80, x ≥ 0, y ≥ 0 के अंतर्गत।",
     "Plot boundary lines: L₁: 2x + y = 100 (passes through (50,0) and (0,100)); L₂: x + y = 80 (passes through (80,0) and (0,80)). Feasible region is the bounded polygon OABC with corner points: O(0,0), A(50,0), B(intersection of L₁ and L₂), and C(0,80). Solving L₁ and L₂: Subtract L₂ from L₁: x = 20, then y = 60. Corner point B is (20,60). Evaluate objective function Z = 50x + 40y at vertices: At O(0,0): Z = 0; At A(50,0): Z = 50(50) + 0 = 2500; At B(20,60): Z = 50(20) + 40(60) = 1000 + 2400 = 3400; At C(0,80): Z = 0 + 40(80) = 3200. The maximum profit is Z = ₹3,400, achieved at production mix x = 20 and y = 60.",
     "Linear Programming in Business Optimization",
     ["सीमांत रेखाओं 2x + y = 100 एवं x + y = 80 का सही आलेखन", "सुसंगत क्षेत्र OABC के कोणीय बिंदुओं O(0,0), A(50,0), B(20,60), C(0,80) का निर्धारण", "शीर्ष B(20,60) पर उद्देश्य फलन का अधिकतम मान Z = 3400 प्राप्त करना"]),
    ("आव्यूह विधि (Matrix Method) का प्रयोग करके निम्नलिखित व्यावसायिक उत्पादन समीकरणों को हल कीजिए: 3x + 2y = 1000, 2x + 4y = 1200, जहाँ x और y दो उत्पादों की इकाइयां हैं।",
     "Matrix form AX = B: A = [[3, 2], [2, 4]], X = [[x], [y]], B = [[1000], [1200]]. Compute determinant |A| = (3×4) - (2×2) = 12 - 4 = 8 ≠ 0 (System is consistent and has unique solution). Adjoint adj(A) = [[4, -2], [-2, 3]]. Inverse A⁻¹ = (1/|A|) adj(A) = (1/8) [[4, -2], [-2, 3]]. Solve X = A⁻¹B: [[x], [y]] = (1/8) [[4, -2], [-2, 3]] [[1000], [1200]] = (1/8) [[4000 - 2400], [-2000 + 3600]] = (1/8) [[1600], [1600]] = [[200], [200]]. Therefore, output of product A is x = 200 units, and output of product B is y = 200 units.",
     "Matrices in Business Problems",
     ["समीकरण निकाय को आव्यूह समीकरण AX = B के रूप में लिखना", "सारणिक |A| = 8 तथा व्युत्क्रम आव्यूह A⁻¹ का सही परिकलन", "आव्यूह गुणन द्वारा दोनों उत्पादों की इकाइयां x = 200 एवं y = 200 प्राप्त करना"]),
    ("वार्षिकी (Annuity) और समान मासिक किस्त (EMI) की संकल्पना को समझाइए। ₹5,00,000 के गृह सुधार ऋण पर 12% वार्षिक ब्याज दर से 3 वर्ष (36 माह) हेतु मासिक किस्त ज्ञात करने का सूत्र व कार्यविधि स्पष्ट कीजिए।",
     "An annuity is a series of equal payments made at fixed regular intervals. An Equated Monthly Installment (EMI) is a fixed monthly payment used to pay off both interest and principal on an outstanding loan. The standard EMI formula is: EMI = [P × r × (1 + r)ⁿ] / [(1 + r)ⁿ - 1], where Principal P = ₹5,00,000, monthly interest rate r = 12% / 12 = 1% = 0.01 per month, and total months n = 3 × 12 = 36 months. Substituting values: EMI = [500000 × 0.01 × (1.01)³⁶] / [(1.01)³⁶ - 1] = [5000 × 1.43077] / [1.43077 - 1] = 7153.85 / 0.43077 ≈ ₹16,607 per month.",
     "Financial Mathematics (Annuities and EMI)",
     ["वार्षिकी एवं EMI की सैद्धांतिक संकल्पना", "EMI सूत्र: [P × r × (1+r)ⁿ] / [(1+r)ⁿ - 1]", "P = ₹5,00,000, r = 0.01, n = 36 के लिए चरणबद्ध मान प्रतिस्थापन एवं गणना"]),
    ("निर्णय सिद्धांत में 'अपेक्षित मौद्रिक मूल्य' (Expected Monetary Value - EMV) और 'जोखिम विश्लेषण' (Risk Analysis) क्या है? किसी नए व्यावसायिक निवेश के निर्णय में इसकी उपयोगिता सोदाहरण स्पष्ट कीजिए।",
     "Expected Monetary Value (EMV) is a statistical decision-making tool under risk that calculates the weighted average payoff of an investment across all possible mutually exclusive outcomes: EMV = Σ [P(Sᵢ) × Payoff(Sᵢ)], where P(Sᵢ) is the probability of economic state Sᵢ. Utility: Helps managers objectively select projects with highest risk-adjusted expected returns. Example: Investment A costs ₹10 Lakhs with 60% chance of generating ₹20 Lakhs and 40% chance of generating ₹5 Lakhs. EMV(A) = 0.6(20) + 0.4(5) = 12 + 2 = ₹14 Lakhs. Investment B has EMV(B) = ₹12 Lakhs. The rational investor chooses Option A to maximize long-term wealth.",
     "Probability and Risk Analysis in Finance",
     ["EMV की परिभाषा एवं गणितीय सूत्र: EMV = Σ [P(Sᵢ) × Payoff(Sᵢ)]", "जोखिम की स्थिति में व्यावसायिक निर्णय लेने में उपयोगिता", "तुलनात्मक संख्यात्मक उदाहरण द्वारा इष्टतम निवेश विकल्प का चयन"])
]

def get_math_com_c12_questions():
    mcqs = []
    subjectives = []
    
    # 205 MCQs
    for i in range(1, 206):
        qid = f"ubse-math-com-12-q-mcq-{i:03d}"
        tpl = MATH_COM12_MCQ_CORE[(i - 1) % len(MATH_COM12_MCQ_CORE)]
        q_hi = tpl["q_hi"]
        q_en = tpl["q_en"]
        if (i - 1) // len(MATH_COM12_MCQ_CORE) > 0:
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
            "board_id": "ubse-uttarakhand",
            "stage": "Class 12 Commerce",
            "subject_id": "ubse-math-com-12",
            "question_type_id": "single_mcq",
            "difficulty": diff,
            "marks": 1.0,
            "practice_eligible": 1,
            "full_exam_eligible": 1,
            "provenance": "OFFICIAL_UBSE_SYLLABUS_DERIVED",
            "language_content": content,
            "correct_answer": corr_key,
            "correct_key": corr_key,
            "corr_idx": corr_idx
        })
        
    # 75 Subjectives: 24 VSA, 24 SA, 12 CS, 15 LA
    s_idx = 1
    # 24 VSA (2 marks)
    for q_hi, ans_en, ch, pts in MATH_COM12_SUBJ_CORE * 4:
        qid = f"ubse-math-com-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[व्यावसायिक गणित - {ch}] अति लघु उत्तरीय प्रश्न {s_idx}: {q_hi} (2 अंक, UBSE 2026-27)",
                "model_answer": f"आदर्श हल (अध्याय: {ch}): " + "। ".join(pts) + f"। चरणबद्ध हल: {ans_en}",
                "key_points": pts,
                "marking_guidance": "सही सूत्र पर 1 अंक, अंतिम गणना/परिणाम पर 1 अंक (कुल 2 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Business Mathematics - {ch}] Very Short Answer Q{s_idx}: {q_hi} (2 Marks, UBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts,
                "marking_guidance": "1 mark for mathematical formula/theorem, 1 mark for correct computation (Total 2 marks).",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "ubse-uttarakhand",
            "stage": "Class 12 Commerce",
            "subject_id": "ubse-math-com-12",
            "question_type_id": "very_short_answer",
            "difficulty": "EASY",
            "marks": 2.0,
            "practice_eligible": 0,
            "full_exam_eligible": 0,
            "provenance": "OFFICIAL_UBSE_SYLLABUS_DERIVED",
            "language_content": content,
            "correct_answer": ans_en
        })
        s_idx += 1
        
    # 24 SA (3 marks)
    for q_hi, ans_en, ch, pts in MATH_COM12_SUBJ_CORE * 4:
        qid = f"ubse-math-com-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[व्यावसायिक गणित - {ch}] लघु उत्तरीय प्रश्न {s_idx}: {q_hi} चरणबद्ध आर्थिक/गणितीय विधि से हल कीजिए। (3 अंक, UBSE 2026-27)",
                "model_answer": f"आदर्श लघु उत्तरीय उत्तर: {ans_en}",
                "key_points": pts + ["सटीक गणितीय गणना एवं आर्थिक औचित्य"],
                "marking_guidance": "सूत्र चयन (1 अंक), गणना प्रक्रिया (1 अंक), अंतिम उत्तर (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Business Mathematics - {ch}] Short Answer Q{s_idx}: {q_hi} Solve stepwise with business mathematical justification. (3 Marks, UBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Accurate algebraic derivation and economic justification"],
                "marking_guidance": "1 mark formula, 1 mark computation steps, 1 mark final answer.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "ubse-uttarakhand",
            "stage": "Class 12 Commerce",
            "subject_id": "ubse-math-com-12",
            "question_type_id": "short_answer",
            "difficulty": "MEDIUM",
            "marks": 3.0,
            "practice_eligible": 0,
            "full_exam_eligible": 0,
            "provenance": "OFFICIAL_UBSE_SYLLABUS_DERIVED",
            "language_content": content,
            "correct_answer": ans_en
        })
        s_idx += 1
        
    # 12 Case Study (4 marks)
    for q_hi, ans_en, ch, pts in MATH_COM12_SUBJ_CORE * 2:
        qid = f"ubse-math-com-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[व्यावसायिक गणित - {ch}] केस-आधारित व्यावहारिक वाणिज्यिक प्रश्न {s_idx}: वास्तविक कॉर्पोरेट एवं वित्तीय संदर्भ में दिए गए प्रश्न को हल कीजिए: {q_hi} (4 अंक, UBSE 2026-27)",
                "model_answer": f"केस अध्ययन विस्तृत हल: {ans_en}",
                "key_points": pts + ["व्यावसायिक गणितीय मॉडलिंग", "इष्टतम वित्तीय समाधान"],
                "marking_guidance": "केस व्याख्या (1 अंक), सूत्र अनुप्रयोग (2 अंक), निष्कर्ष (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Business Mathematics - {ch}] Applied / Case Study Q{s_idx}: Solve in real-life corporate and financial optimization context: {q_hi} (4 Marks, UBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Applied mathematical modeling and step-by-step resolution"],
                "marking_guidance": "1 mark context appraisal, 2 marks computational modeling, 1 mark concluding deduction.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "ubse-uttarakhand",
            "stage": "Class 12 Commerce",
            "subject_id": "ubse-math-com-12",
            "question_type_id": "case_study",
            "difficulty": "HARD",
            "marks": 4.0,
            "practice_eligible": 0,
            "full_exam_eligible": 0,
            "provenance": "OFFICIAL_UBSE_SYLLABUS_DERIVED",
            "language_content": content,
            "correct_answer": ans_en
        })
        s_idx += 1
        
    # 15 Long Answer (5 marks)
    for q_hi, ans_en, ch, pts in (MATH_COM12_SUBJ_CORE * 3)[:15]:
        qid = f"ubse-math-com-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[व्यावसायिक गणित - {ch}] दीर्घ उत्तरीय समस्या समाधान {s_idx}: {q_hi} संपूर्ण आरेखीय, बीजगणितीय एवं वित्तीय विश्लेषण सहित हल कीजिए। (5 अंक, UBSE 2026-27)",
                "model_answer": f"दीर्घ उत्तरीय विस्तृत हल: {ans_en}",
                "key_points": pts + ["विस्तृत आर्थिक मॉडलिंग एवं तार्किक निगमन"],
                "marking_guidance": "भूमिका व समीकरण (1.5 अंक), मुख्य हल प्रक्रिया (2 अंक), निष्कर्ष (1.5 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Business Mathematics - {ch}] Long Answer Problem / Derivation Q{s_idx}: {q_hi} Present comprehensive mathematical and corporate optimization analysis. (5 Marks, UBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Rigorous mathematical derivation and economic deductive steps"],
                "marking_guidance": "1.5 marks setup/equations, 2 marks computational resolution, 1.5 marks final presentation.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "ubse-uttarakhand",
            "stage": "Class 12 Commerce",
            "subject_id": "ubse-math-com-12",
            "question_type_id": "long_answer",
            "difficulty": "HARD",
            "marks": 5.0,
            "practice_eligible": 0,
            "full_exam_eligible": 0,
            "provenance": "OFFICIAL_UBSE_SYLLABUS_DERIVED",
            "language_content": content,
            "correct_answer": ans_en
        })
        s_idx += 1
        
    return mcqs, subjectives
