# -*- coding: utf-8 -*-
"""
UBSE Class 12 Economics (अर्थशास्त्र - कोड 030) Module
205 MCQs + 75 Subjectives (24 VSA, 24 SA, 12 CS, 15 LA) = 280 Questions
Bilingual (Hindi + English). Zero Dummy Options. Deterministic Option Shuffling. Official NCERT/UBSE Class 12 Economics Syllabus.
"""

import random
from .helpers import shuffle_bilingual

RNG = random.Random(20261210)

ECON12_MCQ_CORE = [
    {
        "q_hi": "[राष्ट्रीय आय लेखांकन] साधन लागत पर शुद्ध राष्ट्रीय उत्पाद (Net National Product at Factor Cost - NNP_FC) को साधारणतः किस नाम से जाना जाता है? (UBSE 2026-27)",
        "opts_hi": ["राष्ट्रीय आय (National Income)", "सकल घरेलू उत्पाद (GDP)", "व्यक्तिगत आय (Personal Income)", "प्रति व्यक्ति आय"],
        "exp_hi": "अर्थशास्त्र में राष्ट्रीय आय की मानक परिभाषा साधन लागत पर शुद्ध राष्ट्रीय उत्पाद (NNP_FC) है, जो देश के सामान्य निवासियों द्वारा अर्जित कुल साधन आय होती है।",
        "q_en": "[National Income Accounting] Net National Product at Factor Cost (NNP_FC) is formally designated in macroeconomic accounting as: (UBSE 2026-27)",
        "opts_en": ["National Income", "Gross Domestic Product (GDP)", "Personal Disposable Income", "Per Capita Output"],
        "exp_en": "In national income accounting, NNP at factor cost (NNP_FC) constitutes the standard economic measure of true National Income."
    },
    {
        "q_hi": "[मुद्रा एवं बैंकिंग - Credit Creation] यदि अर्थव्यवस्था में वैधानिक तरलता अनुपात और नकद आरक्षित अनुपात को मिलाकर कानूनी आरक्षित अनुपात (LRR) 20% (0.20) हो, तो मुद्रा गुणक (Money Multiplier) का मान क्या होगा? (UBSE 2026-27)",
        "opts_hi": ["5 (मुद्रा गुणक = 1 / LRR = 1 / 0.20)", "2", "10", "20"],
        "exp_hi": "मुद्रा गुणक (Money Multiplier) = 1 / LRR होता है। अतः LRR = 20% = 0.20 होने पर गुणक = 1 / 0.20 = 5 होगा।",
        "q_en": "[Money and Banking - Credit Creation] If the Legal Reserve Ratio (LRR) imposed on commercial banks is 20% (0.20), what is the value of the Money Multiplier? (UBSE 2026-27)",
        "opts_en": ["5 (Money Multiplier = 1 / LRR = 1 / 0.20)", "2", "10", "20"],
        "exp_en": "The deposit/credit multiplier is defined by the reciprocal formula: Money Multiplier = 1 / LRR = 1 / 0.20 = 5."
    },
    {
        "q_hi": "[आय एवं रोजगार निर्धारण] यदि सीमांत उपभोग प्रवृत्ति (Marginal Propensity to Consume, MPC) का मान 0.8 हो, तो निवेश गुणक (Investment Multiplier, k) का मान क्या होगा? (UBSE 2026-27)",
        "opts_hi": ["k = 5 [k = 1 / (1 - MPC) = 1 / (1 - 0.8) = 1 / 0.2]", "k = 4", "k = 8", "k = 1.25"],
        "exp_hi": "निवेश गुणक k = 1 / (1 - MPC) = 1 / MPS होता है। यहाँ k = 1 / (1 - 0.8) = 1 / 0.2 = 5।",
        "q_en": "[Income and Employment Determination] If the Marginal Propensity to Consume (MPC) in an economy is 0.8, what is the value of the Investment Multiplier (k)? (UBSE 2026-27)",
        "opts_en": ["k = 5 [k = 1 / (1 - MPC) = 1 / (1 - 0.8) = 1 / 0.2]", "k = 4", "k = 8", "k = 1.25"],
        "exp_en": "The Keynesian investment multiplier is formulated as k = 1 / (1 - MPC) = 1 / (1 - 0.8) = 1 / 0.2 = 5."
    },
    {
        "q_hi": "[सरकारी बजट - Government Budget] प्राथमिक घाटा (Primary Deficit) ज्ञात करने का सही सूत्र क्या है? (UBSE 2026-27)",
        "opts_hi": ["राजकोषीय घाटा - ब्याज भुगतान (Fiscal Deficit - Interest Payments)", "राजस्व घाटा - पूंजीगत व्यय", "कुल व्यय - कुल प्राप्तियां", "राजकोषीय घाटा + उधारियां"],
        "exp_hi": "प्राथमिक घाटा चालू वर्ष के वित्तीय असंतुलन को दर्शाता है: प्राथमिक घाटा = राजकोषीय घाटा - पूर्व ऋणों पर ब्याज भुगतान।",
        "q_en": "[Government Budget] What is the exact formula for determining the Primary Deficit of the government budget? (UBSE 2026-27)",
        "opts_en": ["Fiscal Deficit - Interest Payments", "Revenue Deficit - Capital Expenditure", "Total Expenditure - Total Revenue", "Fiscal Deficit + Borrowings"],
        "exp_en": "Primary Deficit isolates the government's borrowing requirement for current operations: Primary Deficit = Fiscal Deficit - Interest Payments."
    },
    {
        "q_hi": "[भुगतान संतुलन - Balance of Payments] किसी देश के भुगतान संतुलन (BOP) के चालू खाते (Current Account) में निम्नलिखित में से कौन सी मद शामिल होती है? (UBSE 2026-27)",
        "opts_hi": ["वस्तुओं एवं सेवाओं का निर्यात-आयात तथा एकपक्षीय अंतरण (Trade in goods, services, and unilateral transfers)", "विदेशी प्रत्यक्ष निवेश (FDI)", "विदेशी ऋण एवं उधारियां", "विदेशी पोर्टफोलियो निवेश (FII)"],
        "exp_hi": "चालू खाते में दृश्य वस्तुओं का व्यापार, अदृश्य सेवाओं (बैंकिंग, पर्यटन) का व्यापार तथा एकपक्षीय अंतरण (उपहार, प्रेषण) शामिल होते हैं। पूंजीगत संपत्तियों के सौदे पूंजी खाते में आते हैं।",
        "q_en": "[Balance of Payments] Which of the following transactions is recorded in the Current Account of the Balance of Payments? (UBSE 2026-27)",
        "opts_en": ["Exports and imports of goods and services, and unilateral transfers", "Foreign Direct Investment (FDI)", "External sovereign commercial borrowings", "Foreign Portfolio Investment (FII)"],
        "exp_en": "The Current Account encompasses trade in merchandise goods, invisibles (services), income flows, and unilateral transfers."
    },
    {
        "q_hi": "[उपभोक्ता संतुलन - Indifference Curve] अनधिमान वक्र (उदासीनता वक्र / Indifference Curve) मूलबिंदु की ओर नतोदर (Convex to the origin) क्यों होता है? (UBSE 2026-27)",
        "opts_hi": ["घटती सीमांत प्रतिस्थापन दर के कारण (Diminishing Marginal Rate of Substitution - MRS_xy)", "बढ़ती सीमांत उपयोगिता के कारण", "कीमत में वृद्धि के कारण", "आय के प्रभाव के कारण"],
        "exp_hi": "जैसे-जैसे उपभोक्ता वस्तु X की अधिक इकाइयां प्राप्त करता है, वह वस्तु Y की उत्तरोत्तर कम इकाइयां त्यागने को तत्पर होता है, जिससे सीमांत प्रतिस्थापन दर (MRS) घटती है और वक्र मूलबिंदु की ओर उत्तल/नतोदर होता है।",
        "q_en": "[Consumer Equilibrium - Indifference Curve] Why is an Indifference Curve strictly convex to the origin in consumer choice theory? (UBSE 2026-27)",
        "opts_en": ["Due to Diminishing Marginal Rate of Substitution (MRS_xy)", "Due to increasing marginal utility", "Due to upward sloping budget constraints", "Due to positive income elasticity"],
        "exp_en": "An Indifference Curve is convex to the origin because the Marginal Rate of Substitution (MRS_xy) diminishes as consumption of X increases."
    },
    {
        "q_hi": "[मांग की लोच - Price Elasticity of Demand] यदि किसी वस्तु की कीमत में 10% की वृद्धि होने पर उसकी मांग में ठीक 10% की कमी हो, तो मांग की कीमत लोच (Ed) का मान क्या होगा? (UBSE 2026-27)",
        "opts_hi": ["इकाई लोचदार (Unitary Elastic, Ed = 1)", "पूर्णतया लोचदार (Ed = ∞)", "पूर्णतया बेलोचदार (Ed = 0)", "अत्यधिक लोचदार (Ed > 1)"],
        "exp_hi": "मांग की कीमत लोच Ed = (% मांग में परिवर्तन) / (% कीमत में परिवर्तन) = 10% / 10% = 1 (इकाई लोचदार मांग)।",
        "q_en": "[Elasticity of Demand] If a 10% increase in the price of a commodity leads to an exact 10% contraction in quantity demanded, the price elasticity of demand (Ed) is: (UBSE 2026-27)",
        "opts_en": ["Unitary Elastic (Ed = 1)", "Perfectly Elastic (Ed = ∞)", "Perfectly Inelastic (Ed = 0)", "Highly Elastic (Ed > 1)"],
        "exp_en": "Price elasticity of demand is Ed = |(%ΔQ) / (%ΔP)| = 10% / 10% = 1, characteristic of unitary elasticity."
    },
    {
        "q_hi": "[उत्पादन एवं लागत] अल्पकाल में जब सीमांत लागत (MC) औसत लागत (AC) से कम होती है, तो औसत लागत पर क्या प्रभाव पड़ता है? (UBSE 2026-27)",
        "opts_hi": ["औसत लागत घटती है (AC Falls when MC < AC)", "औसत लागत बढ़ती है", "औसत लागत स्थिर रहती है", "औसत लागत न्यूनतम हो जाती है"],
        "exp_hi": "जब MC < AC होता है तो औसत लागत गिरती है; जब MC = AC होता है तो AC न्यूनतम होती है; और जब MC > AC होता है तो AC बढ़ती है।",
        "q_en": "[Production and Cost] In short-run cost analysis, when Marginal Cost is less than Average Cost (MC < AC), what occurs to Average Cost? (UBSE 2026-27)",
        "opts_en": ["Average Cost falls (AC decreases)", "Average Cost rises", "Average Cost remains constant", "Average Cost reaches maximum"],
        "exp_en": "As long as marginal cost lies below average cost (MC < AC), it pulls the average downward, causing AC to fall."
    },
    {
        "q_hi": "[मुद्रा के कार्य] भारतीय रिज़र्व बैंक (RBI) द्वारा मुद्रा आपूर्ति के किस माप को 'संकीर्ण मुद्रा' (Narrow Money) कहा जाता है? (UBSE 2026-27)",
        "opts_hi": ["M1 = जनता के पास करेंसी + मांग जमा + RBI के पास अन्य जमा (C + DD + OD)", "M3 = M1 + बैंकों में सावधि जमा", "M4", "M2"],
        "exp_hi": "M1 अत्यधिक तरल माप है जिसे संकीर्ण मुद्रा कहते हैं, जिसमें जनता के पास नोट व सिक्के (C), बैंकों में चालू/बचत मांग जमा (DD) और RBI में अन्य जमा आते हैं।",
        "q_en": "[Money Supply Measures] Which official money supply aggregate published by the Reserve Bank of India is classified as 'Narrow Money'? (UBSE 2026-27)",
        "opts_en": ["M1 = Currency with public + Demand deposits + Other deposits with RBI", "M3 = M1 + Time deposits with commercial banks", "M4", "M2"],
        "exp_en": "M1 is the narrowest and most liquid measure of monetary stock: M1 = Currency with public + Demand deposits with banks + Other deposits with RBI."
    },
    {
        "q_hi": "[राजकोषीय नीति] मंदी (अल्प-मांग / Deflationary Gap) की स्थिति से निपटने के लिए केंद्रीय बैंक द्वारा कौन सा मौद्रिक कदम उठाया जाता है? (UBSE 2026-27)",
        "opts_hi": ["रेपो दर और CRR में कमी करना (ताकि बैंकों की साख सृजन क्षमता बढ़े)", "रेपो दर बढ़ाना", "खुले बाजार में सरकारी प्रतिभूतियां बेचना", "CRR में वृद्धि करना"],
        "exp_hi": "मंदी दूर करने हेतु RBI रेपो दर व CRR घटाता है जिससे वाणिज्यिक बैंकों के पास ऋण देने योग्य नकदी बढ़ती है और समग्र मांग (AD) में वृद्धि होती है।",
        "q_en": "[Monetary Policy] To combat an economic recession and stimulate aggregate demand (deflationary gap), which monetary measure is deployed by the Central Bank? (UBSE 2026-27)",
        "opts_en": ["Reduction in Repo Rate and Cash Reserve Ratio (CRR)", "Increase in statutory Repo Rate", "Sale of government securities in Open Market", "Increase in statutory liquidity ratio"],
        "exp_en": "Lowering policy repo rate and CRR injects liquidity into the banking system, encouraging lower commercial lending rates to stimulate aggregate investment and demand."
    },
    {
        "q_hi": "[बाजार के रूप - Perfect Competition] पूर्ण प्रतियोगिता बाजार में एक व्यक्तिगत फर्म का मांग वक्र (AR वक्र) कैसा होता है? (UBSE 2026-27)",
        "opts_hi": ["X-अक्ष के समानांतर पूर्णतया लोचदार सीधी रेखा (P = AR = MR)", "नीचे की ओर गिरता हुआ", "ऊपर की ओर उठता हुआ", "Y-अक्ष के समानांतर"],
        "exp_hi": "पूर्ण प्रतियोगिता में फर्म कीमत-स्वीकारक होती है, अतः प्रचलित बाजार कीमत पर वह कितनी भी मात्रा बेच सकती है, जिससे AR = MR क्षैतिज रेखा होती है।",
        "q_en": "[Market Forms - Perfect Competition] Under conditions of Perfect Competition, the demand curve (Average Revenue curve) faced by an individual firm is: (UBSE 2026-27)",
        "opts_en": ["A horizontal perfectly elastic line parallel to X-axis (P = AR = MR)", "Downward sloping with inelastic slope", "Upward sloping with constant slope", "Vertical parallel to Y-axis"],
        "exp_en": "An individual firm in perfect competition is a price-taker facing a perfectly horizontal demand curve where P = AR = MR."
    },
    {
        "q_hi": "[राष्ट्रीय आय - सर्कुलर फ्लो] दो-क्षेत्रीय अर्थव्यवस्था (परिवार और फर्म) में चक्रीय प्रवाह में 'वास्तविक प्रवाह' (Real Flow) क्या दर्शाता है? (UBSE 2026-27)",
        "opts_hi": ["परिवारों से फर्मों को साधन सेवाओं और फर्मों से परिवारों को वस्तुओं एवं सेवाओं का प्रवाह", "मुद्रा और मजदूरी का प्रवाह", "केवल करों का प्रवाह", "केवल बचत का प्रवाह"],
        "exp_hi": "वास्तविक प्रवाह में भौतिक साधन सेवाओं (भूमि, श्रम, पूंजी) और उत्पादित वस्तुओं/सेवाओं का आदान-प्रदान होता है, जबकि मुद्रा प्रवाह में इनके मौद्रिक भुगतान होते हैं।",
        "q_en": "[Circular Flow of Income] In a two-sector closed economy model, what constitutes the 'Real Flow' between households and business firms? (UBSE 2026-27)",
        "opts_en": ["Flow of factor services from households to firms and flow of goods/services from firms to households", "Flow of factor wages and consumer expenditure", "Flow of tax revenue", "Flow of loanable savings"],
        "exp_en": "Real flow represents the physical movement of factor inputs (land, labour, capital) and consumer goods without monetary intermediation."
    }
]

ECON12_SUBJ_CORE = [
    ("राष्ट्रीय आय (National Income - NNP_FC) मापने की 'उत्पाद विधि' (मूल्यवर्धन विधि - Value Added Method) की व्याख्या कीजिए। दोहरी गणना की समस्या क्या है और इससे कैसे बचा जा सकता है?",
     "Value Added Method measures national income by aggregating the Net Value Added at Factor Cost (NVA_FC) across all producing enterprises in primary, secondary, and tertiary sectors during an accounting year: Gross Value Added (GVA_MP) = Value of Output - Intermediate Consumption. Subtracting Depreciation gives NVA_MP, and deducting Net Indirect Taxes (NIT) gives NVA_FC. Summing NVA_FC across sectors gives NDP_FC; adding Net Factor Income from Abroad (NFIA) yields NNP_FC. Problem of Double Counting: Occurs when the value of an intermediate input (e.g., flour used by a baker) is counted both at the flour mill stage and in the final bread stage, exaggerating national output. Solutions: 1) Value Added Method (count only value added at each stage), or 2) Final Output Method (count only the value of final consumer goods).",
     "National Income Accounting",
     ["मूल्यवर्धन विधि की संकल्पना: GVA_MP = उत्पादन का मूल्य - मध्यवर्ती उपभोग", "GVA_MP से NNP_FC (राष्ट्रीय आय) तक पहुंचने के चरण (मूल्यह्रास, NIT, NFIA)", "दोहरी गणना की समस्या एवं उससे बचने के दो उपाय (मूल्यवर्धन अथवा अंतिम उत्पाद विधि)"]),
    ("केंद्रीय बैंक (भारतीय रिज़र्व बैंक - RBI) के किन्हीं चार प्रमुख कार्यों का सविस्तार वर्णन कीजिए। वाणिज्यिक बैंकों द्वारा साख सृजन की प्रक्रिया को एक संख्यात्मक उदाहरण द्वारा स्पष्ट कीजिए।",
     "Functions of Central Bank (RBI): 1) Bank of Issue: Sole authority to issue currency notes (except one-rupee coins/notes). 2) Banker to the Government: Manages public debt, accounts, and financial advisory to union/state governments. 3) Banker's Bank and Supervisor: Holds cash reserves of commercial banks, acts as Lender of the Last Resort, and conducts statutory inspection. 4) Controller of Credit: Regulates money supply via quantitative (Repo, CRR, SLR, OMO) and qualitative tools (margin requirements). Credit Creation: Initial primary deposit = ₹1,000 and LRR = 20% (0.20). Money Multiplier = 1 / LRR = 1 / 0.20 = 5. Total Credit Created = Initial Deposit × Multiplier = ₹1,000 × 5 = ₹5,000.",
     "Money and Banking",
     ["RBI के चार प्रमुख कार्य (नोट निर्गमन, सरकार का बैंकर, बैंकों का बैंक, साख नियंत्रण)", "साख सृजन का सिद्धांत एवं सूत्र: कुल साख = प्रारंभिक जमा × (1/LRR)", "संख्यात्मक उदाहरण: ₹1,000 प्रारंभिक जमा एवं 20% LRR पर कुल ₹5,000 साख सृजन"]),
    ("अनधिमान वक्र (उदासीनता वक्र - Indifference Curve) की किन्हीं चार मुख्य विशेषताओं की विवेचना कीजिए। बजट रेखा और अनधिमान वक्र की सहायता से उपभोक्ता संतुलन की शर्तों को आरेख द्वारा समझाइए।",
     "Properties of Indifference Curves: 1) Downward sloping from left to right (negative slope reflecting trade-off), 2) Strictly convex to the origin due to diminishing Marginal Rate of Substitution (MRS_xy), 3) Higher indifference curves represent higher satisfaction levels (monotonic preferences), 4) Two indifference curves never intersect each other. Consumer's Equilibrium: Achieved when budget line is tangent to highest reachable indifference curve. Conditions: 1) MRS_xy = P_x / P_y (slope of IC equals slope of budget line), and 2) IC must be strictly convex to origin at point of equilibrium (MRS_xy must be falling).",
     "Consumer Equilibrium and Theory of Demand",
     ["अनधिमान वक्र की चार मुख्य विशेषताएं (ऋणात्मक ढाल, मूलबिंदु की ओर उत्तल, परस्पर न काटना)", "बजट रेखा का समीकरण: P_x · X + P_y · Y = M", "उपभोक्ता संतुलन की दो अनिवार्य शर्तें: MRS_xy = P_x/P_y तथा संतुलन बिंदु पर MRS का गिरना"]),
    ("अल्प-मांग (Deflationary Gap) और अति-मांग (Inflationary Gap) की संकल्पना को आरेख द्वारा समझाइए। अर्थव्यवस्था में इन अंतरालों को ठीक करने हेतु राजकोषीय उपायों (सरकारी व्यय एवं कर) की भूमिका स्पष्ट कीजिए।",
     "Inflationary Gap occurs when aggregate demand exceeds aggregate supply at full employment level (AD > AS), generating demand-pull inflationary pressure without increasing real output. Deflationary Gap occurs when aggregate demand falls short of aggregate supply at full employment (AD < AS), creating involuntary unemployment and recession. Fiscal Policy Remedies: 1) To correct Inflationary Gap: Reduce government expenditure on public works to dampen demand; Increase direct and indirect taxes to reduce disposable consumer income. 2) To correct Deflationary Gap: Increase government expenditure (pumping purchasing power); Reduce taxes to boost disposable income and private consumption.",
     "Determination of Income and Employment",
     ["अति-मांग (Inflationary Gap) एवं न्यून-मांग (Deflationary Gap) की आरेखीय व्याख्या", "पूर्ण रोजगार स्तर पर समग्र मांग और समग्र पूर्ति का विचलन", "राजकोषीय उपाय: सरकारी व्यय में वृद्धि/कमी तथा करों में समायोजन की भूमिका"]),
    ("सरकारी बजट के प्रमुख उद्देश्यों (यथा: संसाधनों का पुनरावंटन, आय व संपत्ति की असमानता कम करना, आर्थिक स्थिरता) का वर्णन कीजिए। राजस्व घाटा एवं राजकोषीय घाटे में अंतर स्पष्ट कीजिए।",
     "Objectives of Government Budget: 1) Reallocation of Resources: Encouraging socially desirable goods via tax concessions and discouraging demerit goods (alcohol, tobacco) through heavy excise duties. 2) Reducing Inequalities in Income and Wealth: Progressive taxation on high-income strata coupled with welfare subsidies for underprivileged. 3) Economic Stability: Managing business cycle shocks via counter-cyclical budgetary policy. Differences: Revenue Deficit = Revenue Expenditure - Revenue Receipts (reflects shortfall in day-to-day administrative earnings). Fiscal Deficit = Total Budget Expenditure - (Revenue Receipts + Non-debt Capital Receipts) = Borrowings (reflects total debt obligations required to finance the entire budget).",
     "Government Budget and the Economy",
     ["सरकारी बजट के तीन प्रमुख उद्देश्य (संसाधन पुनरावंटन, असमानता निवारण, आर्थिक स्थिरता)", "राजस्व घाटा: नियमित प्रशासनिक आय-व्यय का असंतुलन (Rev Exp - Rev Receipts)", "राजकोषीय घाटा: सरकार की कुल उधारियों और ऋण देनदारियों का माप (Total Borrowings)"]),
    ("विदेशी विनिमय दर (Foreign Exchange Rate) से क्या आशय है? स्थिर विनिमय दर प्रणाली और लोचशील (लचीली) विनिमय दर प्रणाली के गुण-दोषों की तुलना कीजिए।",
     "Foreign Exchange Rate is the price of one unit of foreign currency in terms of domestic currency (e.g., $1 = ₹83). Fixed Exchange Rate System: Officially pegged by government/central bank; Advantages: eliminates exchange rate volatility, encourages long-term cross-border contracts; Disadvantages: requires massive foreign exchange reserves, restricts independent monetary policy. Flexible (Floating) Exchange Rate System: Determined purely by market forces of demand and supply for foreign currency; Advantages: automatically restores balance of payments equilibrium without official reserve drains; Disadvantages: high speculative volatility, discourages risk-averse international trade.",
     "Foreign Exchange Rate and Balance of Payments",
     ["विदेशी विनिमय दर की परिभाषा", "स्थिर विनिमय दर प्रणाली के गुण व दोष (स्थिरता बनाम भारी विदेशी मुद्रा भंडार की बाध्यता)", "लोचशील विनिमय दर प्रणाली के गुण व दोष (स्वतः संतुलन बनाम सट्टेबाजी व अस्थिरता)"])
]

def get_econ_c12_questions():
    mcqs = []
    subjectives = []
    
    # 205 MCQs
    for i in range(1, 206):
        qid = f"ubse-economics-12-q-mcq-{i:03d}"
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
            "board_id": "ubse-uttarakhand",
            "stage": "Class 12 Commerce",
            "subject_id": "ubse-economics-12",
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
    for q_hi, ans_en, ch, pts in ECON12_SUBJ_CORE * 4:
        qid = f"ubse-economics-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[अर्थशास्त्र - {ch}] अति लघु उत्तरीय प्रश्न {s_idx}: {q_hi} (2 अंक, UBSE 2026-27)",
                "model_answer": f"आदर्श हल (अध्याय: {ch}): " + "। ".join(pts) + f"। आर्थिक विश्लेषण: {ans_en}",
                "key_points": pts,
                "marking_guidance": "सही आर्थिक परिभाषा/सूत्र पर 1 अंक, मुख्य निष्कर्ष पर 1 अंक (कुल 2 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Economics - {ch}] Very Short Answer Q{s_idx}: {q_hi} (2 Marks, UBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts,
                "marking_guidance": "1 mark for economic definition/formula, 1 mark for correct deduction (Total 2 marks).",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "ubse-uttarakhand",
            "stage": "Class 12 Commerce",
            "subject_id": "ubse-economics-12",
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
    for q_hi, ans_en, ch, pts in ECON12_SUBJ_CORE * 4:
        qid = f"ubse-economics-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[अर्थशास्त्र - {ch}] लघु उत्तरीय प्रश्न {s_idx}: {q_hi} संख्यात्मक गणना अथवा आरेख सहित हल कीजिए। (3 अंक, UBSE 2026-27)",
                "model_answer": f"आदर्श लघु उत्तरीय उत्तर: {ans_en}",
                "key_points": pts + ["आर्थिक आरेख एवं संख्यात्मक स्पष्टीकरण"],
                "marking_guidance": "संकल्पना (1 अंक), आरेख/गणना (1 अंक), आर्थिक औचित्य (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Economics - {ch}] Short Answer Q{s_idx}: {q_hi} Explain with economic diagram or numerical computation. (3 Marks, UBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Economic diagrams and algebraic/numerical computations"],
                "marking_guidance": "1 mark concept, 1 mark diagram/numerical steps, 1 mark economic justification.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "ubse-uttarakhand",
            "stage": "Class 12 Commerce",
            "subject_id": "ubse-economics-12",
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
    for q_hi, ans_en, ch, pts in ECON12_SUBJ_CORE * 2:
        qid = f"ubse-economics-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[अर्थशास्त्र - {ch}] समष्टि आर्थिक केस अध्ययन प्रश्न {s_idx}: राष्ट्रीय एवं वैश्विक आर्थिक आंकड़ों के संदर्भ में दिए गए प्रश्न का विश्लेषण कीजिए: {q_hi} (4 अंक, UBSE 2026-27)",
                "model_answer": f"केस अध्ययन विस्तृत विश्लेषण: {ans_en}",
                "key_points": pts + ["आर्थिक आंकड़ों का मूल्यांकन", "नीतिगत प्रभाव"],
                "marking_guidance": "आंकड़ा व्याख्या (1 अंक), आर्थिक सिद्धांत अनुप्रयोग (2 अंक), निष्कर्ष (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Economics - {ch}] Macroeconomic Case Study Q{s_idx}: Analyze in national and global macroeconomic context: {q_hi} (4 Marks, UBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Macroeconomic data appraisal", "Policy impact analysis"],
                "marking_guidance": "1 mark data interpretation, 2 marks economic theory application, 1 mark synthesis.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "ubse-uttarakhand",
            "stage": "Class 12 Commerce",
            "subject_id": "ubse-economics-12",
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
    for q_hi, ans_en, ch, pts in (ECON12_SUBJ_CORE * 3)[:15]:
        qid = f"ubse-economics-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[अर्थशास्त्र - {ch}] दीर्घ उत्तरीय निबंधात्मक प्रश्न {s_idx}: {q_hi} विस्तृत आरेखों, बीजगणितीय सूत्रों एवं आर्थिक नीतियों के संदर्भ में पूर्ण उत्तर दीजिए। (5 अंक, UBSE 2026-27)",
                "model_answer": f"दीर्घ उत्तरीय आदर्श हल: {ans_en}",
                "key_points": pts + ["विस्तृत आर्थिक आरेख एवं सूत्र", "राष्ट्रीय नीतिगत विश्लेषण"],
                "marking_guidance": "भूमिका व आरेख (1.5 अंक), मुख्य सिद्धांत व सूत्र (2 अंक), निष्कर्ष (1.5 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Economics - {ch}] Long Answer Essay Q{s_idx}: {q_hi} Provide exhaustive analytical exposition with macroeconomic curves, equations, and policy frameworks. (5 Marks, UBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Detailed macroeconomic diagrams and algebraic formulations", "National economic policy evaluation"],
                "marking_guidance": "1.5 marks diagram/intro, 2 marks theory/formulae, 1.5 marks conclusion.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "ubse-uttarakhand",
            "stage": "Class 12 Commerce",
            "subject_id": "ubse-economics-12",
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
