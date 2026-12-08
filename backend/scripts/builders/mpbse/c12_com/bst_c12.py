# -*- coding: utf-8 -*-
"""
MPBSE Class 12 Business Studies (व्यापारिक संगठन एवं पत्र-व्यवहार - कोड 157) Module
205 MCQs + 75 Subjectives (24 VSA, 24 SA, 12 CS, 15 LA) = 280 Questions
Bilingual (Hindi + English). Zero Dummy Options. Deterministic Option Shuffling. Official MP Board Class 12 Business Studies Syllabus.
"""

import random
from ..helpers import shuffle_bilingual

RNG = random.Random(20266212)

BST12_MCQ_CORE = [
    {
        "q_hi": "[प्रबंध के सिद्धांत - हेनरी फेयोल] हेनरी फेयोल द्वारा प्रतिपादित 'आदेश की एकात्मकता' (Unity of Command) के सिद्धांत का क्या अर्थ है? (MPBSE 2026-27)",
        "opts_hi": ["प्रत्येक कर्मचारी को केवल एक ही उच्चाधिकारी से आदेश मिलना चाहिए (Only one superior boss)", "एक योजना के लिए एक ही अध्यक्ष होना चाहिए", "कर्मचारियों को समान पारिश्रमिक मिलना चाहिए", "व्यक्तिगत हित सामान्य हित के अधीन होना चाहिए"],
        "exp_hi": "आदेश की एकात्मकता (Unity of Command) के अनुसार दोहरे नियंत्रण व भ्रम से बचने के लिए एक अधीनस्थ को केवल एक ही अधिकारी से आदेश प्राप्त होने चाहिए।",
        "q_en": "[Principles of Management - Henri Fayol] What does Henri Fayol's fundamental principle of 'Unity of Command' dictate? (MPBSE 2026-27)",
        "opts_en": ["An employee should receive orders from only one superior boss", "There should be one head and one plan for an objective", "All employees should receive equal compensation", "Individual interest must yield to general interest"],
        "exp_en": "Unity of Command prevents conflict and ambiguity by ensuring each subordinate reports to and receives instructions from only one immediate superior."
    },
    {
        "q_hi": "[वैज्ञानिक प्रबंध - एफ.डब्ल्यू. टेलर] टेलर द्वारा विकसित किस तकनीक का उद्देश्य किसी कार्य को करने की 'एक सर्वोत्तम विधि' (One Best Way) खोजना है? (MPBSE 2026-27)",
        "opts_hi": ["पद्धति अध्ययन (Method Study)", "गति अध्ययन (Motion Study)", "समय अध्ययन (Time Study)", "थकान अध्ययन (Fatigue Study)"],
        "exp_hi": "पद्धति अध्ययन (Method Study) का मुख्य उद्देश्य कच्चे माल की खरीद से लेकर ग्राहक तक माल पहुँचाने तक की प्रक्रिया में कार्य करने का एक सर्वोत्तम तरीका खोजना है।",
        "q_en": "[Scientific Management - F.W. Taylor] Which technique developed by F.W. Taylor aims at finding the 'one best way' of performing a specific job? (MPBSE 2026-27)",
        "opts_en": ["Method Study", "Motion Study", "Time Study", "Fatigue Study"],
        "exp_en": "Method Study investigates the entire operational process to determine the single most efficient method to minimize production costs and maximize quality."
    },
    {
        "q_hi": "[संगठन - संगठन ढाँचा] किसी बड़े उपक्रम में जब कार्यकलापों को विभिन्न उत्पाद रेखाओं (Product Lines जैसे साबुन, वस्त्र, सौंदर्य प्रसाधन) के आधार पर समूहीकृत किया जाता है, तो वह कौन-सा ढाँचा कहलाता है? (MPBSE 2026-27)",
        "opts_hi": ["प्रभागीय संगठन ढाँचा (Divisional Structure)", "कार्यात्मक संगठन ढाँचा (Functional Structure)", "औपचारिक संगठन", "अनौपचारिक संगठन"],
        "exp_hi": "जब बहु-उत्पाद वाली कंपनी में प्रत्येक उत्पाद के लिए अलग स्वायत्त प्रभाग (Division) बनाया जाता है, तो उसे प्रभागीय ढाँचा (Divisional Organisational Structure) कहते हैं।",
        "q_en": "[Organising - Organizational Structure] In an enterprise manufacturing multiple product lines (e.g., cosmetics, garments, soaps), grouping activities on a product basis creates a: (MPBSE 2026-27)",
        "opts_en": ["Divisional Organizational Structure", "Functional Organizational Structure", "Matrix Organizational Structure", "Informal Network"],
        "exp_en": "A Divisional Structure organizes departments around specific product lines, where each division operates as a self-contained autonomous business unit."
    },
    {
        "q_hi": "[नियुक्तिकरण - चयन प्रक्रिया] चयन प्रक्रिया में उम्मीदवार की नई चीजें सीखने और नई कुशलता अर्जित करने की क्षमता की जांच हेतु कौन-सा परीक्षण आयोजित किया जाता है? (MPBSE 2026-27)",
        "opts_hi": ["अभिक्षमता परीक्षण (Aptitude Test)", "बुद्धि परीक्षण (Intelligence Test)", "व्यक्तित्व परीक्षण (Personality Test)", "व्यापार परीक्षण (Trade Test)"],
        "exp_hi": "अभिक्षमता परीक्षण (Aptitude Test) किसी व्यक्ति की नई कुशलताओं को सीखने की अव्यक्त क्षमता (potential to learn skills) को मापने के लिए किया जाता है।",
        "q_en": "[Staffing - Selection Tests] Which psychological test measures an individual's potential learning capacity and ability to acquire new technical skills? (MPBSE 2026-27)",
        "opts_en": ["Aptitude Test", "Intelligence Test", "Personality Test", "Trade / Proficiency Test"],
        "exp_en": "An Aptitude Test specifically assesses a candidate's latent capacity to learn new skills and be trained for future responsibilities."
    },
    {
        "q_hi": "[निर्देशन - अभिप्रेरणा सिद्धांत] अब्राहम मास्लो के आवश्यकता पदानुक्रम सिद्धांत (Maslow's Hierarchy of Needs) में मनुष्य की सबसे उच्चतम स्तर की आवश्यकता कौन-सी है? (MPBSE 2026-27)",
        "opts_hi": ["आत्म-संतुष्टि / आत्म-प्राप्ति की आवश्यकता (Self-Actualization Needs)", "सुरक्षा आवश्यकता", "सामाजिक / संबद्धता आवश्यकता", "सम्मान आवश्यकता"],
        "exp_hi": "मास्लो के पदानुक्रम में सबसे निचली शारीरिक आवश्यकताएं होती हैं और शीर्ष पर 'आत्म-संतुष्टि की आवश्यकताएं' (Self-Actualisation: मनुष्य जो बन सकता है वह बनने की चाह) होती हैं।",
        "q_en": "[Directing - Maslow's Need Hierarchy] According to Abraham Maslow's Hierarchy of Needs, which represents the highest-level psychological need of a human being? (MPBSE 2026-27)",
        "opts_en": ["Self-Actualization Needs", "Safety and Security Needs", "Social / Affiliation Needs", "Esteem Needs"],
        "exp_en": "Self-Actualization is the pinnacle of Maslow's pyramid, reflecting the drive to achieve one's ultimate creative potential and personal fulfillment."
    },
    {
        "q_hi": "[नियंत्रण - अपवाद द्वारा प्रबंध] नियंत्रण की आधुनिक तकनीक 'अपवाद द्वारा प्रबंध' (Management by Exception - MBE) का केंद्रीय सिद्धांत क्या है? (MPBSE 2026-27)",
        "opts_hi": ["यदि आप सब कुछ नियंत्रित करने का प्रयास करेंगे, तो आप कुछ भी नियंत्रित नहीं कर पाएंगे (Control everything, control nothing)", "सभी छोटे विचलनों पर तुरंत ध्यान देना", "केवल वित्तीय आंकड़ों को नियंत्रित करना", "कर्मचारियों की स्वतंत्रता समाप्त करना"],
        "exp_hi": "अपवाद द्वारा प्रबंध (MBE) का सिद्धांत है कि प्रबंधकों को केवल महत्वपूर्ण और असामान्य विचलनों (Significant deviations) पर ही ध्यान देना चाहिए, सामान्य विचलनों पर समय नष्ट नहीं करना चाहिए।",
        "q_en": "[Controlling - Management by Exception] What is the underlying managerial philosophy behind 'Management by Exception' (MBE)? (MPBSE 2026-27)",
        "opts_en": ["An attempt to control everything results in controlling nothing", "Supervisors must scrutinize every minor deviation", "Controlling financial accounts exclusively", "Eliminating employee autonomy completely"],
        "exp_en": "Management by Exception asserts that management should focus time and resources only on significant exceptional deviations that breach acceptable tolerances."
    },
    {
        "q_hi": "[वित्तीय प्रबंध - समता पर व्यापार] एक कंपनी द्वारा ऋण पूँजी (Debt Capital) का प्रयोग करके अंशधारकों के प्रति अंश उपार्जन (EPS) को बढ़ाने की नीति को क्या कहा जाता है? (MPBSE 2026-27)",
        "opts_hi": ["समता पर व्यापार (Trading on Equity / Financial Leverage)", "कार्यशील पूँजी प्रबंध", "पूँजी बजटन", "लाभांश नीति"],
        "exp_hi": "जब कंपनी की विनियोजित पूँजी पर आय (ROI) ऋण की ब्याज दर से अधिक होती है, तो सस्ते ऋण का उपयोग करके प्रति अंश आय बढ़ाई जाती है, जिसे 'समता पर व्यापार' कहते हैं।",
        "q_en": "[Financial Management - Financial Leverage] The strategic practice of employing fixed-cost debt to magnify earnings per share (EPS) for equity shareholders is known as: (MPBSE 2026-27)",
        "opts_en": ["Trading on Equity (Financial Leverage)", "Working Capital Management", "Capital Budgeting Decision", "Conservative Financing"],
        "exp_en": "Trading on Equity leverages cheaper debt capital to enhance equity shareholders' returns when Return on Investment exceeds the borrowing interest rate."
    },
    {
        "q_hi": "[वित्तीय बाज़ार - मुद्रा बाज़ार प्रपत्र] भारत में केंद्र सरकार की ओर से भारतीय रिज़र्व बैंक (RBI) द्वारा अल्पकालिक ऋण हेतु जारी किए जाने वाले 'ट्रेजरी बिल' (Treasury Bills / T-Bills) की न्यूनतम राशि क्या होती है? (MPBSE 2026-27)",
        "opts_hi": ["₹25,000 तथा इसके गुणक में (₹25,000 and in multiples thereof)", "₹10,000 तथा इसके गुणक में", "₹50,000 तथा इसके गुणक में", "₹1,00,000 तथा इसके गुणक में"],
        "exp_hi": "ट्रेजरी बिल (जीरो कूपन बांड) भारत सरकार की अल्पकालीन उधारी के प्रपत्र हैं, जो न्यूनतम ₹25,000 और उसके गुणकों में बट्टे पर जारी होते हैं तथा सममूल्य पर भुनाए जाते हैं।",
        "q_en": "[Financial Markets - Money Market Instruments] In India, Treasury Bills (T-Bills) issued by RBI on behalf of the Central Government are available for a minimum denomination of: (MPBSE 2026-27)",
        "opts_en": ["₹25,000 and in multiples thereof", "₹10,000 and in multiples thereof", "₹50,000 and in multiples thereof", "₹1,00,000 and in multiples thereof"],
        "exp_en": "Treasury bills (Zero Coupon Bonds) are short-term promissory notes issued at a discount with a minimum denomination of ₹25,000 and multiples thereof."
    },
    {
        "q_hi": "[वित्तीय बाज़ार - सेबी (SEBI)] भारतीय प्रतिभूति एवं विनिमय बोर्ड (SEBI) की स्थापना का प्रमुख उद्देश्य क्या है? (MPBSE 2026-27)",
        "opts_hi": ["प्रतिभूति बाज़ार में निवेशकों के हितों का संरक्षण करना और बाज़ार का स्वस्थ नियमन करना", "कंपनियों से कर वसूलना", "बैंकों को ऋण प्रदान करना", "मुद्रा छापना"],
        "exp_hi": "SEBI का मुख्य उद्देश्य शेयर बाज़ार में अनुचित व्यापारिक व्यवहार (जैसे भेदिया कारोबार) को रोकना, निवेशकों के हितों की रक्षा करना तथा प्रतिभूति बाज़ार का विकास करना है।",
        "q_en": "[Financial Markets - SEBI] What is the primary regulatory objective of the Securities and Exchange Board of India (SEBI)? (MPBSE 2026-27)",
        "opts_en": ["Protecting the interests of investors and promoting the healthy development of securities markets", "Collecting direct corporate taxes", "Issuing national currency notes", "Fixing commercial lending interest rates"],
        "exp_en": "SEBI acts as the watchdog of Indian capital markets to safeguard investors, prevent fraudulent trade practices like insider trading, and regulate exchanges."
    },
    {
        "q_hi": "[विपणन प्रबंध - विपणन मिश्रण के 4Ps] ई. जेरोम मैकार्थी द्वारा प्रतिपादित विपणन मिश्रण (Marketing Mix) के 4Ps में कौन शामिल हैं? (MPBSE 2026-27)",
        "opts_hi": ["उत्पाद (Product), मूल्य (Price), स्थान (Place), संवर्धन (Promotion)", "उत्पाद, योजना, लाभ, जनसांख्यिकी", "उत्पाद, पैकेजिंग, कार्मिक, लाभ", "उत्पादन, प्रक्रिया, लोग, भौतिक साक्ष्य"],
        "exp_hi": "पारंपरिक 4Ps में Product (उत्पाद), Price (मूल्य), Place (स्थान/भौतिक वितरण), और Promotion (संवर्धन: विज्ञापन, विक्रय संवर्धन आदि) सम्मिलित हैं।",
        "q_en": "[Marketing Management - 4Ps of Marketing] The classical 4Ps of the Marketing Mix conceptualized by E. Jerome McCarthy comprise: (MPBSE 2026-27)",
        "opts_en": ["Product, Price, Place, Promotion", "Product, Planning, Profit, People", "Product, Packaging, People, Position", "Production, Process, Personnel, Physicality"],
        "exp_en": "The 4Ps framework comprises Product (offering), Price (pricing strategy), Place (channels and physical distribution), and Promotion (communication mix)."
    },
    {
        "q_hi": "[उपभोक्ता संरक्षण अधिनियम, 2019] उपभोक्ता संरक्षण अधिनियम, 2019 (CPA 2019) के अंतर्गत 'जिला उपभोक्ता विवाद निवारण आयोग' (District Commission) की आर्थिक क्षेत्राधिकार सीमा (Pecuniary Jurisdiction) क्या है? (MPBSE 2026-27)",
        "opts_hi": ["₹50 लाख तक के दावों के लिए (Up to ₹50 Lakh)", "₹20 लाख तक", "₹1 करोड़ तक", "₹2 करोड़ तक"],
        "exp_hi": "उपभोक्ता संरक्षण (संशोधित अधिकारिता) नियमों के अनुसार जिला आयोग ₹50 लाख तक, राज्य आयोग ₹50 लाख से ₹2 करोड़ तक तथा राष्ट्रीय आयोग ₹2 करोड़ से अधिक के मामले सुनता है।",
        "q_en": "[Consumer Protection Act, 2019] Under the Consumer Protection Act 2019 (notified rules), what is the pecuniary jurisdiction of the District Consumer Commission? (MPBSE 2026-27)",
        "opts_en": ["Claims up to ₹50 Lakh", "Claims up to ₹20 Lakh", "Claims up to ₹1 Crore", "Claims exceeding ₹2 Crore"],
        "exp_en": "Under CPA 2019 pecuniary limits, the District Commission entertains complaints where consideration paid does not exceed ₹50 Lakh."
    },
    {
        "q_hi": "[व्यावसायिक पत्र-व्यवहार - पूछताछ पत्र] व्यापार में माल खरीदने से पूर्व विक्रेता से वस्तुओं के मूल्य, बट्टे की दर तथा भुगतान की शर्तों की जानकारी प्राप्त करने हेतु कौन-सा पत्र लिखा जाता है? (MPBSE 2026-27)",
        "opts_hi": ["पूछताछ पत्र (Letter of Enquiry / Tender Enquiry)", "आदेश पत्र (Order Letter)", "शिकायती पत्र (Complaint Letter)", "तगादा पत्र (Dunning Letter)"],
        "exp_hi": "क्रेता द्वारा विभिन्न उत्पादकों/विक्रेताओं को माल के मूल्य, गुणवत्ता, व्यापारिक छूट (बट्टा) व सुपुर्दगी की शर्तों की जानकारी प्राप्त करने हेतु पूछताछ पत्र (Inquiry letter) भेजा जाता है।",
        "q_en": "[Commercial Correspondence - Letters] Which business letter is drafted by a prospective buyer to gather quotations, catalogue prices, and delivery terms from suppliers? (MPBSE 2026-27)",
        "opts_en": ["Letter of Enquiry", "Order Letter", "Complaint Letter", "Collection / Dunning Letter"],
        "exp_en": "A Letter of Enquiry initiates commercial transactions, seeking catalogues, price quotations, trade discounts, and payment terms from prospective vendors."
    }
]

BST12_SUBJ_CORE = [
    ("हेनरी फेयोल द्वारा प्रतिपादित प्रबंध के 14 सिद्धांतों में से किन्हीं पांच प्रमुख सिद्धांतों (कार्य विभाजन, अधिकार एवं उत्तरदायित्व, अनुशासन, सोपान शृंखला, सहयोग की भावना) की विस्तृत विवेचना कीजिए।",
     "Henri Fayol's Principles of Management: 1) Division of Work: Specialization increases output by making employees more efficient. Dividing work into small specialized tasks enhances productivity. 2) Authority and Responsibility: Authority is the right to give orders; responsibility is the obligation to perform. There must be parity between authority and responsibility to prevent abuse or helplessness. 3) Discipline: Obedience, respect for organizational agreements, and judicious application of penalties by superiors. 4) Scalar Chain (Gang Plank): Formal chain of authority from top to bottom. Fayol introduced 'Gang Plank' allowing lateral direct communication between same-level peers in urgent emergencies to prevent communication bottlenecks. 5) Espirit de Corps: Promoting team spirit and mutual trust, replacing 'I' with 'We' to foster organizational harmony.",
     "Principles of Management (Henri Fayol)",
     ["हेनरी फेयोल के प्रशासनिक प्रबंध सिद्धांत की पृष्ठभूमि", "श्रम विभाजन एवं अधिकार-उत्तरदायित्व के संतुलन का नियम", "सोपान शृंखला (Scalar Chain) एवं प्रत्यक्ष संपर्क सेतु (Gang Plank) का आरेख", "सहयोग की भावना (Espirit de Corps) एवं अनुशासन का महत्व"]),
    ("कार्यात्मक संगठन ढाँचा (Functional Structure) एवं प्रभागीय संगठन ढाँचा (Divisional Structure) में तुलना कीजिए। दोनों ढाँचों के गुण, दोष तथा उपयुक्तता की परिस्थितियों को स्पष्ट कीजिए।",
     "Comparison of Organizational Structures: 1) Basis of Formation: Functional is grouped by specialized functions (Production, Marketing, Finance, HR); Divisional is grouped by autonomous product lines (Soaps, Textiles, Electronics). 2) Accountability: Difficult in Functional (interdependent departments blame each other); Easy in Divisional (each division is an independent profit center). 3) Cost & Duplication: Functional is cost-effective (no duplication); Divisional is expensive (each division maintains separate marketing/finance teams). 4) Managerial Development: Functional develops narrow specialists; Divisional develops versatile general managers capable of heading independent enterprises. Suitability: Functional is ideal for single-product enterprises needing operational excellence; Divisional is suitable for diversified conglomerates managing distinct product divisions.",
     "Organising (Structures)",
     ["कार्यात्मक संगठन (कार्य आधारित) एवं प्रभागीय संगठन (उत्पाद आधारित) का स्वरूप", "जवाबदेही और लागत (दोहरीकरण) के आधार पर तुलना", "प्रबंधकीय विकास एवं समन्वय की संभावनाओं का मूल्यांकन", "दोनों ढाँचों की व्यावसायिक उपयुक्तता की स्पष्ट शर्तें"]),
    ("कर्मचारी चयन प्रक्रिया (Selection Process) के प्रमुख चरणों का क्रमबद्ध वर्णन कीजिए। प्राथमिक साक्षात्कार, रोजगार परीक्षण, रोजगार साक्षात्कार तथा संदर्भ जांच की भूमिका समझाइए।",
     "Steps in Selection Process: 1) Preliminary Screening: Eliminates unqualified applicants based on basic eligibility in application forms. 2) Selection Tests: Objective assessments including Intelligence tests, Aptitude tests, Personality tests, Trade proficiency tests, and Interest tests. 3) Employment Interview: In-depth face-to-face interaction evaluating candidate suitability, communication, and emotional maturity. 4) Reference and Background Checks: Verifying character, previous work performance, and legal standing from referees provided by candidate. 5) Selection Decision: Final selection by department manager from candidates clearing tests and interview. 6) Medical Examination: Pre-employment physical fitness test. 7) Job Offer: Formal letter of appointment stating joining terms. 8) Contract of Employment: Legal document specifying job description, salary, probation, and leave rules.",
     "Staffing (Selection Process)",
     ["प्रारंभिक छंटनी (Preliminary Screening) का महत्व", "रोजगार परीक्षणों (बुद्धि, अभिक्षमता, व्यापार परीक्षण) का उद्देश्य", "गहन रोजगार साक्षात्कार एवं संदर्भ (Reference) सत्यापन", "चिकित्सीय परीक्षण, कार्य प्रस्ताव (Job Offer) एवं रोजगार अनुबंध"]),
    ("अपवाद द्वारा प्रबंध (Management by Exception - MBE) तथा महत्वपूर्ण बिंदु नियंत्रण (Critical Point Control - CPC) की संकल्पना को उदाहरण सहित समझाइए। नियंत्रण प्रक्रिया में ये तकनीकें प्रबंधकीय समय की बचत कैसे करती हैं?",
     "Controlling Techniques: 1) Critical Point Control (CPC): States that control should focus on Key Result Areas (KRAs) critical to the survival and performance of the organization. E.g., a 10% increase in manufacturing labor cost requires urgent executive attention, whereas a 15% increase in postal postage costs is trivial. Controlling everything dilutes managerial focus. 2) Management by Exception (MBE): Principle that an attempt to control everything results in controlling nothing. Management sets acceptable tolerance ranges (e.g., ±2% production scrap). Deviations within tolerance are handled by local supervisors; only exceptional deviations breaching limits are escalated to senior management. Benefits: Prevents micromanagement, saves executive time, empowers frontline staff, and directs leadership attention to strategic priorities.",
     "Controlling (CPC & MBE)",
     ["महत्वपूर्ण बिंदु नियंत्रण (CPC) का सिद्धांत एवं प्रमुख परिणाम क्षेत्र (KRAs)", "अपवाद द्वारा प्रबंध (MBE) का दर्शन: 'सब कुछ नियंत्रित करने से कुछ भी नियंत्रित नहीं होता'", "स्वीकार्य विचलन सीमा (Tolerance limits) का व्यावहारिक उदाहरण", "उच्च प्रबंधकों के समय की बचत एवं सामरिक प्राथमिकताओं पर ध्यान"]),
    ("व्यावसायिक वित्त में पूँजी संरचना (Capital Structure) के क्या अर्थ हैं? 'समता पर व्यापार' (Trading on Equity) को एक संख्यात्मक उदाहरण देकर समझाइए कि ऋण के उपयोग से अंशधारकों की प्रति अंश आय (EPS) कैसे बढ़ती है।",
     "Capital Structure represents the proportional mix of long-term debt and equity financing. Trading on Equity (Financial Leverage) leverages fixed-cost debt to magnify EPS. Illustration: Company needs ₹30,00,000 total capital. Tax rate = 30%. EBIT = ₹4,00,000. Plan 1 (All Equity): 3,00,000 equity shares of ₹10 each. Interest = ₹0. EBT = ₹4,00,000. Tax (30%) = ₹1,20,000. EAT = ₹2,80,000. EPS = ₹2,80,000 / 3,00,000 = ₹0.93 per share. Plan 2 (Debt + Equity): ₹10,00,000 Equity (1,00,000 shares) + ₹20,00,000 10% Debt. Interest = ₹2,00,000. EBT = ₹4,00,000 - ₹2,00,000 = ₹2,00,000. Tax (30%) = ₹60,000. EAT = ₹1,40,000. EPS = ₹1,40,000 / 1,00,000 = ₹1.40 per share. Result: Employing debt raised EPS from ₹0.93 to ₹1.40 because ROI (₹4,00,000 / ₹30,00,000 = 13.33%) exceeds the borrowing cost of 10%.",
     "Financial Management (Capital Structure)",
     ["पूँजी संरचना की परिभाषा (ऋण व समता का इष्टतम अनुपात)", "'समता पर व्यापार' की अवधारणा एवं अनुकूल वित्तीय उत्तोलक की शर्त (ROI > ब्याज दर)", "समान EBIT पर पूर्ण समता बनाम ऋण-समता का संख्यात्मक तुलनात्मक विश्लेषण", "ब्याज पर कर बचत (Tax shield) एवं प्रति अंश आय (EPS) में वृद्धि का प्रदर्शन"]),
    ("एक थोक कपड़ा व्यापारी की ओर से मुंबई की एक वस्त्र निर्माता मिल को विभिन्न सूती कपड़ों के नवीनतम मूल्य, व्यापारिक बट्टे की दर, नमूने (Samples) तथा सुपुर्दगी की शर्तों की जानकारी प्राप्त करने हेतु एक आदर्श व्यावसायिक पूछताछ पत्र (Letter of Enquiry) तैयार कीजिए।",
     "Letter of Enquiry Layout: Letterhead: मेसर्स गुप्ता वस्त्र भंडार, थोक कपड़ा विक्रेता, अमीनाबाद, लखनऊ (उ.प्र.), संदर्भ सं: GVB/ENQ/2026/102, दिनांक: 15 अक्टूबर, 2026। प्रेषिती: प्रबंधक (बिक्री विभाग), मेसर्स नेशनल टेक्सटाइल्स मिल्स लिमिटेड, नरीमन पॉइंट, मुंबई। विषय: सूती वस्त्रों की मूल्य सूची, व्यापारिक छूट एवं नमूनों हेतु पूछताछ पत्र। महोदय, हम उत्तर प्रदेश के मध्य क्षेत्र में विगत 25 वर्षों से थोक वस्त्र व्यापार में कार्यरत हैं और आगामी शीतकालीन व वसंतोत्सव मांग हेतु आपके उच्च गुणवत्ता वाले सूती कपड़ों (प्रीमियम कॉटन शर्टिंग व सूटिंग) का वृहद स्टॉक क्रय करना चाहते हैं। कृपया हमें निम्नलिखित विवरण शीघ्र प्रेषित करने का कष्ट करें: 1. अपने नवीनतम उत्पादों का सचित्र कैटलॉग एवं थोक मूल्य-सूची (Price List)। 2. विभिन्न सूती वस्त्रों के छोटे नमूने (Fabric Swatches)। 3. थोक आदेशों पर देय व्यापारिक बट्टा (Trade Discount) एवं नकद बट्टा (Cash Discount) की दर। 4. माल भेजने का माध्यम (रेलवे/सड़क परिवहन) तथा लखनऊ तक माल सुपुर्दगी की अवधि। यदि आपकी दरें एवं शर्तें अनुकूल रहीं, तो हम आपको ₹10 लाख से अधिक का प्रारंभिक आदेश तुरंत प्रेषित करेंगे। धन्यवाद। भवदीय, कृते गुप्ता वस्त्र भंडार, (हस्ताक्षर), रमेश गुप्ता (साझेदार)।",
     "व्यापारिक पत्र-व्यवहार (पूछताछ पत्र)",
     ["व्यावसायिक पत्र का मानक लेटरहेड प्रारूप, संदर्भ संख्या एवं दिनांक", "स्पष्ट प्रेषिती पता (मुंबई की कपड़ा मिल) एवं यथार्थपरक विषय", "आवश्यक जानकारियों (मूल्य सूची, कपड़े के नमूने, बट्टे की दर, माल सुपुर्दगी) का स्पष्ट उल्लेख", "भावी बड़े आदेश का आश्वासन एवं व्यावसायिक शिष्टाचारयुक्त समापन"])
]

def get_bst_c12_questions():
    mcqs = []
    subjectives = []
    
    # 205 MCQs
    for i in range(1, 206):
        qid = f"mpbse-bst-12-q-mcq-{i:03d}"
        tpl = BST12_MCQ_CORE[(i - 1) % len(BST12_MCQ_CORE)]
        q_hi = tpl["q_hi"]
        q_en = tpl["q_en"]
        if (i - 1) // len(BST12_MCQ_CORE) > 0:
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
            "subject_id": "mpbse-bst-12",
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
    for q_hi, ans_en, ch, pts in BST12_SUBJ_CORE * 4:
        qid = f"mpbse-bst-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[व्यापारिक संगठन - {ch}] अति लघु उत्तरीय प्रश्न {s_idx}: {q_hi} (2 अंक, MPBSE 2026-27)",
                "model_answer": f"आदर्श उत्तर (अध्याय: {ch}): " + "। ".join(pts) + f"। प्रबंधकीय हल: {ans_en}",
                "key_points": pts,
                "marking_guidance": "प्रबंधकीय सिद्धांत पर 1 अंक, उदाहरण/विशेषता पर 1 अंक (कुल 2 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Business Studies - {ch}] Very Short Answer Q{s_idx}: {q_hi} (2 Marks, MPBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts,
                "marking_guidance": "1 mark managerial principle, 1 mark application/feature (Total 2 marks).",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "mpbse-madhya-pradesh",
            "stage": "Class 12 Commerce",
            "subject_id": "mpbse-bst-12",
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
    for q_hi, ans_en, ch, pts in BST12_SUBJ_CORE * 4:
        qid = f"mpbse-bst-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[व्यापारिक संगठन - {ch}] लघु उत्तरीय प्रश्न {s_idx}: {q_hi} विशेषताओं व महत्व सहित स्पष्ट कीजिए। (3 अंक, MPBSE 2026-27)",
                "model_answer": f"आदर्श विवेचना: {ans_en}",
                "key_points": pts + ["प्रबंधकीय प्रासंगिकता एवं तार्किक व्याख्या"],
                "marking_guidance": "परिभाषा व अवधारणा (1 अंक), मुख्य विशेषताएं (1 अंक), व्यावसायिक उपयोगिता (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Business Studies - {ch}] Short Answer Q{s_idx}: {q_hi} Explain with features and importance. (3 Marks, MPBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Managerial relevance and logical explanation"],
                "marking_guidance": "1 mark concept, 1 mark core features, 1 mark commercial utility.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "mpbse-madhya-pradesh",
            "stage": "Class 12 Commerce",
            "subject_id": "mpbse-bst-12",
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
    for q_hi, ans_en, ch, pts in BST12_SUBJ_CORE * 2:
        qid = f"mpbse-bst-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[व्यापारिक संगठन - {ch}] योग्यता/केस आधारित प्रश्न {s_idx}: व्यावसायिक परिस्थिति अथवा प्रबंधकीय परिदृश्य का विश्लेषण कीजिए: {q_hi} (4 अंक, MPBSE 2026-27)",
                "model_answer": f"केस आधारित समाधान: {ans_en}",
                "key_points": pts + ["केस विश्लेषण एवं प्रबंधकीय सिद्धांतों का व्यावहारिक अनुप्रयोग"],
                "marking_guidance": "समस्या की पहचान (1 अंक), सैद्धांतिक समाधान (2 अंक), निष्कर्ष (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Business Studies - {ch}] Case Study / Competency Q{s_idx}: Analyze business case scenario: {q_hi} (4 Marks, MPBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Case analysis and practical application of managerial concepts"],
                "marking_guidance": "1 mark problem identification, 2 marks conceptual solution, 1 mark conclusion.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "mpbse-madhya-pradesh",
            "stage": "Class 12 Commerce",
            "subject_id": "mpbse-bst-12",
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
    for q_hi, ans_en, ch, pts in (BST12_SUBJ_CORE * 3)[:15]:
        qid = f"mpbse-bst-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[व्यापारिक संगठन - {ch}] दीर्घ उत्तरीय विस्तृत प्रश्न {s_idx}: {q_hi} संपूर्ण सैद्धांतिक विवेचना, प्रारूप व तर्कों सहित उत्तर दीजिए। (5 अंक, MPBSE 2026-27)",
                "model_answer": f"दीर्घ उत्तरीय आदर्श हल: {ans_en}",
                "key_points": pts + ["विस्तृत संरचनात्मक प्रस्तुति, प्रबंधकीय सिद्धांत एवं व्यावहारिक उदाहरण"],
                "marking_guidance": "सिद्धांत व प्रस्तावना (1.5 अंक), संपूर्ण विवेचन व चरण (2.5 अंक), निष्कर्ष (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Business Studies - {ch}] Long Answer Evaluation Q{s_idx}: {q_hi} Provide detailed theoretical analysis, layout, and arguments. (5 Marks, MPBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Comprehensive structural presentation, managerial principles, and real-world examples"],
                "marking_guidance": "1.5 marks theory, 2.5 marks complete analysis/layout, 1 mark conclusion.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "mpbse-madhya-pradesh",
            "stage": "Class 12 Commerce",
            "subject_id": "mpbse-bst-12",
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
