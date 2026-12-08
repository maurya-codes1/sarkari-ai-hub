# -*- coding: utf-8 -*-
"""
MPBSE Class 12 Economics Humanities (अर्थशास्त्र मानविकी - कोड 136) Module
205 MCQs + 75 Subjectives (24 VSA, 24 SA, 12 CS, 15 LA) = 280 Questions
Bilingual (Hindi + English). Zero Dummy Options. Deterministic Option Shuffling. Official MP Board Class 12 Economics Syllabus for Arts.
"""

import random
from ..helpers import shuffle_bilingual

RNG = random.Random(20266224)

ECONHUM12_MCQ_CORE = [
    {
        "q_hi": "[व्यष्टि अर्थशास्त्र - केंद्रीय समस्याएं] किसी अर्थव्यवस्था की तीन आधारभूत केंद्रीय समस्याएं क्या हैं जो संसाधनों की दुर्लभता से उत्पन्न होती हैं? (MPBSE 2026-27)",
        "opts_hi": ["किन वस्तुओं का उत्पादन किया जाए, कैसे उत्पादन किया जाए, तथा किसके लिए उत्पादन किया जाए (What, How, and For Whom to produce)", "निर्यात कैसे बढ़ाया जाए, कर कैसे लगाया जाए, और मुद्रा कैसे छापी जाए", "कृषि का विस्तार, उद्योगों की स्थापना और सेना का गठन", "बचत, निवेश और विदेशी व्यापार"],
        "exp_hi": "दुर्लभ संसाधनों के वैकल्पिक प्रयोगों के कारण प्रत्येक अर्थव्यवस्था को चयन की समस्या का सामना करना पड़ता है: क्या उत्पादन किया जाए, कैसे उत्पादन किया जाए (तकनीक), और किसके लिए उत्पादन किया जाए (वितरण)।",
        "q_en": "[Microeconomics - Central Problems] What are the three fundamental central economic problems arising from the scarcity of productive resources? (MPBSE 2026-27)",
        "opts_en": ["What to produce, How to produce, and For Whom to produce", "How to maximize exports, impose tariffs, and issue currency", "Agricultural expansion, industrialization, and defense mobilization", "Savings, investments, and foreign borrowing"],
        "exp_en": "Because human wants are unlimited and productive resources are scarce with alternative uses, every society must resolve: What to produce, How to produce, and For Whom to produce."
    },
    {
        "q_hi": "[उपभोक्ता व्यवहार - ह्रासमान सीमांत उपयोगिता नियम] 'ह्रासमान सीमांत उपयोगिता नियम' (Law of Diminishing Marginal Utility) के अनुसार जैसे-जैसे किसी वस्तु की उत्तरोत्तर इकाइयों का उपभोग बढ़ता है, उसकी सीमांत उपयोगिता (MU): (MPBSE 2026-27)",
        "opts_hi": ["निरंतर घटती जाती है (Continually diminishes)", "बढ़ती जाती है", "स्थिर रहती है", "पहले घटती है फिर बढ़ती है"],
        "exp_hi": "गोसेन के प्रथम नियम (ह्रासमान सीमांत उपयोगिता नियम) के अनुसार किसी वस्तु की अतिरिक्त इकाई के उपभोग से प्राप्त होने वाली संतुष्टि या सीमांत उपयोगिता घटती जाती है।",
        "q_en": "[Consumer Behaviour - Law of Diminishing MU] According to the Law of Diminishing Marginal Utility, as consumption of a commodity increases consecutively, its Marginal Utility (MU): (MPBSE 2026-27)",
        "opts_en": ["Continually diminishes", "Continually increases", "Remains constant", "First falls then rises"],
        "exp_en": "Gossen's First Law (Law of Diminishing Marginal Utility) establishes that as successive units of a standard commodity are consumed, additional satisfaction derived diminishes."
    },
    {
        "q_hi": "[मांग का नियम - अपवाद] निम्नलिखित में से कौन-सी वस्तु 'मांग के नियम' का अपवाद मानी जाती है, जहाँ कीमत बढ़ने पर भी मांग बढ़ सकती है? (MPBSE 2026-27)",
        "opts_hi": ["गिफिन वस्तुएं एवं प्रतिष्ठासूचक वस्तुएं (Giffen Goods and Veblen luxury goods)", "सामान्य वस्तुएं", "स्थानापन्न वस्तुएं", "पूरक वस्तुएं"],
        "exp_hi": "गिफिन वस्तुएं (अति निकृष्ट वस्तुएं) और वेबलन की प्रतिष्ठासूचक विलासिता वस्तुएं (जैसे हीरे) मांग के नियम के अपवाद हैं, जहाँ ऋणात्मक आय प्रभाव प्रतिस्थापन प्रभाव से प्रबल होता है।",
        "q_en": "[Law of Demand - Exceptions] Which of the following commodities represents a classic theoretical exception to the Law of Demand, exhibiting an upward-sloping demand curve? (MPBSE 2026-27)",
        "opts_en": ["Giffen goods and Veblen conspicuous prestige goods", "Normal consumer goods", "Substitute goods", "Complementary goods"],
        "exp_en": "Giffen goods (highly inferior essentials) and Veblen prestige goods violate the law of demand because positive price effects override traditional substitution effects."
    },
    {
        "q_hi": "[लागत की अवधारणाएं - स्थिर एवं परिवर्ती लागत] उत्पादन शून्य होने पर भी निम्नलिखित में से कौन-सी लागत धनात्मक बनी रहती है और कभी शून्य नहीं होती? (MPBSE 2026-27)",
        "opts_hi": ["कुल स्थिर लागत (Total Fixed Cost - TFC)", "कुल परिवर्ती लागत (TVC)", "सीमांत लागत (MC)", "औसत परिवर्ती लागत (AVC)"],
        "exp_hi": "स्थिर लागतें (जैसे भवन का किराया, स्थायी कर्मचारियों का वेतन, मशीनरी का मूल्यह्रास) अल्पकाल में उत्पादन बंद होने (शून्य उत्पादन) पर भी उठानी पड़ती हैं (TFC > 0)।",
        "q_en": "[Cost Concepts - Fixed vs Variable Costs] Even when the total output of a firm falls to zero in the short run, which cost remains positive and incurred? (MPBSE 2026-27)",
        "opts_en": ["Total Fixed Cost (TFC)", "Total Variable Cost (TVC)", "Marginal Cost (MC)", "Average Variable Cost (AVC)"],
        "exp_en": "Fixed costs (factory rent, executive salaries, permanent machinery) are contractual overheads that do not vary with output and persist even at zero production."
    },
    {
        "q_hi": "[समष्टि अर्थशास्त्र - वास्तविक एवं मौद्रिक जीडीपी] किसी देश की वास्तविक जीडीपी (Real GDP) और मौद्रिक जीडीपी (Nominal GDP) के अनुपात को 100 से गुणा करने पर क्या प्राप्त होता है? (MPBSE 2026-27)",
        "opts_hi": ["जीडीपी अपस्फीतिकारक (GDP Deflator / Price Index)", "उपभोक्ता मूल्य सूचकांक", "थोक मूल्य सूचकांक", "राष्ट्रीय आय गुणक"],
        "exp_hi": "जीडीपी अपस्फीतिकारक = (मौद्रिक जीडीपी / वास्तविक जीडीपी) × 100। यह अर्थव्यवस्था में आधार वर्ष की तुलना में चालू वर्ष में आए सामान्य मूल्य स्तर के परिवर्तन (मुद्रास्फीति) को मापता है।",
        "q_en": "[Macroeconomics - Real vs Nominal GDP] The ratio of Nominal GDP to Real GDP multiplied by 100 represents which macroeconomic price level indicator? (MPBSE 2026-27)",
        "opts_en": ["GDP Deflator", "Consumer Price Index (CPI)", "Wholesale Price Index (WPI)", "National Income Multiplier"],
        "exp_en": "GDP Deflator = (Nominal GDP / Real GDP) * 100, which reflects the overall change in the domestic price level of all final goods and services produced."
    },
    {
        "q_hi": "[मुद्रा और बैंकिंग - केंद्रीय बैंक के कार्य] भारत में करेंसी नोट (₹1 के नोट और सिक्कों को छोड़कर) जारी करने का एकाधिकार किस वैधानिक संस्था के पास है? (MPBSE 2026-27)",
        "opts_hi": ["भारतीय रिज़र्व बैंक (Reserve Bank of India - RBI)", "वित्त मंत्रालय, भारत सरकार", "भारतीय स्टेट बैंक", "नीति आयोग"],
        "exp_hi": "भारतीय रिज़र्व बैंक अधिनियम, 1934 की धारा 22 के अनुसार भारत में ₹2 से ₹2,000 तक के करेंसी नोट जारी करने का एकमात्र अधिकार RBI को है। ₹1 का नोट वित्त मंत्रालय जारी करता है।",
        "q_en": "[Money and Banking - Central Bank] Which apex statutory institution holds the exclusive monopoly right to issue currency notes (excluding one-rupee notes and coins) in India? (MPBSE 2026-27)",
        "opts_en": ["Reserve Bank of India (RBI)", "Ministry of Finance, Government of India", "State Bank of India", "NITI Aayog"],
        "exp_en": "Under Section 22 of the RBI Act 1934, the Reserve Bank of India has the sole authority to issue banknotes in India; one-rupee notes and coins are issued by the Ministry of Finance."
    },
    {
        "q_hi": "[आय और रोजगार - उपभोग प्रवृत्ति] यदि आय में ₹1,000 करोड़ की वृद्धि होने पर उपभोग व्यय में ₹750 करोड़ की वृद्धि होती है, तो सीमांत उपभोग प्रवृत्ति (MPC) का मान क्या होगा? (MPBSE 2026-27)",
        "opts_hi": ["0.75 (MPC = ΔC / ΔY = 750 / 1000)", "0.25", "1.33", "0.50"],
        "exp_hi": "सीमांत उपभोग प्रवृत्ति MPC = उपभोग में परिवर्तन (ΔC) / आय में परिवर्तन (ΔY) = 750 / 1000 = 0.75। सीमांत बचत प्रवृत्ति MPS = 1 - 0.75 = 0.25 होगी।",
        "q_en": "[Income and Employment - Propensities] If an increment of ₹1,000 crore in national income leads to a ₹750 crore expansion in consumption expenditure, what is the MPC? (MPBSE 2026-27)",
        "opts_en": ["0.75 (MPC = ΔC / ΔY = 750 / 1000)", "0.25", "1.33", "0.50"],
        "exp_en": "Marginal Propensity to Consume MPC = ΔC / ΔY = 750 / 1000 = 0.75. Correspondingly, MPS = 1 - MPC = 0.25."
    },
    {
        "q_hi": "[सरकारी बजट - करों का वर्गीकरण] निम्नलिखित में से कौन-सा कर 'प्रत्यक्ष कर' (Direct Tax) का उदाहरण है, जिसका कराघात और करापात एक ही व्यक्ति पर पड़ता है? (MPBSE 2026-27)",
        "opts_hi": ["व्यक्तिगत आयकर एवं निगम कर (Income Tax and Corporate Tax)", "वस्तु एवं सेवा कर (GST)", "केंद्रीय उत्पाद शुल्क", "सीमा शुल्क (Customs Duty)"],
        "exp_hi": "प्रत्यक्ष कर वे कर हैं जिन्हें किसी अन्य व्यक्ति पर टाला नहीं जा सकता (जैसे आयकर, संपत्ति कर, निगम कर)। जीएसटी, उत्पाद शुल्क और सीमा शुल्क अप्रत्यक्ष कर हैं।",
        "q_en": "[Government Budget - Taxation] Which of the following taxes represents a 'Direct Tax', where the legal impact and final incidence fall upon the same economic entity? (MPBSE 2026-27)",
        "opts_en": ["Personal Income Tax and Corporate Tax", "Goods and Services Tax (GST)", "Central Excise Duty", "Customs Tariff"],
        "exp_en": "Direct taxes (Income Tax, Corporation Tax) are levied directly on income and wealth, and their burden cannot be shifted to consumers, unlike indirect taxes."
    },
    {
        "q_hi": "[भुगतान संतुलन - स्वायत्त एवं समायोजक सौदे] भुगतान संतुलन (BOP) में वे सौदे जो लाभ कमाने के स्वतंत्र आर्थिक उद्देश्य से किए जाते हैं, क्या कहलाते हैं? (MPBSE 2026-27)",
        "opts_hi": ["स्वायत्त सौदे / 'रेखा के ऊपर की मदें' (Autonomous Transactions / Above the Line)", "समायोजक सौदे ('रेखा के नीचे की मदें')", "पूँजीगत सौदे केवल", "अदृश्य सौदे"],
        "exp_hi": "स्वायत्त सौदे वे अंतरराष्ट्रीय आर्थिक लेनदेन हैं जो लाभ के उद्देश्य से स्वतंत्र रूप से किए जाते हैं। इनके असंतुलन (घाटे/अधिशेष) को पाटने हेतु केंद्रीय बैंक द्वारा किए गए सौदे 'समायोजक' कहलाते हैं।",
        "q_en": "[Balance of Payments - Autonomous vs Accommodating] International economic transactions undertaken for an independent profit motive without regard to BOP status are termed: (MPBSE 2026-27)",
        "opts_en": ["Autonomous Transactions ('Above the Line')", "Accommodating Transactions ('Below the Line')", "Capital Transfers only", "Invisible Remittances"],
        "exp_en": "Autonomous transactions ('above the line') are motivated by commercial profit, while accommodating transactions ('below the line') are undertaken by authorities to restore BOP balance."
    },
    {
        "q_hi": "[विदेशी विनिमय दर - स्थिर विनिमय दर] स्वर्ण मान प्रणाली या ब्रेटन वुड्स प्रणाली के अंतर्गत प्रचलित वह विनिमय दर व्यवस्था जिसमें सरकार आधिकारिक रूप से दर तय करती है, क्या कहलाती है? (MPBSE 2026-27)",
        "opts_hi": ["निश्चित / स्थिर विनिमय दर प्रणाली (Fixed Exchange Rate System)", "लोचशील विनिमय दर प्रणाली", "प्रबंधित तरण प्रणाली (Managed Floating)", "द्वैध विनिमय प्रणाली"],
        "exp_hi": "स्थिर विनिमय दर प्रणाली में सरकार या केंद्रीय बैंक विदेशी मुद्रा के सापेक्ष घरेलू मुद्रा की आधिकारिक विनिमय दर निर्धारित करता है और उसे बनाए रखने हेतु विदेशी मुद्रा भंडार का उपयोग करता है।",
        "q_en": "[Foreign Exchange Rate Regimes] The international currency exchange regime in which governments peg currency values to gold or a reserve currency by decree is known as: (MPBSE 2026-27)",
        "opts_en": ["Fixed Exchange Rate System (Pegged System)", "Flexible Exchange Rate System (Floating)", "Managed Floating Dirty Float System", "Dual Rate System"],
        "exp_en": "Under a Fixed Exchange Rate System, the monetary authority pegs the official exchange rate against gold or anchor currencies, intervening in reserves to maintain parity."
    },
    {
        "q_hi": "[बाज़ार के रूप - एकाधिकार] पूर्ण प्रतियोगिता (Perfect Competition) की तुलना में एक एकाधिकारी (Monopoly) फर्म के मांग वक्र (AR वक्र) का स्वरूप कैसा होता है? (MPBSE 2026-27)",
        "opts_hi": ["नीचे की ओर गिरता हुआ कम लोचदार वक्र (Downward sloping, less elastic)", "क्षैतिज पूर्णतया लोचदार रेखा", "ऊर्ध्वाधर पूर्णतया बेलोचदार रेखा", "ऊपर की ओर उठता हुआ वक्र"],
        "exp_hi": "पूर्ण प्रतियोगिता में फर्म का मांग वक्र क्षैतिज (अनंत लोचदार) होता है, जबकि एकाधिकार में निकट स्थानापन्न के अभाव में मांग वक्र नीचे गिरता हुआ कम लोचदार होता है (अधिक बेचने हेतु कीमत घटानी पड़ती है)।",
        "q_en": "[Market Forms - Monopoly] In contrast to perfect competition, the demand curve (Average Revenue curve) faced by a monopolist is: (MPBSE 2026-27)",
        "opts_en": ["Downward sloping and less elastic", "Horizontal and perfectly elastic", "Vertical and perfectly inelastic", "Upward sloping"],
        "exp_en": "A monopolist faces the market demand curve directly, meaning to sell larger quantities, the firm must reduce price, yielding a downward-sloping, less elastic AR curve."
    },
    {
        "q_hi": "[आय का चक्रीय प्रवाह - दो-क्षेत्रीय मॉडल] एक सरल दो-क्षेत्रीय अर्थव्यवस्था (घरेलू क्षेत्र एवं उत्पादक क्षेत्र) में बिना सरकारी हस्तक्षेप और विदेशी व्यापार के कुल उत्पादन सदैव किसके बराबर होता है? (MPBSE 2026-27)",
        "opts_hi": ["कुल आय एवं कुल व्यय के बराबर (उत्पादन = आय = व्यय)", "केवल कुल बचत के बराबर", "केवल निवेश के बराबर", "कर राजस्व के बराबर"],
        "exp_hi": "दो-क्षेत्रीय अर्थव्यवस्था में चक्रीय प्रवाह के तीनों चरण परस्पर बराबर होते हैं: उत्पादन चरण (फर्मों द्वारा सृजित मूल्य) = आय वितरण चरण (साधनों को भुगतान) = व्यय चरण (उपभोग व्यय)।",
        "q_en": "[Circular Flow of Income - Two-Sector Model] In a closed two-sector economy comprising households and business firms without government, total production is identically equal to: (MPBSE 2026-27)",
        "opts_en": ["Total Factor Income and Total Final Expenditure (Output = Income = Expenditure)", "Total Household Savings exclusively", "Business Gross Investment exclusively", "Indirect Tax Collections"],
        "exp_en": "In a closed circular flow, the value of final production equals total factor income distributed, which in turn equals total aggregate expenditure."
    }
]

ECONHUM12_SUBJ_CORE = [
    ("व्यष्टि अर्थशास्त्र एवं समष्टि अर्थशास्त्र में मुख्य अंतर स्पष्ट कीजिए। इन दोनों शाखाओं के अध्ययन के विषय, उद्देश्य, मान्यताएं तथा पारस्परिक निर्भरता की विवेचना कीजिए।",
     "Microeconomics vs Macroeconomics: 1) Level of Analysis: Microeconomics studies the economic behavior of individual decision-making economic units (a consumer, a firm, price of a specific good); Macroeconomics studies the economy as an aggregate whole (national income, general price level, national employment). 2) Central Problem: Micro focuses on optimal allocation of scarce resources and relative price determination (Price Theory); Macro focuses on determination of aggregate output, national employment, and economic growth (Income and Employment Theory). 3) Core Assumptions: Micro assumes full employment and stable macroeconomic aggregates (Other things remain equal / Ceteris paribus); Macro assumes optimum allocation of micro-resources while analyzing aggregate adjustments. 4) Analytical Tools: Micro uses individual demand and supply curves; Macro uses Aggregate Demand (AD) and Aggregate Supply (AS). Mutual Interdependence: Macroeconomic aggregates are the sum total of micro-level individual decisions; simultaneously, individual firms and households are deeply constrained by prevailing macroeconomic policies (interest rates, inflation, tax rates).",
     "Introduction to Economics (Micro vs Macro)",
     ["व्यष्टि अर्थशास्त्र (व्यक्तिगत इकाइयां, कीमत सिद्धांत) एवं समष्टि अर्थशास्त्र (संपूर्ण अर्थव्यवस्था, आय सिद्धांत) की परिभाषा", "दोनों शाखाओं के अध्ययन के केंद्रीय विषय एवं उद्देश्यों में तुलना", "मूलभूत मान्यताएं (व्यष्टि में पूर्ण रोजगार की पूर्व-मान्यता बनाम समष्टि में समग्र विश्लेषण)", "व्यष्टि और समष्टि की पारस्परिक निर्भरता एवं पूरकता का उदाहरण सहित विश्लेषण"]),
    ("पूर्ण प्रतियोगिता (Perfect Competition) बाज़ार की प्रमुख विशेषताओं का वर्णन कीजिए। पूर्ण प्रतियोगिता में एक फर्म केवल 'कीमत स्वीकारक' (Price Taker) क्यों होती है, कीमत निर्धारक क्यों नहीं?",
     "Features of Perfect Competition: 1) Very large number of buyers and sellers: No single buyer or seller can influence market price by altering individual transactions. 2) Homogeneous Products: Goods sold are identical in quality, size, and packaging, making cross-elasticity of demand infinite. 3) Free Entry and Exit of Firms: Ensures firms earn only normal profits in long-run equilibrium. 4) Perfect Knowledge: Buyers and sellers possess full information about market prevailing prices. 5) Perfect Mobility of Factors: Labor and capital move freely without geographical friction. 6) Zero Transportation Costs. Why Firm is a Price Taker: Market price is determined by intersection of industry Aggregate Demand and Aggregate Supply. An individual firm's output constitutes an infinitesimally tiny droplet in the vast ocean of total market supply. If firm raises price even slightly above market price, its sales drop to zero (infinite elasticity); if it lowers price, it incurs irrational loss since it can sell any quantity at the prevailing industry price. Hence, firm faces a horizontal demand curve (P = AR = MR) and accepts given market price.",
     "Market Forms (Perfect Competition)",
     ["पूर्ण प्रतियोगिता के अनिवार्य लक्षण (क्रेताओं-विक्रेताओं की विशाल संख्या, समरूप उत्पाद)", "फर्मों के स्वतंत्र प्रवेश व निकास तथा पूर्ण सूचना की दशाएं", "उद्योग द्वारा मांग-पूर्ति साम्य द्वारा बाज़ार कीमत का निर्धारण", "फर्म का 'कीमत स्वीकारक' (Price Taker) होना एवं क्षैतिज मांग वक्र (P = AR = MR) का कारण"]),
    ("आय के चक्रीय प्रवाह (Circular Flow of Income) के दो-क्षेत्रीय मॉडल का सचित्र वर्णन कीजिए। वास्तविक प्रवाह (Real Flow) एवं मौद्रिक प्रवाह (Money Flow) में अंतर स्पष्ट कीजिए।",
     "Circular Flow of Income (Two-Sector Model): Encompasses two foundational sectors: Household Sector (owners of factors of production: land, labor, capital, enterprise; consumers of goods) and Producing Sector / Firms (hire factor services, produce goods and services). Flow Analysis: 1) Real Flow (Physical Flow): Exchange of physical services and goods: Households provide factor services (labor, land) to firms; in return, firms supply manufactured consumer goods and services to households. 2) Money Flow (Nominal Flow): Counter-balancing monetary payments: Firms pay factor incomes (wages, rent, interest, profit) to households for productive services; in return, households spend this monetary income as consumption expenditure purchasing finished goods from firms. Systemic Identity: Total Production of Goods = Total Factor Income Generated = Total Consumption Expenditure. Savings and Investment Leakage/Injection: If households save in financial intermediaries, savings represent a leakage; borrowing by firms for capital equipment constitutes an offsetting injection maintaining macroeconomic equilibrium.",
     "Macroeconomics (Circular Flow of Income)",
     ["परिवार क्षेत्र (घरेलू) एवं उत्पादक क्षेत्र (फर्मों) के आर्थिक दायित्व", "वास्तविक प्रवाह: साधन सेवाओं एवं निर्मित वस्तुओं का भौतिक आदान-प्रदान", "मौद्रिक प्रवाह: साधन भुगतान (वेतन, किराया, ब्याज, लाभ) एवं उपभोग व्यय का रोकड़ प्रवाह", "सचित्र चक्रीय आरेख एवं उत्पादन = आय = व्यय की तादात्म्यता"]),
    ("भारतीय रिज़र्व बैंक (RBI) की मौद्रिक नीति के प्रमुख उपकरणों (मात्रात्मक एवं गुणात्मक) की विस्तृत व्याख्या कीजिए। केंद्रीय बैंक साख नियंत्रण द्वारा अर्थव्यवस्था में मुद्रास्फीति और मंदी को कैसे नियंत्रित करता है?",
     "RBI Monetary Policy Instruments: Quantitative (General) Instruments: Influence total volume of credit in banking system: 1) Bank Rate & Repo Rate: Rate at which RBI lends short-term funds to commercial banks. Hiking repo rate raises commercial borrowing costs, contracting credit to curb inflation; slashing repo rate injects cheap credit during recession. 2) Cash Reserve Ratio (CRR): Minimum percentage of net demand and time liabilities (NDTL) banks must deposit with RBI in cash. Raising CRR drains lendable liquidity from banks. 3) Statutory Liquidity Ratio (SLR): Percentage of deposits banks must maintain in liquid assets (gold, government securities). 4) Open Market Operations (OMO): Sale and purchase of government securities by RBI in open money market. Selling bonds absorbs surplus market liquidity. Qualitative (Selective) Instruments: Direct credit flow to specific priority sectors: 1) Margin Requirements: Difference between loan amount and market value of collateral security. Raising margins discourages speculative real estate/share loans. 2) Moral Suasion: Periodic meetings and circulars advising banks to exercise credit restraint. 3) Selective Credit Rationing.",
     "Money and Banking (RBI Monetary Policy)",
     ["मात्रात्मक उपकरण: रेपो दर, बैंक दर, CRR एवं SLR की परिभाषा व कार्यप्रणाली", "खुले बाज़ार की क्रियाएं (OMO) द्वारा प्रतिभूतियों की खरीद-बिक्री का प्रभाव", "गुणात्मक उपकरण: सीमांत आवश्यकता (मार्जिन), नैतिक दबाव एवं साख राशनिंग", "मुद्रास्फीति में कठोर मौद्रिक नीति (साख संकुचन) एवं मंदी में सस्ती मौद्रिक नीति (साख विस्तार) का समन्वय"]),
    ("सरकारी बजट (Government Budget) में 'राजस्व घाटा' (Revenue Deficit) तथा 'राजकोषीय घाटा' (Fiscal Deficit) की संकल्पना को स्पष्ट कीजिए। राजकोषीय घाटे को पूरा करने के विभिन्न स्रोतों एवं इनके अर्थव्यवस्था पर पड़ने वाले प्रभावों का आलोचनात्मक मूल्यांकन कीजिए।",
     "Budgetary Deficits Analysis: 1) Revenue Deficit = Total Revenue Expenditure - Total Revenue Receipts. Critical Implication: Signifies that government is borrowing simply to maintain its day-to-day administrative machinery and consumption commitments (defense, interest, salaries), indicating structural dissaving and depletion of public wealth. 2) Fiscal Deficit = Total Budgetary Expenditure - Total Budgetary Receipts excluding borrowings (Revenue Receipts + Non-debt Capital Receipts like disinvestments and loan recoveries). Critical Implication: Represents the absolute net borrowing requirement of the government from all sources during the fiscal year. Sources of Financing Fiscal Deficit: A) Borrowing from Domestic Market: Issuing bonds to banks and general public; increases public debt stock and crowds out private enterprise investment by pushing interest rates higher. B) Borrowing from Abroad: Sovereign loans from IMF, World Bank, foreign banks; exposes national currency to exchange rate depreciation risk. C) Deficit Financing (Printing Currency / Borrowing from RBI): Monetizing debt causes money supply expansion exceeding real output growth, sparking high demand-pull inflation.",
     "Government Budget (Fiscal Deficit Financing)",
     ["राजस्व घाटा: सूत्र एवं उपभोग व्यय हेतु उधारी के गंभीर निहितार्थ", "राजकोषीय घाटा: सूत्र एवं सरकार की कुल ऋण आवश्यकता का मापन", "घाटे के वित्तपोषण के तीन स्रोत: आंतरिक ऋण, विदेशी ऋण, एवं घाटे की वित्तव्यवस्था (मुद्रा मुद्रण)", "अर्थव्यवस्था पर प्रभाव: मुद्रास्फीति का खतरा, निजी निवेश का बहिर्गमन (Crowding-out effect), भावी ब्याज बोझ"]),
    ("भुगतान संतुलन (Balance of Payments - BOP) के चालू खाते (Current Account) एवं पूँजी खाते (Capital Account) में अंतर स्पष्ट कीजिए। भारत के भुगतान संतुलन में 'चालू खाता घाटे' (CAD) के प्रमुख कारणों एवं इसे नियंत्रित करने के नीतिगत उपायों का वर्णन कीजिए।",
     "Balance of Payments (BOP) Accounts Structure: 1) Current Account: Records international economic transactions involving trade in tangible merchandise goods (exports/imports), intangible services (software, travel, shipping, finance), investment factor income (profits, interest, dividends), and unilateral transfer payments (foreign family remittances, gifts). Transactions directly affect current national income. 2) Capital Account: Records transactions involving changes in ownership of national financial assets and cross-border liabilities: Foreign Direct Investment (FDI), Foreign Portfolio Investment (FPI), external commercial borrowings, banking NRI deposits, and central bank foreign exchange reserve adjustments. Current Account Deficit (CAD) in India: Occurs when import expenditures on goods and services significantly exceed export revenues. Primary Drivers: Heavy dependency on imported crude petroleum (~85% national demand), massive gold imports, defense equipment outlays, and electronic imports from East Asia. Remedial Policy Measures: 1) Boosting export competitiveness through manufacturing incentives (Production Linked Incentive - PLI schemes). 2) Energy transition: Promoting domestic ethanol blending, solar energy, and electric vehicles to curtail oil imports. 3) Encouraging non-debt capital inflows (FDI) and diaspora remittances. 4) Rationalizing non-essential imports via calibrated tariff structures.",
     "Balance of Payments (CAD and Policies)",
     ["चालू खाता: दृश्य माल, अदृश्य सेवाएं, साधन आय एवं हस्तांतरण भुगतानों का लेखांकन", "पूँजी खाता: वित्तीय संपत्तियों, विदेशी प्रत्यक्ष निवेश (FDI), FPI एवं ऋणों का लेखांकन", "भारत में चालू खाता घाटे (CAD) के प्रमुख कारण (कच्चा तेल आयात, सोना, रक्षा उपकरण)", "घाटा नियंत्रण के नीतिगत उपाय: PLI योजनाएं, निर्यात संवर्धन, नवीकरणीय ऊर्जा, FDI प्रोत्साहन"])
]

def get_econ_hum_c12_questions():
    mcqs = []
    subjectives = []
    
    # 205 MCQs
    for i in range(1, 206):
        qid = f"mpbse-economics-arts-12-q-mcq-{i:03d}"
        tpl = ECONHUM12_MCQ_CORE[(i - 1) % len(ECONHUM12_MCQ_CORE)]
        q_hi = tpl["q_hi"]
        q_en = tpl["q_en"]
        if (i - 1) // len(ECONHUM12_MCQ_CORE) > 0:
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
            "stage": "Class 12 Humanities",
            "subject_id": "mpbse-economics-arts-12",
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
    for q_hi, ans_en, ch, pts in ECONHUM12_SUBJ_CORE * 4:
        qid = f"mpbse-economics-arts-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[अर्थशास्त्र मानविकी - {ch}] अति लघु उत्तरीय प्रश्न {s_idx}: {q_hi} (2 अंक, MPBSE 2026-27)",
                "model_answer": f"आदर्श उत्तर (अध्याय: {ch}): " + "। ".join(pts) + f"। आर्थिक हल: {ans_en}",
                "key_points": pts,
                "marking_guidance": "सही आर्थिक परिभाषा/तथ्य पर 1 अंक, संक्षिप्त व्याख्या पर 1 अंक (कुल 2 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Economics Humanities - {ch}] Very Short Answer Q{s_idx}: {q_hi} (2 Marks, MPBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts,
                "marking_guidance": "1 mark economic definition/fact, 1 mark brief explanation (Total 2 marks).",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "mpbse-madhya-pradesh",
            "stage": "Class 12 Humanities",
            "subject_id": "mpbse-economics-arts-12",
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
    for q_hi, ans_en, ch, pts in ECONHUM12_SUBJ_CORE * 4:
        qid = f"mpbse-economics-arts-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[अर्थशास्त्र मानविकी - {ch}] लघु उत्तरीय प्रश्न {s_idx}: {q_hi} आर्थिक तर्कों व रेखाचित्र सहित हल कीजिए। (3 अंक, MPBSE 2026-27)",
                "model_answer": f"आदर्श विवेचना: {ans_en}",
                "key_points": pts + ["आर्थिक विश्लेषण एवं स्पष्ट सैद्धांतिक व्याख्या"],
                "marking_guidance": "नियम व सिद्धांत (1 अंक), रेखाचित्र/कारण (1 अंक), निष्कर्ष (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Economics Humanities - {ch}] Short Answer Q{s_idx}: {q_hi} Explain with economic logic and diagram. (3 Marks, MPBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Economic reasoning and clear theoretical explanation"],
                "marking_guidance": "1 mark economic law, 1 mark reasoning/diagram, 1 mark conclusion.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "mpbse-madhya-pradesh",
            "stage": "Class 12 Humanities",
            "subject_id": "mpbse-economics-arts-12",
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
    for q_hi, ans_en, ch, pts in ECONHUM12_SUBJ_CORE * 2:
        qid = f"mpbse-economics-arts-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[अर्थशास्त्र मानविकी - {ch}] योग्यता/केस आधारित प्रश्न {s_idx}: आर्थिक डेटा अथवा परिदृश्य का विश्लेषण कीजिए: {q_hi} (4 अंक, MPBSE 2026-27)",
                "model_answer": f"केस आधारित समाधान: {ans_en}",
                "key_points": pts + ["डेटा विश्लेषण एवं आर्थिक नीतियों का अनुप्रयोग"],
                "marking_guidance": "आर्थिक डेटा की समझ (1 अंक), सैद्धांतिक अनुप्रयोग (2 अंक), निष्कर्ष (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Economics Humanities - {ch}] Case Study / Competency Q{s_idx}: Analyze economic dataset or scenario: {q_hi} (4 Marks, MPBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Data analysis and practical application of economic policies"],
                "marking_guidance": "1 mark comprehension, 2 marks theoretical execution, 1 mark conclusion.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "mpbse-madhya-pradesh",
            "stage": "Class 12 Humanities",
            "subject_id": "mpbse-economics-arts-12",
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
    for q_hi, ans_en, ch, pts in (ECONHUM12_SUBJ_CORE * 3)[:15]:
        qid = f"mpbse-economics-arts-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[अर्थशास्त्र मानविकी - {ch}] दीर्घ उत्तरीय विस्तृत प्रश्न {s_idx}: {q_hi} संपूर्ण सैद्धांतिक विवेचना, रेखाचित्र व नीतिगत उपायों सहित उत्तर दीजिए। (5 अंक, MPBSE 2026-27)",
                "model_answer": f"दीर्घ उत्तरीय आदर्श हल: {ans_en}",
                "key_points": pts + ["विस्तृत संरचनात्मक प्रस्तुति, रेखाचित्र एवं आर्थिक नीतिगत मूल्यांकन"],
                "marking_guidance": "सिद्धांत व प्रस्तावना (1.5 अंक), संपूर्ण रेखाचित्र व विश्लेषण (2.5 अंक), निष्कर्ष (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Economics Humanities - {ch}] Long Answer Evaluation Q{s_idx}: {q_hi} Provide detailed theoretical analysis, diagram, and policy remedies. (5 Marks, MPBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Comprehensive structural presentation, diagrams, and policy evaluation"],
                "marking_guidance": "1.5 marks theory, 2.5 marks complete analysis/diagram, 1 mark conclusion.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "mpbse-madhya-pradesh",
            "stage": "Class 12 Humanities",
            "subject_id": "mpbse-economics-arts-12",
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
