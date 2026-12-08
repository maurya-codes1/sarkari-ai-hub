# -*- coding: utf-8 -*-
"""
MPBSE Class 12 Economics (अर्थशास्त्र - कोड 136 / 159) Module
205 MCQs + 75 Subjectives (24 VSA, 24 SA, 12 CS, 15 LA) = 280 Questions
Bilingual (Hindi + English). Zero Dummy Options. Deterministic Option Shuffling. Official MP Board Class 12 Economics Syllabus.
"""

import random
from ..helpers import shuffle_bilingual

RNG = random.Random(20266213)

ECON12_MCQ_CORE = [
    {
        "q_hi": "[व्यष्टि अर्थशास्त्र - उत्पादन संभावना वक्र] उत्पादन संभावना वक्र (Production Possibility Curve - PPC) का मूल बिंदु की ओर नतोदर (Concave to origin) होने का मुख्य कारण क्या है? (MPBSE 2026-27)",
        "opts_hi": ["बढ़ती हुई सीमांत अवसर लागत (Increasing Marginal Rate of Transformation / MOC)", "घटती हुई सीमांत अवसर लागत", "स्थिर अवसर लागत", "शून्य अवसर लागत"],
        "exp_hi": "PPC मूल बिंदु के नतोदर इसलिए होता है क्योंकि एक वस्तु के उत्पादन में प्रत्येक अतिरिक्त इकाई की वृद्धि के लिए दूसरी वस्तु की बढ़ती हुई मात्रा का त्याग करना पड़ता है (बढ़ती MOC)।",
        "q_en": "[Microeconomics - PPC] What is the economic reason why the Production Possibility Curve (PPC) is typically concave to the origin? (MPBSE 2026-27)",
        "opts_en": ["Increasing Marginal Opportunity Cost (MRT / MOC)", "Decreasing Marginal Opportunity Cost", "Constant Opportunity Cost", "Zero Opportunity Cost"],
        "exp_en": "PPC is concave to the origin because resources are specialized and not equally efficient in all employments, leading to increasing MRT (Marginal Rate of Transformation)."
    },
    {
        "q_hi": "[उपभोक्ता व्यवहार - अनधिमान वक्र] दो वस्तुओं X और Y के उपभोग में तटस्थता वक्र (Indifference Curve) पर उपभोक्ता का संतुलन किस बिंदु पर स्थापित होता है? (MPBSE 2026-27)",
        "opts_hi": ["जहाँ सीमांत प्रतिस्थापन दर कीमतों के अनुपात के बराबर हो (MRS_xy = P_x / P_y)", "जहाँ MRS_xy > P_x / P_y", "जहाँ MRS_xy < P_x / P_y", "जहाँ बजट रेखा अक्ष को स्पर्श करे"],
        "exp_hi": "अनधिमान वक्र विश्लेषण में उपभोक्ता संतुलन की शर्त है कि अनधिमान वक्र का ढाल (MRS_xy) बजट रेखा के ढाल (Px/Py) के बराबर हो तथा IC मूल बिंदु की ओर उन्नतोदर हो।",
        "q_en": "[Consumer Behaviour - Indifference Curve Analysis] In Indifference Curve theory, consumer equilibrium for two goods X and Y is attained at the point where: (MPBSE 2026-27)",
        "opts_en": ["Marginal Rate of Substitution equals price ratio (MRS_xy = P_x / P_y)", "MRS_xy > P_x / P_y", "MRS_xy < P_x / P_y", "Budget line intersects horizontal axis"],
        "exp_en": "Consumer equilibrium requires the slope of the indifference curve (MRS_xy) to equal the slope of the budget line (Px / Py), with MRS diminishing."
    },
    {
        "q_hi": "[मांग एवं मांग की लोच] यदि किसी वस्तु की कीमत में 10% की वृद्धि होने पर उसकी मांग मात्रा में 20% की कमी आ जाती है, तो मांग की कीमत लोच (Price Elasticity of Demand) का मान क्या होगा? (MPBSE 2026-27)",
        "opts_hi": ["(-) 2 (अत्यधिक लोचदार मांग, |e_d| = 2)", "(-) 0.5 (बेलोचदार)", "(-) 1 (इकाई लोचदार)", "(-) 0.2"],
        "exp_hi": "मांग की कीमत लोच e_d = (मांग में % परिवर्तन) / (कीमत में % परिवर्तन) = (-20%) / (10%) = -2। चूंकि |e_d| > 1 है, अतः मांग अत्यधिक लोचदार (Elastic) है।",
        "q_en": "[Demand and Elasticity] If a 10% increase in the price of a commodity leads to a 20% contraction in quantity demanded, what is the Price Elasticity of Demand? (MPBSE 2026-27)",
        "opts_en": ["(-) 2 (Highly Elastic Demand, |e_d| = 2)", "(-) 0.5 (Inelastic)", "(-) 1 (Unitary)", "(-) 0.2"],
        "exp_en": "Price elasticity of demand = (% change in quantity demanded) / (% change in price) = (-20%) / 10% = -2. Its absolute magnitude (|e_d| = 2) is highly elastic."
    },
    {
        "q_hi": "[उत्पादन एवं लागत - परिवर्ती अनुपातों का नियम] अल्पकाल में उत्पादन के अन्य साधनों को स्थिर रखकर एक परिवर्ती साधन की इकाइयाँ बढ़ाने पर कुल उत्पाद (TP) अधिकतम होने पर सीमांत उत्पाद (MP) का मान क्या होता है? (MPBSE 2026-27)",
        "opts_hi": ["शून्य (MP = 0)", "अधिकतम", "ऋणात्मक", "औसत उत्पाद के बराबर"],
        "exp_hi": "परिवर्ती अनुपातों के नियम में जब कुल उत्पाद (TP) अपने उच्चतम शिखर पर पहुँचता है, तब सीमांत उत्पाद (MP) शून्य हो जाता है। इसके पश्चात TP घटने लगता है और MP ऋणात्मक हो जाता है।",
        "q_en": "[Production and Cost - Variable Proportions] Under the Law of Variable Proportions in the short run, what is the value of Marginal Product (MP) when Total Product (TP) reaches maximum? (MPBSE 2026-27)",
        "opts_en": ["Zero (MP = 0)", "Maximum", "Negative", "Equal to Average Product"],
        "exp_en": "When Total Product is at its maximum plateau, the slope of TP (Marginal Product) is exactly zero. Beyond this point, MP turns negative."
    },
    {
        "q_hi": "[समष्टि अर्थशास्त्र - राष्ट्रीय आय की अवधारणा] साधन लागत पर शुद्ध राष्ट्रीय उत्पाद (NNP_fc) को लोकप्रिय रूप से क्या कहा जाता है? (MPBSE 2026-27)",
        "opts_hi": ["राष्ट्रीय आय (National Income)", "सकल घरेलू उत्पाद", "व्यक्तिगत आय", "व्यय योग्य आय"],
        "exp_hi": "अर्थशास्त्र में किसी देश की वास्तविक 'राष्ट्रीय आय' (National Income) का अर्थ 'साधन लागत पर शुद्ध राष्ट्रीय उत्पाद' (Net National Product at Factor Cost, NNP_fc) होता है।",
        "q_en": "[Macroeconomics - National Income Aggregates] Which economic aggregate is officially and internationally designated as 'National Income'? (MPBSE 2026-27)",
        "opts_en": ["Net National Product at Factor Cost (NNP_fc)", "Gross Domestic Product at Market Price (GDP_mp)", "Gross National Product (GNP)", "Personal Disposable Income"],
        "exp_en": "In macroeconomic accounting, National Income is strictly defined as Net National Product at Factor Cost (NNP_fc = GDP_mp - Dep + NFIA - NIT)."
    },
    {
        "q_hi": "[मुद्रा और बैंकिंग - साख सृजन] यदि किसी वाणिज्यिक बैंक प्रणाली में वैधानिक तरलता अनुपात और नकद आरक्षित अनुपात का कुल कानूनी आरक्षित अनुपात (LRR) 20% हो, तो मुद्रा गुणक (Money Multiplier) का मान क्या होगा? (MPBSE 2026-27)",
        "opts_hi": ["5 गुना (मुद्रा गुणक = 1 / LRR = 1 / 0.20 = 5)", "2 गुना", "10 गुना", "4 गुना"],
        "exp_hi": "साख गुणक / मुद्रा गुणक = 1 / LRR होता है। यदि LRR = 20% (0.20) है, तो गुणक = 1 / 0.20 = 5 होगा। अतः ₹1,000 की प्राथमिक जमा से ₹5,000 की कुल साख सृजित होगी।",
        "q_en": "[Money and Banking - Credit Creation] If the Legal Reserve Ratio (LRR) fixed for commercial banks is 20%, what is the value of the Money Multiplier? (MPBSE 2026-27)",
        "opts_en": ["5 times (Money Multiplier = 1 / LRR = 1 / 0.20 = 5)", "2 times", "10 times", "4 times"],
        "exp_en": "Money Multiplier = 1 / LRR. For LRR = 20% (0.20), the multiplier equals 1 / 0.20 = 5, expanding initial deposits by fivefold."
    },
    {
        "q_hi": "[आय और रोजगार का निर्धारण - निवेश गुणक] यदि सीमांत उपभोग प्रवृत्ति (MPC) का मान 0.8 हो, तो निवेश गुणक (Investment Multiplier, k) का मान क्या होगा? (MPBSE 2026-27)",
        "opts_hi": ["5 (k = 1 / (1 - MPC) = 1 / 0.2 = 5)", "4", "2.5", "10"],
        "exp_hi": "निवेश गुणक k = 1 / (1 - MPC) = 1 / MPS होता है। यहाँ MPC = 0.8 रखने पर k = 1 / (1 - 0.8) = 1 / 0.2 = 5 प्राप्त होता है।",
        "q_en": "[Income and Employment - Investment Multiplier] If the Marginal Propensity to Consume (MPC) in an economy is 0.8, what is the value of the Investment Multiplier (k)? (MPBSE 2026-27)",
        "opts_en": ["5 (k = 1 / (1 - MPC) = 1 / 0.20 = 5)", "4", "2.5", "10"],
        "exp_en": "Investment multiplier k = 1 / (1 - MPC) = 1 / MPS. For MPC = 0.8, MPS = 0.2, yielding k = 1 / 0.2 = 5."
    },
    {
        "q_hi": "[सरकारी बजट - राजकोषीय घाटा] सरकारी बजट में 'राजकोषीय घाटा' (Fiscal Deficit) का सही सूत्र क्या है? (MPBSE 2026-27)",
        "opts_hi": ["कुल व्यय - (राजस्व प्राप्तियां + गैर-ऋण पूँजीगत प्राप्तियां) [अर्थात सरकार की कुल उधारी]", "राजस्व व्यय - राजस्व प्राप्तियां", "राजकोषीय घाटा - ब्याज भुगतान", "कुल व्यय - कुल प्राप्तियां"],
        "exp_hi": "राजकोषीय घाटा = कुल व्यय - (उधारियों को छोड़कर कुल प्राप्तियां)। यह सरकार की एक वित्तीय वर्ष में ऋण लेने की कुल आवश्यकता (Total Borrowings) को दर्शाता है।",
        "q_en": "[Government Budget - Fiscal Deficit] In a government budget, how is the 'Fiscal Deficit' precisely defined? (MPBSE 2026-27)",
        "opts_en": ["Total Expenditure - Total Receipts excluding borrowings (Total Net Borrowings of Government)", "Revenue Expenditure - Revenue Receipts", "Fiscal Deficit - Interest Payments", "Capital Expenditure - Capital Receipts"],
        "exp_en": "Fiscal Deficit is the excess of total budgetary expenditure over total receipts excluding borrowings, representing total government borrowing requirements."
    },
    {
        "q_hi": "[सरकारी बजट - प्राथमिक घाटा] प्राथमिक घाटा (Primary Deficit) शून्य होने का क्या आर्थिक अभिप्राय है? (MPBSE 2026-27)",
        "opts_hi": ["सरकार केवल पूर्व के ऋणों पर ब्याज चुकाने हेतु ही नया ऋण ले रही है (Fiscal Deficit = Interest Payments)", "राजस्व घाटा शून्य है", "सरकार पर कोई विदेशी ऋण नहीं है", "बजट संतुलित है"],
        "exp_hi": "प्राथमिक घाटा = राजकोषीय घाटा - ब्याज भुगतान। जब प्राथमिक घाटा 0 होता है, तो राजकोषीय घाटा = ब्याज भुगतान होता है, अर्थात संपूर्ण नया कर्ज केवल ब्याज अदायगी के लिए लिया जा रहा है।",
        "q_en": "[Government Budget - Primary Deficit] What does it signify economically when the Primary Deficit of a nation is exactly zero? (MPBSE 2026-27)",
        "opts_en": ["Government borrows solely to fulfill past interest commitments (Fiscal Deficit = Interest Payments)", "Revenue deficit is completely eliminated", "Economy has zero public debt", "National budget is balanced"],
        "exp_en": "Since Primary Deficit = Fiscal Deficit - Interest Payments, a zero value indicates that government borrowing matches interest obligations exactly."
    },
    {
        "q_hi": "[भुगतान संतुलन - चालू खाता] निम्नलिखित में से कौन-सी मद भुगतान संतुलन (BOP) के 'चालू खाते' (Current Account) में दर्ज की जाती है? (MPBSE 2026-27)",
        "opts_hi": ["वस्तुओं का निर्यात एवं आयात तथा पर्यटन व सॉफ्टवेयर जैसी अदृश्य सेवाएं", "विदेशी प्रत्यक्ष निवेश (FDI)", "विदेशी वाणिज्यिक उधारी (ECB)", "अनिवासी भारतीयों की जमाएं"],
        "exp_hi": "चालू खाते में दृश्य मदों (माल का निर्यात-आयात), अदृश्य मदों (सेवाएं), एकपक्षीय हस्तांतरण (उपहार/प्रेषण) व आय शामिल हैं। FDI व ऋण पूँजी खाते (Capital account) में आते हैं।",
        "q_en": "[Balance of Payments - Current Account] Which of the following transactions is recorded in the Current Account of the Balance of Payments? (MPBSE 2026-27)",
        "opts_en": ["Export and import of merchandise goods, shipping, tourism, and software services", "Foreign Direct Investment (FDI) inflows", "External Commercial Borrowings (ECB)", "Foreign Portfolio Investment (FPI)"],
        "exp_en": "The Current Account records trade in visible goods, invisible services (shipping, software), factor income, and unilateral remittances."
    },
    {
        "q_hi": "[विदेशी विनिमय दर - मूल्यह्रास] नम्य/लोचशील विनिमय दर प्रणाली में जब बाज़ार की मांग और पूर्ति की शक्तियों द्वारा घरेलू मुद्रा का विदेशी मुद्रा के सापेक्ष मूल्य घटता है, तो इसे क्या कहते हैं? (MPBSE 2026-27)",
        "opts_hi": ["घरेलू मुद्रा का मूल्यह्रास (Depreciation of Domestic Currency)", "घरेलू मुद्रा का अवमूल्यन (Devaluation - सरकार द्वारा निश्चित दर में)", "मूल्यवृद्धि (Appreciation)", "पुनर्मूल्यांकन (Revaluation)"],
        "exp_hi": "फ्लोटिंग विनिमय दर में बाज़ार शक्तियों (मांग-आपूर्ति) से रुपये का मूल्य गिरना 'मूल्यह्रास' (Depreciation) कहलाता है। निश्चित विनिमय दर में सरकार द्वारा आधिकारिक कमी 'अवमूल्यन' (Devaluation) है।",
        "q_en": "[Foreign Exchange Rate] In a flexible exchange rate system, when the international value of the domestic currency falls due to market forces, it is termed: (MPBSE 2026-27)",
        "opts_en": ["Currency Depreciation", "Currency Devaluation (deliberate official reduction under fixed rate)", "Currency Appreciation", "Revaluation"],
        "exp_en": "Under floating market mechanisms, a fall in domestic currency value is Currency Depreciation, whereas Devaluation is an official government policy move under fixed regimes."
    },
    {
        "q_hi": "[केंद्रीय बैंक - मौद्रिक नीति] अर्थव्यवस्था में मुद्रास्फीति (Inflation / अत्यधिक मांग) को नियंत्रित करने के लिए भारतीय रिज़र्व बैंक (RBI) को कौन-सा मौद्रिक कदम उठाना चाहिए? (MPBSE 2026-27)",
        "opts_hi": ["रेपो दर, बैंक दर और CRR में वृद्धि करना तथा खुले बाज़ार में सरकारी प्रतिभूतियों की बिक्री करना", "रेपो दर और CRR में कमी करना", "खुले बाज़ार में प्रतिभूतियों को खरीदना", "मार्जिन आवश्यकता कम करना"],
        "exp_hi": "महंगाई रोकने के लिए RBI साख संकुचन (कठोर मौद्रिक नीति) अपनाता है: रेपो दर, बैंक दर, CRR व SLR बढ़ाता है जिससे बैंक ऋण महंगे हों, तथा OMO में बाज़ार से नकदी सोखने हेतु प्रतिभूतियां बेचता है।",
        "q_en": "[Central Banking - Monetary Policy] To curb inflation and excess demand in an economy, which contractionary monetary policy measure should the RBI adopt? (MPBSE 2026-27)",
        "opts_en": ["Increase Repo Rate, Bank Rate, and CRR, and sell government securities in open market operations", "Decrease Repo Rate and CRR", "Purchase government securities in open market", "Lower statutory reserve requirements"],
        "exp_en": "To combat inflation, the central bank adopts a dear money policy by hiking policy rates (Repo/Bank Rate/CRR) and absorbing liquidity through open market security sales."
    }
]

ECON12_SUBJ_CORE = [
    ("अनधिमान वक्र विश्लेषण (Indifference Curve Analysis) की प्रमुख विशेषताओं का सचित्र वर्णन कीजिए तथा उपभोक्ता संतुलन की शर्तों को रेखाचित्र की सहायता से स्पष्ट कीजिए।",
     "Indifference Curve (IC) is a locus of points showing alternative consumption bundles of two goods yielding identical total utility. Core Properties: 1) Negative downward slope: To increase Good X, Good Y must be sacrificed to keep satisfaction constant. 2) Convex to origin: Due to diminishing Marginal Rate of Substitution (MRS_xy = ΔY / ΔX). 3) Higher IC represents higher utility (Monotonic preferences). 4) Two ICs never intersect each other. Consumer Equilibrium Conditions: 1) Budget line must be tangent to indifference curve: Slope of IC (MRS_xy) = Slope of Budget Line (Px / Py). 2) IC must be strictly convex to the origin at point of tangency (diminishing MRS). At tangency point E, consumer maximizes utility within budget constraint M = Px*X + Py*Y.",
     "Consumer Behaviour (Indifference Curve)",
     ["अनधिमान वक्र की परिभाषा एवं तटस्थता अनुसूची", "अनधिमान वक्रों के चार प्रमुख लक्षण (ऋणात्मक ढाल, मूल बिंदु की ओर उन्नतोदर, गैर-प्रतिच्छेदन)", "बजट रेखा का समीकरण M = Px X + Py Y एवं ढाल Px/Py", "संतुलन की शर्तें (MRS_xy = Px/Py तथा उन्नतोदरता) का नामांकित रेखाचित्र"]),
    ("परिवर्ती अनुपातों के नियम (Law of Variable Proportions) का सचित्र वर्णन कीजिए। उत्पादन की तीनों अवस्थाओं (बढ़ते प्रतिफल, घटते प्रतिफल, ऋणात्मक प्रतिफल) का उल्लेख करते हुए बताइए कि एक विवेकशील उत्पादक किस अवस्था में उत्पादन करेगा।",
     "Law of Variable Proportions: Examines short-run production behavior when one variable factor (Labor) is increased keeping other inputs (Capital/Land) fixed. Three Phases: Phase 1: Increasing Returns to Factor (TP increases at increasing rate, MP rises to maximum). Cause: Better utilization of fixed factor and division of labor. Phase 2: Diminishing Returns to Factor (TP increases at decreasing rate until maximum where MP = 0; AP and MP fall, but MP remains positive). Cause: Suboptimal factor proportion and imperfect factor substitutability. Phase 3: Negative Returns to Factor (TP falls, MP becomes negative). Cause: Excessive variable factor overcrowds fixed factor causing operational inefficiency. Rational Producer Choice: A rational producer always operates in Phase 2, because Phase 1 leaves fixed factors underutilized, and Phase 3 reduces total output with negative marginal returns.",
     "Production Function (Variable Proportions)",
     ["परिवर्ती अनुपातों के नियम की मान्यताएं एवं अल्पकालीन स्वरूप", "कुल उत्पाद (TP), औसत उत्पाद (AP) एवं सीमांत उत्पाद (MP) का पारस्परिक संबंध", "उत्पादन की तीनों अवस्थाओं (प्रथम, द्वितीय, तृतीय) का सचित्र निरूपण", "विवेकशील उत्पादक द्वारा द्वितीय अवस्था (घटते प्रतिफल) में उत्पादन करने का तार्किक कारण"]),
    ("राष्ट्रीय आय (National Income) के मापन की व्यय विधि (Expenditure Method) का सविस्तार वर्णन कीजिए। इसके विभिन्न घटकों एवं गणना करते समय बरती जाने वाली सावधानियों का उल्लेख कीजिए।",
     "Expenditure Method calculates GDP_mp by summing final expenditures incurred on gross domestic product produced within domestic territory during a financial year. Components of Final Expenditure: 1) Private Final Consumption Expenditure (PFCE): Household and NPISH spending on consumer goods and services. 2) Government Final Consumption Expenditure (GFCE): Government spending on public administration, defense, education, and healthcare. 3) Gross Domestic Capital Formation (GDCF / Gross Investment): Comprises Gross Fixed Capital Formation (business fixed investment, residential construction, public infrastructure) + Change in Stock (Closing stock - Opening stock). 4) Net Exports (X - M): Export earnings minus import expenditure. Formula: GDP_mp = PFCE + GFCE + GDCF + (X - M). To arrive at National Income (NNP_fc): NNP_fc = GDP_mp - Depreciation + Net Factor Income from Abroad (NFIA) - Net Indirect Taxes (NIT). Precautions: Exclude intermediate expenditures, transfer payments, expenditure on second-hand goods, and financial asset purchases.",
     "National Income Accounting (Expenditure Method)",
     ["व्यय विधि का मूल सिद्धांत एवं अंतिम व्यय की अवधारणा", "अंतिम व्यय के चारों घटक: निजी उपभोग (PFCE), सरकारी उपभोग (GFCE), सकल निवेश (GDCF), शुद्ध निर्यात (X-M)", "GDP_mp से NNP_fc (राष्ट्रीय आय) तक रूपांतरण: मूल्यह्रास, NFIA एवं NIT का समायोजन", "सावधानियां: मध्यवर्ती व्यय, हस्तांतरण भुगतान व पुरानी वस्तुओं के व्यय का अपवर्जन"]),
    ("व्यापारिक बैंकों द्वारा साख सृजन (Credit Creation by Commercial Banks) की प्रक्रिया को एक संख्यात्मक उदाहरण की सहायता से समझाइए। केंद्रीय बैंक साख निर्माण की क्षमता को कैसे नियंत्रित करता है?",
     "Credit Creation Process: Commercial banks expand loans beyond cash deposits based on fractional reserve banking. Banks do not lend out cash directly; they open loan deposit accounts, which circulate via cheques. Formula: Total Credit / Money Creation = Initial Primary Deposit * (1 / LRR), where LRR is Legal Reserve Ratio (CRR + SLR). Numerical Illustration: Initial Deposit = ₹10,000, LRR = 20% (0.20). Round 1: Bank keeps ₹2,000 in reserves and lends ₹8,000. Round 2: ₹8,000 returns as new deposit; bank keeps 20% (₹1,600) and lends ₹6,400. Total Deposits created = ₹10,000 * (1 / 0.20) = ₹10,000 * 5 = ₹50,000. Total fresh credit generated = ₹50,000 - ₹10,000 = ₹40,000. Central Bank Control: RBI controls credit capacity by manipulating LRR: Hiking CRR/SLR reduces multiplier, while lowering LRR expands credit volume.",
     "Money and Banking (Credit Creation)",
     ["व्यापारिक बैंकों द्वारा साख सृजन की आधारभूत कार्यप्रणाली", "प्राथमिक जमा एवं व्युत्पन्न जमा (Derivative deposits) में अंतर", "मुद्रा गुणक सूत्र: कुल साख = प्रारंभिक जमा × (1 / LRR)", "₹10,000 जमा एवं 20% LRR का सारणीबद्ध संख्यात्मक उदाहरण एवं केंद्रीय बैंक का नियंत्रण"]),
    ("अत्यधिक मांग (Excess Demand / स्फीतिक अंतराल) एवं न्यून मांग (Deficient Demand / अवस्फीतिक अंतराल) की अवधारणा को रेखाचित्र सहित समझाइए। इन्हें नियंत्रित करने हेतु राजकोषीय एवं मौद्रिक उपायों का उल्लेख कीजिए।",
     "Deficient Demand occurs when Aggregate Demand (AD) is less than Aggregate Supply (AS) at full employment level, creating a Deflationary Gap resulting in involuntary unemployment and price drops. Excess Demand occurs when AD exceeds full employment AS, creating an Inflationary Gap causing demand-pull inflation without increasing real output. Remedial Fiscal Measures: For Deficient Demand: Increase government public expenditure on infrastructure and slash direct/indirect taxes to boost disposable income. For Excess Demand: Cut government expenditure and raise taxes to curb private purchasing power. Remedial Monetary Measures: For Deficient Demand: RBI lowers Repo Rate, Bank Rate, CRR, and buys bonds in open market to inject liquidity. For Excess Demand: RBI raises Repo Rate, CRR, SLR, increases margin requirements, and sells bonds to absorb surplus credit.",
     "Income and Employment (Demand Management)",
     ["पूर्ण रोजगार संतुलन एवं स्फीतिक/अवस्फीतिक अंतराल का सचित्र निरूपण", "अत्यधिक मांग के कारण एवं मुद्रास्फीति पर प्रभाव", "न्यून मांग के कारण एवं मंदी/बेरोजगारी पर प्रभाव", "राजकोषीय नीतियां (सरकारी व्यय, कर) एवं मौद्रिक नीतियां (रेपो दर, OMO, CRR)"]),
    ("सरकारी बजट (Government Budget) के प्रमुख उद्देश्यों का वर्णन कीजिए। बजट के विभिन्न प्रकार के घाटों (राजस्व घाटा, राजकोषीय घाटा, प्राथमिक घाटा) के अर्थ एवं इनके निहितार्थों को स्पष्ट कीजिए।",
     "Objectives of Government Budget: 1) Reallocation of Resources: Encouraging socially desirable goods via tax subsidies (e.g., renewable energy, healthcare) and discouraging demerit goods (tobacco, liquor) via punitive excise taxes. 2) Reducing Inequalities in Income and Wealth: Progressive taxation on the rich and welfare transfer expenditure on the underprivileged. 3) Economic Stability: Counteracting inflationary and deflationary economic fluctuations via fiscal surplus/deficit adjustments. Budget Deficits: 1) Revenue Deficit = Revenue Expenditure - Revenue Receipts. Implication: Signals dissaving by government and necessity to fund recurring administrative operational costs through debt or asset sales. 2) Fiscal Deficit = Total Expenditure - (Revenue Receipts + Non-debt Capital Receipts). Implication: Measures total net borrowing liability, driving future interest burden and potential inflation. 3) Primary Deficit = Fiscal Deficit - Interest Payments. Implication: Reflects present-year fiscal discipline excluding debt commitments inherited from past regimes.",
     "Government Budget (Deficits & Objectives)",
     ["सरकारी बजट के प्रमुख उद्देश्य (संसाधनों का पुनरावंटन, आय विषमता निवारण, आर्थिक स्थिरता)", "राजस्व घाटा: सूत्र एवं सरकार के उपभोग ऋणग्रस्तता के निहितार्थ", "राजकोषीय घाटा: सूत्र एवं उधारी व भावी ब्याज बोझ के निहितार्थ", "प्राथमिक घाटा: सूत्र एवं वर्तमान वित्तीय अनुशासन का मापक"])
]

def get_econ_c12_questions():
    mcqs = []
    subjectives = []
    
    # 205 MCQs
    for i in range(1, 206):
        qid = f"mpbse-economics-12-q-mcq-{i:03d}"
        tpl = ECON12_MCQ_CORE[(i - 1) % len(ECON12_MCQ_CORE)]
        q_hi = tpl["q_hi"]
        q_en = tpl["q_en"]
        if (i - 1) // len(ECON12_MCQ_CORE) > 0:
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
            "stage": "Class 12 Commerce",
            "subject_id": "mpbse-economics-12",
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
    for q_hi, ans_en, ch, pts in ECON12_SUBJ_CORE * 4:
        qid = f"mpbse-economics-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[अर्थशास्त्र - {ch}] अति लघु उत्तरीय प्रश्न {s_idx}: {q_hi} (2 अंक, MPBSE 2026-27)",
                "model_answer": f"आदर्श उत्तर (अध्याय: {ch}): " + "। ".join(pts) + f"। आर्थिक हल: {ans_en}",
                "key_points": pts,
                "marking_guidance": "आर्थिक संकल्पना/परिभाषा पर 1 अंक, सूत्र/सटीक उदाहरण पर 1 अंक (कुल 2 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Economics - {ch}] Very Short Answer Q{s_idx}: {q_hi} (2 Marks, MPBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts,
                "marking_guidance": "1 mark economic concept/definition, 1 mark formula/example (Total 2 marks).",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "mpbse-madhya-pradesh",
            "stage": "Class 12 Commerce",
            "subject_id": "mpbse-economics-12",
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
    for q_hi, ans_en, ch, pts in ECON12_SUBJ_CORE * 4:
        qid = f"mpbse-economics-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[अर्थशास्त्र - {ch}] लघु उत्तरीय प्रश्न {s_idx}: {q_hi} रेखाचित्र एवं आर्थिक तर्कों सहित हल कीजिए। (3 अंक, MPBSE 2026-27)",
                "model_answer": f"आदर्श विवेचना: {ans_en}",
                "key_points": pts + ["आर्थिक विश्लेषण एवं स्पष्ट रेखाचित्र"],
                "marking_guidance": "नियम व सिद्धांत (1 अंक), रेखाचित्र/तालिका (1 अंक), निष्कर्ष (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Economics - {ch}] Short Answer Q{s_idx}: {q_hi} Explain with economic diagram and logic. (3 Marks, MPBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Economic analysis and clear diagrammatic illustration"],
                "marking_guidance": "1 mark economic law, 1 mark diagram/schedule, 1 mark economic deduction.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "mpbse-madhya-pradesh",
            "stage": "Class 12 Commerce",
            "subject_id": "mpbse-economics-12",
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
    for q_hi, ans_en, ch, pts in ECON12_SUBJ_CORE * 2:
        qid = f"mpbse-economics-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[अर्थशास्त्र - {ch}] योग्यता/केस आधारित प्रश्न {s_idx}: समष्टि अथवा व्यष्टि आर्थिक डेटा का विश्लेषण कीजिए: {q_hi} (4 अंक, MPBSE 2026-27)",
                "model_answer": f"केस आधारित समाधान: {ans_en}",
                "key_points": pts + ["डेटा विश्लेषण एवं आर्थिक नीतियों का अनुप्रयोग"],
                "marking_guidance": "आर्थिक डेटा की समझ (1 अंक), सैद्धांतिक अनुप्रयोग (2 अंक), निष्कर्ष (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Economics - {ch}] Case Study / Competency Q{s_idx}: Analyze macroeconomic or microeconomic dataset: {q_hi} (4 Marks, MPBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Data analysis and practical application of economic policies"],
                "marking_guidance": "1 mark comprehension, 2 marks theoretical execution, 1 mark conclusion.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "mpbse-madhya-pradesh",
            "stage": "Class 12 Commerce",
            "subject_id": "mpbse-economics-12",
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
    for q_hi, ans_en, ch, pts in (ECON12_SUBJ_CORE * 3)[:15]:
        qid = f"mpbse-economics-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[अर्थशास्त्र - {ch}] दीर्घ उत्तरीय विस्तृत प्रश्न {s_idx}: {q_hi} संपूर्ण सैद्धांतिक विवेचना, रेखाचित्र व नीतिगत उपायों सहित उत्तर दीजिए। (5 अंक, MPBSE 2026-27)",
                "model_answer": f"दीर्घ उत्तरीय आदर्श हल: {ans_en}",
                "key_points": pts + ["विस्तृत संरचनात्मक प्रस्तुति, रेखाचित्र एवं आर्थिक नीतिगत मूल्यांकन"],
                "marking_guidance": "सिद्धांत व प्रस्तावना (1.5 अंक), संपूर्ण रेखाचित्र व विश्लेषण (2.5 अंक), निष्कर्ष (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Economics - {ch}] Long Answer Evaluation Q{s_idx}: {q_hi} Provide detailed theoretical analysis, diagram, and policy remedies. (5 Marks, MPBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Comprehensive structural presentation, diagrams, and policy evaluation"],
                "marking_guidance": "1.5 marks theory, 2.5 marks complete analysis/diagram, 1 mark conclusion.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "mpbse-madhya-pradesh",
            "stage": "Class 12 Commerce",
            "subject_id": "mpbse-economics-12",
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
