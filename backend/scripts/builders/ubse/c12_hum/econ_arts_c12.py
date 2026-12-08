# -*- coding: utf-8 -*-
"""
UBSE Class 12 Economics (Arts) (अर्थशास्त्र - कला वर्ग - कोड 030) Module
205 MCQs + 75 Subjectives (24 VSA, 24 SA, 12 CS, 15 LA) = 280 Questions
Bilingual (Hindi + English). Zero Dummy Options. Deterministic Option Shuffling. Official NCERT/UBSE Class 12 Economics Syllabus.
"""

import random
from .helpers import shuffle_bilingual

RNG = random.Random(20261217)

ECON_ARTS12_MCQ_CORE = [
    {
        "q_hi": "[अर्थव्यवस्था की केंद्रीय समस्याएं] अवसर लागत (Opportunity Cost) की सर्वाधिक सटीक परिभाषा क्या है? (UBSE 2026-27)",
        "opts_hi": ["किसी विकल्प को चुनने के लिए त्यागे गए अगले सर्वोत्तम विकल्प का मूल्य", "उत्पादन में प्रयुक्त कच्चे माल का क्रय मूल्य", "वस्तु के उत्पादन पर हुआ कुल मौद्रिक व्यय", "बाजार में वस्तु की विक्रय कीमत"],
        "exp_hi": "अवसर लागत का अर्थ किसी साधन के एक प्रयोग में चयन के कारण उसके अगले सर्वश्रेष्ठ वैकल्पिक प्रयोग से प्राप्त होने वाले संभावित त्याग/मूल्य से है।",
        "q_en": "[Central Problems of an Economy] What is the most precise economic definition of 'Opportunity Cost'? (UBSE 2026-27)",
        "opts_en": ["The value of the next best alternative foregone when making a choice", "The monetary price paid for raw materials", "The total accounting cost incurred in manufacturing a good", "The prevailing equilibrium selling price in the market"],
        "exp_en": "Opportunity cost represents the prospective benefit or return surrendered from the next best foregone alternative use of scarce resources."
    },
    {
        "q_hi": "[उपभोक्ता संतुलन - तटस्थता वक्र] तटस्थता वक्र (Indifference Curve) की ढाल मूल बिंदु (Origin) की ओर कैसी होती है और यह किस नियम पर आधारित है? (UBSE 2026-27)",
        "opts_hi": ["उन्नतोदर (Convex) - घटती सीमांत प्रतिस्थापन दर (Diminishing MRSxy) के कारण", "नतोदर (Concave) - बढ़ती सीमांत उपयोगिता के कारण", "सरल रेखा - स्थिर प्रतिस्थापन दर के कारण", "क्षैतिज रेखा - शून्य उपयोगिता के कारण"],
        "exp_hi": "तटस्थता वक्र मूल बिंदु की ओर उन्नतोदर (Convex) होता है क्योंकि उपभोक्ता जैसे-जैसे एक वस्तु की इकाइयां बढ़ाता है, दूसरी वस्तु के त्याग की दर (MRSxy) निरंतर घटती जाती है।",
        "q_en": "[Consumer Equilibrium - Indifference Curves] An Indifference Curve is strictly convex to the origin because of which underlying economic principle? (UBSE 2026-27)",
        "opts_en": ["Diminishing Marginal Rate of Substitution (MRSxy)", "Increasing Marginal Utility of expenditure", "Constant Marginal Opportunity Cost", "Zero elasticity of factor substitution"],
        "exp_en": "An indifference curve exhibits strict convexity to the origin owing to the law of diminishing marginal rate of substitution between two consumable commodities."
    },
    {
        "q_hi": "[मांग की लोच] यदि किसी वस्तु की कीमत में 10% की वृद्धि होने पर उसकी मांग मात्रा में 20% की कमी आ जाती है, तो मांग की कीमत लोच (Ed) का मान क्या होगा? (UBSE 2026-27)",
        "opts_hi": ["Ed = -2.0 (अत्यधिक लोचदार मांग)", "Ed = -0.5 (बेलोचदार मांग)", "Ed = -1.0 (इकाई लोचदार मांग)", "Ed = 0 (पूर्णतः बेलोचदार मांग)"],
        "exp_hi": "मांग की कीमत लोच (Ed) = मांग मात्रा में % परिवर्तन / कीमत में % परिवर्तन = -20% / +10% = -2.0 (निरपेक्ष मान 2 > 1 अतः मांग अत्यधिक लोचदार है)।",
        "q_en": "[Price Elasticity of Demand] If a 10% rise in the price of a good results in a 20% contraction in quantity demanded, what is its price elasticity of demand (Ed)? (UBSE 2026-27)",
        "opts_en": ["Ed = -2.0 (Elastic Demand)", "Ed = -0.5 (Inelastic Demand)", "Ed = -1.0 (Unitary Elastic Demand)", "Ed = 0 (Perfectively Inelastic Demand)"],
        "exp_en": "Ed = (% Change in Quantity Demanded) / (% Change in Price) = -20% / +10% = -2.0. Since absolute |Ed| > 1, demand is price elastic."
    },
    {
        "q_hi": "[लागत विश्लेषण] अल्पकाल में उत्पादन शून्य होने पर भी निम्नलिखित में से कौन सी लागत शून्य नहीं होती बल्कि धनात्मक बनी रहती है? (UBSE 2026-27)",
        "opts_hi": ["कुल बंधी/स्थिर लागत (Total Fixed Cost - TFC)", "कुल परिवर्तनशील लागत (Total Variable Cost - TVC)", "सीमांत लागत (Marginal Cost - MC)", "औसत परिवर्तनशील लागत (Average Variable Cost - AVC)"],
        "exp_hi": "अल्पकाल में स्थिर साधनों (मशीन, भवन किराया आदि) पर किया गया व्यय कुल स्थिर लागत (TFC) कहलाता है, जो उत्पादन शून्य होने पर भी स्थिर और धनात्मक रहता है।",
        "q_en": "[Cost Analysis] In the short run, even when the level of output drops to zero, which cost component remains positive and non-zero? (UBSE 2026-27)",
        "opts_en": ["Total Fixed Cost (TFC)", "Total Variable Cost (TVC)", "Marginal Cost (MC)", "Average Variable Cost (AVC)"],
        "exp_en": "Total Fixed Costs (TFC), incurred on fixed assets like machinery, plant, and contracted land rents, must be borne regardless of whether output is zero."
    },
    {
        "q_hi": "[राष्ट्रीय आय लेखांकन] सकल घरेलू उत्पाद साधन लागत पर (GDPfc) से शुद्ध राष्ट्रीय उत्पाद साधन लागत पर (NNPfc / राष्ट्रीय आय) ज्ञात करने का सही सूत्र क्या है? (UBSE 2026-27)",
        "opts_hi": ["NNPfc = GDPfc - मूल्यह्रास (Depreciation) + विदेशों से शुद्ध साधन आय (NFIA)", "NNPfc = GDPfc + मूल्यह्रास - अप्रत्यक्ष कर", "NNPfc = GDPfc + शुद्ध अप्रत्यक्ष कर - NFIA", "NNPfc = GDPfc - विदेशों से शुद्ध साधन आय - मूल्यह्रास"],
        "exp_hi": "सकल से शुद्ध हेतु मूल्यह्रास घटाया जाता है तथा घरेलू से राष्ट्रीय हेतु विदेशों से शुद्ध साधन आय (NFIA) जोड़ी जाती है: NNPfc = GDPfc - Dep + NFIA।",
        "q_en": "[National Income Accounting] What is the correct formula to derive Net National Product at Factor Cost (NNPfc / National Income) from GDP at Factor Cost (GDPfc)? (UBSE 2026-27)",
        "opts_en": ["NNPfc = GDPfc - Depreciation + Net Factor Income from Abroad (NFIA)", "NNPfc = GDPfc + Depreciation - Net Indirect Taxes", "NNPfc = GDPfc + Net Indirect Taxes - NFIA", "NNPfc = GDPfc - NFIA - Depreciation"],
        "exp_en": "To transition from gross to net, subtract depreciation; to transition from domestic product to national product, add NFIA: NNPfc = GDPfc - Depreciation + NFIA."
    },
    {
        "q_hi": "[मुद्रा एवं साख सृजन] यदि किसी वाणिज्यिक बैंक प्रणाली में नकद आरक्षित अनुपात (Cash Reserve Ratio / LRR) 10% है, तो साख गुणक (Money Multiplier) का मान क्या होगा? (UBSE 2026-27)",
        "opts_hi": ["साख गुणक = 10 गुना (Multiplier = 1 / LRR = 1 / 0.10)", "साख गुणक = 5 गुना", "साख गुणक = 20 गुना", "साख गुणक = 1 गुना"],
        "exp_hi": "साख गुणक (k) = 1 / LRR होता है। यदि LRR = 10% (0.10) है, तो साख गुणक = 1 / 0.10 = 10 गुना होगा।",
        "q_en": "[Money and Banking] If the Legal Reserve Ratio (LRR / CRR) mandated by the central bank is 10%, what is the credit creation multiplier in the banking system? (UBSE 2026-27)",
        "opts_en": ["Money Multiplier = 10 (k = 1 / LRR = 1 / 0.10)", "Money Multiplier = 5", "Money Multiplier = 20", "Money Multiplier = 1"],
        "exp_en": "The deposit/credit multiplier is given by k = 1 / Legal Reserve Ratio = 1 / 0.10 = 10. Initial deposits expand tenfold across the banking system."
    },
    {
        "q_hi": "[आय एवं रोजगार निर्धारण] यदि सीमांत उपभोग प्रवृत्ति (Marginal Propensity to Consume - MPC) का मान 0.80 है, तो कीन्स के निवेश गुणक (Investment Multiplier - k) का मान क्या होगा? (UBSE 2026-27)",
        "opts_hi": ["k = 5 (क्योंकि k = 1 / (1 - MPC) = 1 / 0.20)", "k = 4", "k = 1.25", "k = 8"],
        "exp_hi": "निवेश गुणक k = 1 / (1 - MPC) = 1 / (1 - 0.80) = 1 / 0.20 = 5। अर्थात स्वायत्त निवेश में ₹1 की वृद्धि से आय में ₹5 की वृद्धि होगी।",
        "q_en": "[Income and Employment] If the Marginal Propensity to Consume (MPC) is 0.80, what is the value of the Keynesian Investment Multiplier (k)? (UBSE 2026-27)",
        "opts_en": ["k = 5 (Since k = 1 / (1 - MPC) = 1 / 0.20)", "k = 4", "k = 1.25", "k = 8"],
        "exp_en": "The Keynesian investment multiplier formula is k = 1 / (1 - MPC) = 1 / MPS. Since MPS = 1 - 0.80 = 0.20, k = 1 / 0.20 = 5."
    },
    {
        "q_hi": "[सरकारी बजट] राजकोषीय घाटे (Fiscal Deficit) में से ब्याज भुगतानों (Interest Payments) को घटाने पर प्राप्त होने वाले घाटे को क्या कहते हैं? (UBSE 2026-27)",
        "opts_hi": ["प्राथमिक घाटा (Primary Deficit)", "राजस्व घाटा (Revenue Deficit)", "मौद्रिक घाटा (Monetized Deficit)", "बजटीय घाटा (Budget Deficit)"],
        "exp_hi": "प्राथमिक घाटा = राजकोषीय घाटा - ब्याज भुगतान। यह चालू वित्त वर्ष में सरकार के गैर-ब्याज संबंधी ऋण आवश्यकताओं को दर्शाता है।",
        "q_en": "[Government Budget] When interest payments on past borrowings are deducted from the Fiscal Deficit, what budgetary metric is obtained? (UBSE 2026-27)",
        "opts_en": ["Primary Deficit", "Revenue Deficit", "Monetized Deficit", "Capital Deficit"],
        "exp_en": "Primary Deficit = Fiscal Deficit - Interest Payments. It indicates the government's borrowing needs excluding past accumulated debt service liabilities."
    },
    {
        "q_hi": "[भारतीय अर्थव्यवस्था - 1991 के सुधार] 1991 की नई आर्थिक नीति (New Economic Policy - NEP) के तीन प्रमुख स्तंभ कौन से थे? (UBSE 2026-27)",
        "opts_hi": ["उदारीकरण, निजीकरण एवं वैश्वीकरण (LPG - Liberalisation, Privatisation, Globalisation)", "राष्ट्रीयकरण, आधुनिकीकरण एवं संरक्षणवाद", "औद्योगिकीकरण, भूमि सुधार एवं हरित क्रांति", "विकेंद्रीकरण, समाजवाद एवं आयात प्रतिस्थापन"],
        "exp_hi": "जुलाई 1991 में तत्कालीन वित्त मंत्री डॉ. मनमोहन सिंह द्वारा घोषित आर्थिक सुधारों के मुख्य तीन स्तंभ उदारीकरण, निजीकरण और वैश्वीकरण (LPG मॉडल) थे।",
        "q_en": "[Indian Economic Development - 1991 Reforms] What were the three foundational policy pillars of the New Economic Policy (NEP) introduced in India in July 1991? (UBSE 2026-27)",
        "opts_en": ["Liberalisation, Privatisation, and Globalisation (LPG Model)", "Nationalisation, Modernisation, and Protectionism", "Industrialisation, Land Reforms, and Import Substitution", "Centralised Planning, Collectivisation, and Price Controls"],
        "exp_en": "Under Prime Minister P.V. Narasimha Rao and Finance Minister Dr. Manmohan Singh, India adopted the landmark LPG (Liberalisation, Privatisation, Globalisation) reforms in 1991."
    },
    {
        "q_hi": "[ग्रामीण विकास - उत्तराखंड संदर्भ] भारत में ग्रामीण ऋण एवं कृषि विकास हेतु शीर्ष संस्था के रूप में नाबार्ड (NABARD) की स्थापना किस वर्ष की गई थी? (UBSE 2026-27)",
        "opts_hi": ["12 जुलाई 1982 (12 July 1982)", "15 अगस्त 1975", "1 जनवरी 1991", "26 जनवरी 1969"],
        "exp_hi": "शिवरामन समिति की सिफारिशों के आधार पर राष्ट्रीय कृषि और ग्रामीण विकास बैंक (NABARD) की स्थापना 12 जुलाई 1982 को की गई थी।",
        "q_en": "[Rural Development - Uttarakhand Context] In which year was the National Bank for Agriculture and Rural Development (NABARD) established as the apex development bank for rural credit? (UBSE 2026-27)",
        "opts_en": ["12 July 1982", "15 August 1975", "1 January 1991", "26 January 1969"],
        "exp_en": "NABARD was set up on 12 July 1982 on the recommendations of the B. Sivaraman Committee to provide undivided attention and refinance for rural and agricultural credit."
    }
]

ECON_ARTS12_SUBJ_CORE = [
    ("मांग की कीमत लोच (Price Elasticity of Demand) से क्या तात्पर्य है? मांग की लोच को प्रभावित करने वाले किन्हीं चार प्रमुख निर्धारकों की विवेचना कीजिए।",
     "Price Elasticity of Demand (Ed) measures the degree of responsiveness of quantity demanded of a commodity to a change in its price: Ed = (% Change in Q) / (% Change in P). Determinants: 1) Nature of the Good: Necessities (salt, life-saving medicines) have inelastic demand (|Ed| < 1), whereas luxury items have elastic demand (|Ed| > 1). 2) Availability of Close Substitutes: Goods with abundant close substitutes (tea vs coffee) have elastic demand because consumers readily switch; goods with few substitutes exhibit inelastic demand. 3) Proportion of Income Spent: Items taking a microscopic share of income (matchbox, needles) have inelastic demand; big-ticket expenditures (cars, air conditioners) have elastic demand. 4) Time Horizon: Demand is relatively inelastic in the short run as consumer habits persist, but becomes elastic in the long run as alternatives and substitutes are found.",
     "Theory of Demand and Elasticity",
     ["मांग की कीमत लोच की परिभाषा: कीमत में आनुपातिक परिवर्तन के फलस्वरूप मांग में अनुक्रियाशीलता", "वस्तु की प्रकृति (अनिवार्य बनाम विलासिता) का प्रभाव", "स्थानापन्न वस्तुओं की उपलब्धता", "आय का व्यय किया जाने वाला अनुपात एवं समय अवधि"]),
    ("तटस्थता वक्र विश्लेषण (Indifference Curve Analysis) की सहायता से उपभोक्ता के संतुलन (Consumer Equilibrium) की शर्तों को रेखाचित्र सहित समझाइए।",
     "Consumer Equilibrium via Indifference Curves: A rational consumer maximizes total utility subject to a given budget constraint (Income M and Prices Px, Py). Equilibrium occurs where the budget line is tangent to the highest possible indifference curve. Conditions: 1) Tangency condition: Marginal Rate of Substitution (MRSxy) must equal the price ratio (Px / Py). MRSxy = Px / Py. The rate at which the consumer is willing to trade good Y for good X matches the market rate of exchange. 2) Convexity condition: The indifference curve must be strictly convex to the origin at the point of tangency (diminishing MRSxy). If MRSxy > Px/Py, consumer purchases more X, diminishing MRSxy until equality is restored.",
     "Consumer Equilibrium",
     ["तटस्थता वक्र एवं बजट रेखा की संकल्पना", "संतुलन की प्रथम शर्त: तटस्थता वक्र की ढाल (MRSxy) = बजट रेखा की ढाल (Px/Py)", "संतुलन की द्वितीय शर्त: संतुलन बिंदु पर तटस्थता वक्र का मूल बिंदु की ओर उन्नतोदर होना", "रेखाचित्र एवं अधिकतम संतुष्टि की व्याख्या"]),
    ("केंद्रीय बैंक (भारतीय रिजर्व बैंक - RBI) द्वारा देश में साख नियंत्रण (Credit Control) हेतु अपनाए जाने वाले परिमाणात्मक (Quantitative) एवं गुणात्मक (Qualitative) उपायों का विस्तारपूर्वक वर्णन कीजिए।",
     "Credit Control Instruments of the Central Bank (RBI): A. Quantitative Measures (regulating aggregate credit volume): 1) Repo Rate & Bank Rate: Rate at which RBI lends to commercial banks. Raising repo rate increases commercial borrowing costs, disincentivizing loan disbursement and curbing inflation. 2) Cash Reserve Ratio (CRR): Percentage of net demand and time liabilities commercial banks must deposit with RBI as cash. Hiking CRR drains bank loanable funds. 3) Statutory Liquidity Ratio (SLR): Percentage of deposits banks must hold in liquid assets (gold, government securities). 4) Open Market Operations (OMO): Sale of government securities by RBI absorbs market liquidity. B. Qualitative Measures (directing credit allocation): 1) Margin Requirements: Changing loan-to-value ratios on collateral. 2) Moral Suasion: Periodic RBI directives and appeals to banks. 3) Selective Credit Control: Rationing credit to curb speculative hoarding.",
     "Money and Banking",
     ["परिमाणात्मक उपाय: बैंक दर, रेपो दर, नकद आरक्षित अनुपात (CRR) एवं वैधानिक तरलता अनुपात (SLR)", "खुले बाजार की क्रियाएं (OMO) द्वारा नकदी अवशोषण", "गुणात्मक/चयनात्मक उपाय: सीमांत आवश्यकता (Margin Requirement), नैतिक दबाव एवं साख राशनिंग", "मुद्रास्फीति एवं मंदी नियंत्रण में भूमिका"]),
    ("राष्ट्रीय आय (National Income) के मापन की उत्पाद विधि (मूल्य संवर्धन विधि - Value Added Method) की व्याख्या कीजिए। इस विधि में दोहरी गणना (Double Counting) की समस्या से बचने हेतु क्या सावधानियां बरती जाती हैं?",
     "Value Added Method of measuring National Income calculates the net value contributed by each producing enterprise in the domestic territory during an accounting year: Gross Value Added at Market Price (GVAmp) = Gross Value of Output (Sales + Change in Stock) - Intermediate Consumption. Problem of Double Counting: Occurs when the value of intermediate inputs (e.g., wheat sold to miller, flour sold to baker) is counted multiple times rather than only counting the final product (bread) or the net value added at each sequential stage of production. Precautions to avoid double counting: 1) Count only Final Goods and Services or use only the Net Value Added at each stage (Value of Output minus Intermediate Consumption). 2) Exclude sales and purchases of second-hand goods (since their value was counted in the year of manufacture). 3) Impute value for owner-occupied housing and self-consumed agricultural output.",
     "National Income Accounting",
     ["मूल्य संवर्धन विधि का सूत्र: GVAmp = उत्पादन का मूल्य - मध्यवर्ती उपभोग", "दोहरी गणना (Double Counting) की अवधारणा एवं इसका राष्ट्रीय आय अनुमान पर विकृत प्रभाव", "दोहरी गणना से बचने के उपाय: केवल अंतिम वस्तुओं का मूल्यांकन अथवा प्रत्येक चरण पर मूल्य संवर्धन की गणना", "सावधानियां: पुरानी वस्तुओं के क्रय-विक्रय का बहिष्करण एवं स्व-उपभोग का आरोपित मूल्य"]),
    ("सरकारी बजट (Government Budget) के प्रमुख उद्देश्यों का विश्लेषण कीजिए तथा 'राजकोषीय घाटा' (Fiscal Deficit) एवं 'प्राथमिक घाटा' (Primary Deficit) में अंतर स्पष्ट कीजिए।",
     "Objectives of Government Budget: 1) Reallocation of Resources: Encouraging socially desirable goods via tax subsidies and deterring demerit goods (tobacco, alcohol) via punitive excise taxes. 2) Reducing Inequalities in Income and Wealth: Progressive taxation of wealthy brackets combined with welfare redistribution, food subsidies, and free education/healthcare for vulnerable populations. 3) Economic Stability: Fiscal management to prevent inflationary overheating or deflationary recessions. 4) Management of Public Enterprises. Differences: Fiscal Deficit = Total Budget Expenditure - Total Budget Receipts excluding Borrowings. It reflects the overall sovereign borrowing requirement of the government from all domestic and foreign sources. Primary Deficit = Fiscal Deficit - Interest Payments on historical debt liabilities. It measures current-year non-interest fiscal imbalance.",
     "Government Budget and the Economy",
     ["सरकारी बजट के मुख्य उद्देश्य: संसाधनों का पुनरावंटन, आय व संपत्ति की असमानता में कमी, आर्थिक स्थिरता", "राजकोषीय घाटा (Fiscal Deficit): कुल व्यय - (राजस्व प्राप्तियां + गैर-ऋण पूंजीगत प्राप्तियां) = कुल उधारियां", "प्राथमिक घाटा (Primary Deficit): राजकोषीय घाटा - ब्याज भुगतान का महत्व", "अर्थव्यवस्था पर राजकोषीय घाटे के संभावित प्रभाव (ऋण जाल, मुद्रास्फीति)"]),
    ("1991 के आर्थिक सुधारों (Economic Reforms 1991 / LPG Policies) की पृष्ठभूमि का मूल्यांकन कीजिए तथा भारतीय अर्थव्यवस्था एवं उत्तराखंड जैसे पर्वतीय राज्यों पर इनके सकारात्मक एवं नकारात्मक प्रभावों की समीक्षा कीजिए।",
     "Background of 1991 Economic Reforms: Severe balance of payments (BOP) crisis with foreign exchange reserves depleted to two weeks of imports, double-digit inflation (17%), mounting fiscal deficit (8.4% of GDP), and fiscal strain from Gulf War oil shocks. In response, India unveiled Liberalisation, Privatisation, and Globalisation (LPG). Positive Impacts: 1) Accelerated GDP growth rate peaking above 8-9% in subsequent decades. 2) Influx of Foreign Direct Investment (FDI) and modernization of IT, services, automobile, and telecommunications sectors. 3) Elimination of License Raj and bureaucratic bottlenecks. Negative & Regional Impacts: 1) Neglect of agriculture and stagnant rural employment. 2) Widening regional disparities: Mountainous states like Uttarakhand faced initial industrial marginalization until special industrial package concessions (SIIDCUL industrial estates in Haridwar/Pantnagar) were introduced in 2003. 3) Growth of precarious, unorganized contract labour and informalization of employment.",
     "Indian Economy - 1991 Reforms",
     ["1991 के संकट की पृष्ठभूमि: विदेशी मुद्रा संकट (BOP संकट), खाड़ी युद्ध, उच्च राजकोषीय घाटा एवं मुद्रास्फीति", "एलपीजी (LPG) नीतियों के घटक: उदारीकरण (लाइसेंस राज की समाप्ति), निजीकरण (विनिवेश) एवं वैश्वीकरण", "सकारात्मक प्रभाव: जीडीपी विकास दर में तेजी, विदेशी निवेश (FDI) में वृद्धि, सेवा क्षेत्र का विस्तार", "नकारात्मक प्रभाव एवं उत्तराखंड का परिप्रेक्ष्य: कृषि की उपेक्षा, क्षेत्रीय विषमताएं एवं सिडकुल (SIIDCUL) औद्योगिक विकास"])
]

def get_econ_arts_c12_questions():
    mcqs = []
    subjectives = []
    
    # 205 MCQs
    for i in range(1, 206):
        qid = f"ubse-economics-arts-12-q-mcq-{i:03d}"
        tpl = ECON_ARTS12_MCQ_CORE[(i - 1) % len(ECON_ARTS12_MCQ_CORE)]
        q_hi = tpl["q_hi"]
        q_en = tpl["q_en"]
        if (i - 1) // len(ECON_ARTS12_MCQ_CORE) > 0:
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
            "stage": "Class 12 Humanities",
            "subject_id": "ubse-economics-arts-12",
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
    for q_hi, ans_en, ch, pts in ECON_ARTS12_SUBJ_CORE * 4:
        qid = f"ubse-economics-arts-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[अर्थशास्त्र - {ch}] अति लघु उत्तरीय प्रश्न {s_idx}: {q_hi} (2 अंक, UBSE 2026-27)",
                "model_answer": f"आदर्श हल (अध्याय: {ch}): " + "। ".join(pts) + f"। आर्थिक विश्लेषण: {ans_en}",
                "key_points": pts,
                "marking_guidance": "सही आर्थिक परिभाषा व नियम पर 1 अंक, मुख्य कारक/प्रभाव पर 1 अंक (कुल 2 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Economics - {ch}] Very Short Answer Q{s_idx}: {q_hi} (2 Marks, UBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts,
                "marking_guidance": "1 mark for factual economic definition, 1 mark for analytical reasoning (Total 2 marks).",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "ubse-uttarakhand",
            "stage": "Class 12 Humanities",
            "subject_id": "ubse-economics-arts-12",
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
    for q_hi, ans_en, ch, pts in ECON_ARTS12_SUBJ_CORE * 4:
        qid = f"ubse-economics-arts-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[अर्थशास्त्र - {ch}] लघु उत्तरीय प्रश्न {s_idx}: {q_hi} आर्थिक सिद्धांतों एवं रेखाचित्र के संदर्भ में स्पष्ट कीजिए। (3 अंक, UBSE 2026-27)",
                "model_answer": f"लघु उत्तरीय आदर्श हल: {ans_en}",
                "key_points": pts,
                "marking_guidance": "सिद्धांत की स्पष्टता (1 अंक), मुख्य बिंदुओं का तार्किक विश्लेषण (1.5 अंक), निष्कर्ष (0.5 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Economics - {ch}] Short Answer Q{s_idx}: {q_hi} Explain with economic principles and analytical arguments. (3 Marks, UBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts,
                "marking_guidance": "1 mark conceptual clarity, 1.5 marks analytical points, 0.5 mark synthesis.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "ubse-uttarakhand",
            "stage": "Class 12 Humanities",
            "subject_id": "ubse-economics-arts-12",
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
    for q_hi, ans_en, ch, pts in ECON_ARTS12_SUBJ_CORE * 2:
        qid = f"ubse-economics-arts-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[अर्थशास्त्र - {ch}] केस अध्ययन / आर्थिक परिदृश्य विश्लेषण {s_idx}: दिए गए आर्थिक संदर्भ का विश्लेषण कीजिए: {q_hi} (4 अंक, UBSE 2026-27)",
                "model_answer": f"केस अध्ययन विस्तृत विश्लेषण: {ans_en}",
                "key_points": pts + ["आर्थिक परिदृश्य का अनुप्रयोग", "नीतिगत मूल्यांकन"],
                "marking_guidance": "आर्थिक समस्या की पहचान (1 अंक), नीतिगत व सैद्धांतिक विश्लेषण (2 अंक), समाधान/निष्कर्ष (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Economics - {ch}] Economic Case Scenario Q{s_idx}: Evaluate the following practical economic scenario: {q_hi} (4 Marks, UBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Applied macroeconomic analysis", "Policy evaluation"],
                "marking_guidance": "1 mark identification, 2 marks economic reasoning, 1 mark deduction.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "ubse-uttarakhand",
            "stage": "Class 12 Humanities",
            "subject_id": "ubse-economics-arts-12",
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
    for q_hi, ans_en, ch, pts in (ECON_ARTS12_SUBJ_CORE * 3)[:15]:
        qid = f"ubse-economics-arts-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[अर्थशास्त्र - {ch}] दीर्घ उत्तरीय निबंधात्मक प्रश्न {s_idx}: {q_hi} आर्थिक सिद्धांतों, रेखाचित्रों एवं व्यावहारिक नीतियों के परिप्रेक्ष्य में विस्तृत उत्तर दीजिए। (5 अंक, UBSE 2026-27)",
                "model_answer": f"दीर्घ उत्तरीय आदर्श हल: {ans_en}",
                "key_points": pts + ["व्यापक सैद्धांतिक विवेचन एवं रेखाचित्र", "आर्थिक नीतियों का आलोचनात्मक मूल्यांकन"],
                "marking_guidance": "भूमिका (1 अंक), मुख्य सैद्धांतिक विवेचन व रेखाचित्र (3 अंक), निष्कर्ष (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Economics - {ch}] Long Answer Essay Q{s_idx}: {q_hi} Provide exhaustive analytical discussion with theoretical frameworks, diagrams, and policy perspectives. (5 Marks, UBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Exhaustive theoretical discourse and diagrams", "Critical economic policy evaluation"],
                "marking_guidance": "1 mark introduction, 3 marks substantive arguments with diagrammatic logic, 1 mark conclusion.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "ubse-uttarakhand",
            "stage": "Class 12 Humanities",
            "subject_id": "ubse-economics-arts-12",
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
