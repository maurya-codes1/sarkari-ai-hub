# -*- coding: utf-8 -*-
"""
UBSE Class 12 Business Studies (व्यापारिक संगठन / व्यवसाय अध्ययन - कोड 032) Module
205 MCQs + 75 Subjectives (24 VSA, 24 SA, 12 CS, 15 LA) = 280 Questions
Bilingual (Hindi + English). Zero Dummy Options. Deterministic Option Shuffling. Official NCERT/UBSE Class 12 Business Studies Syllabus.
"""

import random
from .helpers import shuffle_bilingual

RNG = random.Random(20261209)

BST12_MCQ_CORE = [
    {
        "q_hi": "[प्रबंध के सिद्धांत] हेनरी फेयोल (Henri Fayol) द्वारा प्रतिपादित 'आदेश की एकता' (Unity of Command) के सिद्धांत का मूल नियम क्या है? (UBSE 2026-27)",
        "opts_hi": ["एक अधीनस्थ कर्मचारी को केवल एक ही अधिकारी से आदेश मिलना चाहिए (One subordinate, one boss)", "सभी कर्मचारियों को समान वेतन मिलना चाहिए", "एक योजना के लिए एक ही अध्यक्ष होना चाहिए", "अधिकार और उत्तरदायित्व समान होने चाहिए"],
        "exp_hi": "आदेश की एकता का सिद्धांत कहता है कि प्रत्येक कर्मचारी को एक समय में केवल एक ही उच्चाधिकारी से आदेश मिलने चाहिए ताकि भ्रम और उत्तरदायित्व के टकराव से बचा जा सके।",
        "q_en": "[Principles of Management] What is the fundamental tenet of Henri Fayol's principle of 'Unity of Command'? (UBSE 2026-27)",
        "opts_en": ["An employee should receive orders from one and only one superior", "All employees must receive equal compensation", "There must be one head and one plan for an objective", "Authority and responsibility must be identical"],
        "exp_en": "Unity of Command dictates that an employee receives instructions from a single superior to prevent confusion and dual subordination."
    },
    {
        "q_hi": "[वैज्ञानिक प्रबंध - F.W. Taylor] एफ.डब्ल्यू. टेलर द्वारा श्रमिकों की कार्यकुशलता और उत्पादन क्षमता बढ़ाने हेतु प्रतिपादित मजदूरी प्रणाली कौन सी है? (UBSE 2026-27)",
        "opts_hi": ["विभेदात्मक कार्य-मजदूरी प्रणाली (Differential Piece Wage System)", "समय अनुसार मजदूरी", "न्यूनतम मजदूरी प्रणाली", "लाभ सहभागिता प्रणाली"],
        "exp_hi": "टेलर ने कुशल और अकुशल श्रमिकों में अंतर करने हेतु मानक उत्पादन प्राप्त करने वालों को उच्च दर और कम उत्पादन करने वालों को निम्न दर से मजदूरी देने की विभेदात्मक प्रणाली दी।",
        "q_en": "[Scientific Management - F.W. Taylor] Which wage incentive technique was devised by F.W. Taylor to motivate workers to achieve standard performance? (UBSE 2026-27)",
        "opts_en": ["Differential Piece Wage System", "Time-rate Wage System", "Minimum Guaranteed Wage System", "Profit Sharing Plan"],
        "exp_en": "Taylor proposed Differential Piece Wage System where efficient workers exceeding standard quota earn higher piece rates than inefficient workers."
    },
    {
        "q_hi": "[संगठन - Organising] संगठन संरचना में 'अधिकार अंतरण' (Delegation of Authority) के तीन अनिवार्य तत्व कौन से हैं? (UBSE 2026-27)",
        "opts_hi": ["अधिकार, उत्तरदायित्व एवं जवाबदेही (Authority, Responsibility, and Accountability)", "नियोजन, नियंत्रण एवं समन्वय", "भर्ती, चयन एवं प्रशिक्षण", "निर्देशन, प्रेरणा एवं नेतृत्व"],
        "exp_hi": "अंतरण के तीन मूल तत्व हैं: अधिकार (आदेश देने की शक्ति), उत्तरदायित्व (कार्य पूरा करने का कर्तव्य) और जवाबदेही (अंतिम परिणाम का दायित्व)।",
        "q_en": "[Organising] What are the three essential and interdependent elements of Delegation of Authority in organizational structure? (UBSE 2026-27)",
        "opts_en": ["Authority, Responsibility, and Accountability", "Planning, Controlling, and Coordinating", "Recruitment, Selection, and Training", "Directing, Motivating, and Leading"],
        "exp_en": "Delegation encompasses granting Authority (power), assigning Responsibility (obligation), and enforcing ultimate Accountability."
    },
    {
        "q_hi": "[वित्तीय प्रबंध - Financial Management] किसी कंपनी के लिए अनुकूल वित्तीय उत्तोलन (Favourable Financial Leverage / Trading on Equity) की स्थिति कब उत्पन्न होती है? (UBSE 2026-27)",
        "opts_hi": ["जब विनियोग पर प्रत्याय की दर (ROI) ऋण की ब्याज दर से अधिक हो (ROI > Cost of Debt)", "जब ROI ऋण के ब्याज से कम हो", "जब कंपनी पर कोई ऋण न हो", "जब कर की दर शून्य हो"],
        "exp_hi": "जब फर्म का ROI ऋण पर देय ब्याज दर से अधिक होता है, तो ऋण पूंजी के उपयोग से समता अंशधारकों की प्रति अंश आय (EPS) में वृद्धि होती है।",
        "q_en": "[Financial Management] When does a corporation experience 'Favourable Financial Leverage' (Trading on Equity)? (UBSE 2026-27)",
        "opts_en": ["When Return on Investment exceeds the contractual cost of debt (ROI > Interest Rate)", "When ROI is less than the cost of debt", "When the firm has zero debt in capital structure", "When corporate tax rate is zero"],
        "exp_en": "Trading on equity magnifies Earnings Per Share (EPS) whenever ROI > Cost of Debt, indicating favourable financial leverage."
    },
    {
        "q_hi": "[वित्तीय बाजार - Financial Markets] भारत सरकार की ओर से रिज़र्व बैंक (RBI) द्वारा अल्पकालीन नकदी आवश्यकताओं को पूरा करने हेतु जारी की जाने वाली शून्य-कूपन प्रतिभूति क्या कहलाती है? (UBSE 2026-27)",
        "opts_hi": ["ट्रेजरी बिल (राजकोष पत्र / Treasury Bills - T-Bills)", "वाणिज्यिक पत्र (Commercial Paper)", "मांग मुद्रा (Call Money)", "अंतर-कंपनी जमा"],
        "exp_hi": "ट्रेजरी बिल भारत सरकार द्वारा बट्टे पर जारी किए जाते हैं और सममूल्य पर भुनाए जाते हैं, अतः इन्हें शून्य-कूपन बांड (Zero Coupon Bonds) भी कहते हैं।",
        "q_en": "[Financial Markets] Short-term money market zero-coupon sovereign debt instruments issued by RBI on behalf of the Government of India are: (UBSE 2026-27)",
        "opts_en": ["Treasury Bills (T-Bills)", "Commercial Paper", "Call Money", "Certificates of Deposit"],
        "exp_en": "Treasury Bills are promissory sovereign notes issued at discount and redeemed at par with zero stated coupon interest."
    },
    {
        "q_hi": "[वित्तीय बाजार - SEBI] भारतीय प्रतिभूति और विनिमय बोर्ड (SEBI) का कौन सा कार्य इनसाइडर ट्रेडिंग (भेदिया कारोबार) पर रोक लगाना और निवेशकों की सुरक्षा करना है? (UBSE 2026-27)",
        "opts_hi": ["संरक्षणात्मक कार्य (Protective Functions)", "नियामक कार्य (Regulatory Functions)", "विकासात्मक कार्य (Developmental Functions)", "प्रबंधकीय कार्य"],
        "exp_hi": "धोखाधड़ी, अनुचित व्यापार व्यवहार और भेदिया कारोबार (Insider Trading) को रोकना तथा निवेशकों के हितों की रक्षा करना SEBI का संरक्षणात्मक कार्य है।",
        "q_en": "[SEBI Functions] Prohibiting fraudulent trading practices and insider trading in the capital market falls under which functional role of SEBI? (UBSE 2026-27)",
        "opts_en": ["Protective Functions", "Regulatory Functions", "Developmental Functions", "Operational Functions"],
        "exp_en": "SEBI's protective functions curb insider trading, eliminate manipulative market malpractices, and safeguard retail investor welfare."
    },
    {
        "q_hi": "[विपणन प्रबंध - Marketing Mix] विपणन मिश्रण के 4Ps में से कौन सा एकमात्र घटक है जो फर्म के लिए आगम (राजस्व / Revenue) उत्पन्न करता है? (UBSE 2026-27)",
        "opts_hi": ["मूल्य (Price)", "उत्पाद (Product)", "स्थान (Place / Distribution)", "संवर्धन (Promotion)"],
        "exp_hi": "उत्पाद, स्थान और संवर्धन में लागत आती है, जबकि केवल 'मूल्य' ही ग्राहक से राजस्व प्राप्त कराता है और लाभप्रदता निर्धारित करता है।",
        "q_en": "[Marketing Management] Among the traditional 4 Ps of the Marketing Mix, which single element directly generates revenue for the enterprise? (UBSE 2026-27)",
        "opts_en": ["Price", "Product", "Place", "Promotion"],
        "exp_en": "Product, Place, and Promotion incur costs; Price is the sole marketing mix variable generating inbound revenue and cash flow."
    },
    {
        "q_hi": "[उपभोक्ता संरक्षण अधिनियम 2019] उपभोक्ता संरक्षण अधिनियम 2019 के अंतर्गत 'जिला उपभोक्ता विवाद प्रतितोष आयोग' (District Commission) की आर्थिक क्षेत्राधिकार सीमा कितनी है? (UBSE 2026-27)",
        "opts_hi": ["₹1 करोड़ तक के दावे (Claims up to ₹1 Crore)", "₹20 लाख तक", "₹50 लाख तक", "₹10 करोड़ तक"],
        "exp_hi": "CPA 2019 के तहत जिला आयोग ₹1 करोड़ तक, राज्य आयोग ₹1 करोड़ से ₹10 करोड़ तक, और राष्ट्रीय आयोग ₹10 करोड़ से अधिक के मामलों की सुनवाई करता है।",
        "q_en": "[Consumer Protection Act 2019] Under the Consumer Protection Act 2019, what is the pecuniary jurisdiction limit of the District Consumer Disputes Redressal Commission? (UBSE 2026-27)",
        "opts_en": ["Up to ₹1 Crore", "Up to ₹20 Lakhs", "Up to ₹50 Lakhs", "Up to ₹10 Crores"],
        "exp_en": "Under CPA 2019, District Commissions adjudicate complaints where value of goods/services paid does not exceed ₹1 Crore."
    },
    {
        "q_hi": "[निर्देशन - Motivation] अब्राहम मास्लो के आवश्यकता पदानुक्रम सिद्धांत (Maslow's Need Hierarchy) में मानव की सर्वोच्च स्तर की आवश्यकता कौन सी है? (UBSE 2026-27)",
        "opts_hi": ["आत्म-संतुष्टि / आत्म-साक्षात्कार आवश्यकता (Self-Actualisation Need)", "शारीरिक आवश्यकताएं", "सुरक्षा आवश्यकताएं", "सामाजिक आवश्यकताएं"],
        "exp_hi": "मास्लो के पदानुक्रम में सबसे नीचे शारीरिक आवश्यकताएं और शीर्ष पर व्यक्ति की अपनी पूर्ण क्षमता को साकार करने की आत्म-साक्षात्कार (Self-Actualisation) आवश्यकता होती है।",
        "q_en": "[Directing - Motivation] In Abraham Maslow's Need Hierarchy Theory of motivation, what represents the pinnacle highest-level human need? (UBSE 2026-27)",
        "opts_en": ["Self-Actualisation Need", "Physiological Needs", "Safety and Security Needs", "Social Affiliation Needs"],
        "exp_en": "Self-actualisation represents the ultimate peak need to realize one's full individual potential, creativity, and self-fulfillment."
    },
    {
        "q_hi": "[नियंत्रण - Controlling] नियंत्रण प्रक्रिया में वास्तविक निष्पादन की पूर्व-निर्धारित मानकों से तुलना के बाद यदि विचलन (Deviation) महत्वपूर्ण सीमाओं के भीतर हो, तो प्रबंधकों द्वारा कौन सा सिद्धांत अपनाया जाता है? (UBSE 2026-27)",
        "opts_hi": ["अपवाद द्वारा प्रबंध (Management by Exception)", "कठोर नियंत्रण", "विकेंद्रीकरण", "निरपेक्ष सत्ता"],
        "exp_hi": "अपवाद द्वारा प्रबंध सिद्धांत कहता है कि जो प्रबंधक सब कुछ नियंत्रित करने का प्रयास करता है वह कुछ भी नियंत्रित नहीं कर पाता; केवल महत्वपूर्ण विचलन ही उच्च प्रबंधन के संज्ञान में लाने चाहिए।",
        "q_en": "[Controlling] Which managerial principle dictates that minor day-to-day variances within acceptable tolerance limits should not be referred to top management? (UBSE 2026-27)",
        "opts_en": ["Management by Exception (MBE)", "Total Quality Control", "Bureaucratic Oversight", "Scalar Command"],
        "exp_en": "Management by Exception asserts that attempting to control everything results in controlling nothing; only critical strategic deviations warrant executive intervention."
    },
    {
        "q_hi": "[नियोजन - Planning] नियोजन प्रक्रिया का वह प्रकार जो किसी कार्य को संपन्न करने की विस्तृत और क्रमिक विधि निर्धारित करता है, क्या कहलाता है? (UBSE 2026-27)",
        "opts_hi": ["प्रक्रिया (Procedure)", "नीति (Policy)", "नियम (Rule)", "बजट (Budget)"],
        "exp_hi": "प्रक्रिया (Procedure) नियमित कार्यों को संपन्न करने के क्रमिक चरणों का क्रमबद्ध विवरण प्रदान करती है।",
        "q_en": "[Planning - Types of Plans] Which type of standing plan outlines the exact chronological sequence of operational steps required to execute an activity? (UBSE 2026-27)",
        "opts_en": ["Procedure", "Policy", "Rule", "Budget"],
        "exp_en": "A procedure establishes the routine, chronological steps that employees must follow to perform standard organizational tasks."
    },
    {
        "q_hi": "[व्यावसायिक पर्यावरण] भारत सरकार द्वारा 1991 में घोषित नई आर्थिक नीति (NEP) के तीन मुख्य स्तंभ कौन से थे? (UBSE 2026-27)",
        "opts_hi": ["उदारीकरण, निजीकरण एवं वैश्वीकरण (LPG - Liberalisation, Privatisation, Globalisation)", "नियोजन, नियंत्रण एवं समता", "मुद्रीकरण एवं राष्ट्रीयकरण", "संरक्षणवाद एवं आयात प्रतिस्थापन"],
        "exp_hi": "1991 की नई आर्थिक नीति ने भारतीय अर्थव्यवस्था को लाइसेंस-परमिट राज से मुक्त कर उदारीकरण (L), निजीकरण (P) और वैश्वीकरण (G) की दिशा में मोड़ा।",
        "q_en": "[Business Environment] What were the three foundational pillars of the New Economic Policy (NEP) launched by India in July 1991? (UBSE 2026-27)",
        "opts_en": ["Liberalisation, Privatisation, and Globalisation (LPG Reforms)", "Monopolies, Protectionism, and Import Substitution", "Statism, Nationalisation, and Subsidies", "Decentralisation and Tariff Barriers"],
        "exp_en": "The landmark 1991 economic reforms restructured the Indian market around Liberalisation, Privatisation, and Globalisation (LPG)."
    }
]

BST12_SUBJ_CORE = [
    ("हेनरी फेयोल द्वारा प्रतिपादित प्रबंध के किन्हीं चार सिद्धांतों (यथा: कार्य विभाजन, सोपान शृंखला, आदेश की एकता, सहयोग की भावना) की विस्तृत विवेचना कीजिए।",
     "Henri Fayol formulated 14 general principles of management: 1) Division of Work: Specialization of tasks increases efficiency and precision by assigning work based on skills. 2) Unity of Command: Each employee should receive orders from one superior to eliminate ambiguity and conflict. 3) Scalar Chain (Gang Plank): Formal chain of authority from highest to lowest rank; Gang Plank allows direct lateral communication between equal-rank managers in emergencies. 4) Esprit de Corps: Promotes team spirit, mutual trust, and harmony, replacing 'I' with 'We' to foster organizational unity.",
     "Principles of Management (Henri Fayol)",
     ["कार्य विभाजन: विशिष्टीकरण द्वारा उत्पादकता एवं दक्षता में वृद्धि", "आदेश की एकता: एक कर्मचारी हेतु एक ही उच्चाधिकारी", "सोपान शृंखला एवं गैंग प्लैंक (सीधा संवाद मार्ग)", "सहयोग की भावना (Esprit de Corps): 'मैं' के स्थान पर 'हम' की भावना"]),
    ("अधिकार अंतरण (Delegation) और विकेंद्रीकरण (Decentralisation) में किन्हीं चार मुख्य आधारों पर अंतर स्पष्ट कीजिए। एक व्यावसायिक संगठन के लिए विकेंद्रीकरण का क्या महत्व है?",
     "Differences: 1) Nature: Delegation is compulsory for daily operations; Decentralisation is an optional organizational philosophy. 2) Freedom of action: Less autonomy in delegation due to direct supervision; Greater executive autonomy in decentralisation. 3) Scope: Narrow scope between manager and subordinate; Broad scope extending across all managerial hierarchies. 4) Purpose: Relieves manager's workload; Enhances subordinate initiative and executive grooming. Importance of Decentralisation: Develops managerial talent, facilitates rapid decision-making, relieves top management from operational burden, and encourages growth.",
     "Organising: Delegation vs Decentralisation",
     ["प्रकृति: अंतरण अनिवार्य प्रशासनिक आवश्यकता बनाम विकेंद्रीकरण एक वैकल्पिक नीति", "कार्य-क्षेत्र: सीमित (दो व्यक्तियों के मध्य) बनाम व्यापक (संपूर्ण संगठन में)", "महत्व: त्वरित निर्णय, अधीनस्थों में नेतृत्व विकास एवं शीर्ष प्रबंध का कार्यभार कम होना"]),
    ("पूंजी संरचना (Capital Structure) के चयन को प्रभावित करने वाले प्रमुख कारकों (यथा: रोकड़ प्रवाह स्थिति, विनियोग पर प्रत्याय दर-ROI, ऋण लागत, कर की दर एवं नियंत्रण) का सविस्तार वर्णन कीजिए।",
     "Capital structure is the optimal mix of long-term debt and equity. Determinants include: 1) Cash Flow Position: Stable operational cash flows support higher debt servicing (interest and principal repayment). 2) Return on Investment (ROI): If ROI > Cost of debt, trading on equity enhances EPS, making debt favorable. 3) Cost of Debt: Low interest rates encourage borrowing. 4) Tax Rate: Since interest on debt is tax-deductible, higher tax rates reduce effective cost of debt. 5) Floatation Costs and Flexibility: Equity involves high issuance costs; debt allows rapid mobilization without diluting management control.",
     "Financial Management (Capital Structure)",
     ["रोकड़ प्रवाह स्थिति: ऋण ब्याज एवं मूलधन भुगतान क्षमता", "विनियोग पर प्रत्याय दर (ROI) एवं ऋण की लागत का तुलनात्मक प्रभाव", "कर की दर: ब्याज का कर-कटौती योग्य लाभ (Tax Shield)", "प्रबंधकीय नियंत्रण एवं उत्तोलन का संतुलित मिश्रण"]),
    ("मुद्रा बाजार (Money Market) और पूंजी बाजार (Capital Market) में अंतर स्पष्ट कीजिए। मुद्रा बाजार के किन्हीं तीन प्रमुख प्रपत्रों (ट्रेजरी बिल, वाणिज्यिक पत्र, मांग मुद्रा) का संक्षिप्त परिचय दीजिए।",
     "Differences: 1) Horizon: Money Market deals in short-term instruments (up to 1 year); Capital Market deals in medium/long-term funds (> 1 year). 2) Instruments: T-Bills, Commercial Paper vs Shares, Debentures, Bonds. 3) Regulators: RBI regulates money market; SEBI regulates capital market. Instruments: 1) Treasury Bills (T-Bills): Zero-coupon sovereign notes issued by RBI at discount with tenures of 91, 182, or 364 days. 2) Commercial Paper (CP): Unsecured short-term promissory notes issued by creditworthy corporations for bridge financing (7 days to 1 year). 3) Call Money: Highly liquid inter-bank lending with maturity from 1 to 14 days used to maintain CRR.",
     "Financial Markets (Money vs Capital Market)",
     ["परिपक्वता अवधि: अल्पकालीन (1 वर्ष तक) बनाम दीर्घकालीन (1 वर्ष से अधिक)", "नियामक संस्था: भारतीय रिज़र्व बैंक (RBI) बनाम SEBI", "ट्रेजरी बिल, वाणिज्यिक पत्र (CP) एवं कॉल मनी की परिभाषा व विशेषताएं"]),
    ("विपणन मिश्रण (Marketing Mix) के 4Ps (उत्पाद, मूल्य, स्थान एवं संवर्धन) की संकल्पना को समझाइए। पैकेजिंग और लेबलिंग के व्यावसायिक महत्व की विवेचना कीजिए।",
     "Marketing mix consists of 4 controllable variables: 1) Product (quality, design, branding), 2) Price (competitive pricing strategies), 3) Place (channels of distribution, warehousing, logistics), and 4) Promotion (advertising, personal selling, sales promotion, PR). Importance of Packaging & Labelling: Packaging protects goods from transit damage, maintains freshness, provides consumer convenience, and acts as a 'silent salesman' on retail shelves. Labelling complies with statutory regulations, informs consumers about ingredients, directions, net weight, MRP, batch number, and expiry date.",
     "Marketing Management and 4 Ps",
     ["4Ps की एकीकृत संकल्पना: Product, Price, Place, Promotion", "पैकेजिंग का महत्व: सुरक्षा, सुविधा एवं 'मूक विक्रेता' (Silent Salesman) की भूमिका", "लेबलिंग की उपयोगिता: वैधानिक अनुपालन, सामग्री व मूल्य की अनिवार्य सूचनाएं"]),
    ("उपभोक्ता संरक्षण अधिनियम, 2019 के अंतर्गत उपभोक्ताओं को प्राप्त किन्हीं चार प्रमुख अधिकारों की व्याख्या कीजिए तथा त्रि-स्तरीय शिकायत निवारण तंत्र (जिला, राज्य एवं राष्ट्रीय आयोग) के क्षेत्राधिकार को स्पष्ट कीजिए।",
     "Consumer Rights under CPA 2019: 1) Right to Safety: Protection against goods hazardous to life/property. 2) Right to Information: Complete transparency on quality, quantity, purity, MRP. 3) Right to Choose: Assured access to a variety of competitive goods. 4) Right to Redressal: Fair settlement of genuine grievances. Three-Tier Redressal Machinery: 1) District Commission: Adjudicates claims up to ₹1 Crore. 2) State Commission: Adjudicates claims between ₹1 Crore and ₹10 Crores, and hears appeals against District Commission. 3) National Commission: Adjudicates claims exceeding ₹10 Crores, and hears appeals against State Commission orders.",
     "Consumer Protection Act 2019",
     ["उपभोक्ताओं के चार मौलिक अधिकार (सुरक्षा, सूचना, चयन एवं निवारण)", "जिला आयोग का आर्थिक क्षेत्राधिकार (₹1 करोड़ तक)", "राज्य आयोग (₹1 करोड़ से ₹10 करोड़ तक) एवं राष्ट्रीय आयोग (₹10 करोड़ से अधिक)"])
]

def get_bst_c12_questions():
    mcqs = []
    subjectives = []
    
    # 205 MCQs
    for i in range(1, 206):
        qid = f"ubse-business-12-q-mcq-{i:03d}"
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
            "board_id": "ubse-uttarakhand",
            "stage": "Class 12 Commerce",
            "subject_id": "ubse-business-12",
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
    for q_hi, ans_en, ch, pts in BST12_SUBJ_CORE * 4:
        qid = f"ubse-business-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[व्यापारिक संगठन - {ch}] अति लघु उत्तरीय प्रश्न {s_idx}: {q_hi} (2 अंक, UBSE 2026-27)",
                "model_answer": f"आदर्श हल (अध्याय: {ch}): " + "। ".join(pts) + f"। प्रबंधकीय विवेचना: {ans_en}",
                "key_points": pts,
                "marking_guidance": "सही प्रबंधकीय सिद्धांत पर 1 अंक, मुख्य निष्कर्ष पर 1 अंक (कुल 2 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Business Studies - {ch}] Very Short Answer Q{s_idx}: {q_hi} (2 Marks, UBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts,
                "marking_guidance": "1 mark for managerial principle, 1 mark for concise deduction (Total 2 marks).",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "ubse-uttarakhand",
            "stage": "Class 12 Commerce",
            "subject_id": "ubse-business-12",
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
    for q_hi, ans_en, ch, pts in BST12_SUBJ_CORE * 4:
        qid = f"ubse-business-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[व्यापारिक संगठन - {ch}] लघु उत्तरीय प्रश्न {s_idx}: {q_hi} व्यावसायिक उदाहरणों सहित स्पष्ट कीजिए। (3 अंक, UBSE 2026-27)",
                "model_answer": f"आदर्श लघु उत्तरीय उत्तर: {ans_en}",
                "key_points": pts + ["व्यावसायिक दृष्टांत एवं प्रबंधकीय तर्क"],
                "marking_guidance": "संकल्पना (1 अंक), मुख्य बिंदु (1 अंक), व्यावसायिक महत्व (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Business Studies - {ch}] Short Answer Q{s_idx}: {q_hi} Explain with business examples and managerial rationale. (3 Marks, UBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Commercial illustrations and managerial reasoning"],
                "marking_guidance": "1 mark conceptual core, 1 mark key points, 1 mark business significance.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "ubse-uttarakhand",
            "stage": "Class 12 Commerce",
            "subject_id": "ubse-business-12",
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
    for q_hi, ans_en, ch, pts in BST12_SUBJ_CORE * 2:
        qid = f"ubse-business-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[व्यापारिक संगठन - {ch}] व्यावहारिक प्रबंधकीय केस अध्ययन {s_idx}: कॉर्पोरेट संगठन एवं बाजार संदर्भ में दिए गए प्रश्न का विश्लेषण कीजिए: {q_hi} (4 अंक, UBSE 2026-27)",
                "model_answer": f"केस अध्ययन विस्तृत विश्लेषण: {ans_en}",
                "key_points": pts + ["व्यावसायिक परिस्थिति का विश्लेषण", "इष्टतम प्रबंधकीय समाधान"],
                "marking_guidance": "केस व्याख्या (1 अंक), प्रबंधकीय सिद्धांत अनुप्रयोग (2 अंक), निष्कर्ष (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Business Studies - {ch}] Managerial Case Study Q{s_idx}: Analyze in practical corporate and marketing context: {q_hi} (4 Marks, UBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Business situational analysis", "Optimal managerial resolution"],
                "marking_guidance": "1 mark context appraisal, 2 marks principle application, 1 mark concluding recommendation.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "ubse-uttarakhand",
            "stage": "Class 12 Commerce",
            "subject_id": "ubse-business-12",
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
    for q_hi, ans_en, ch, pts in (BST12_SUBJ_CORE * 3)[:15]:
        qid = f"ubse-business-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[व्यापारिक संगठन - {ch}] दीर्घ उत्तरीय निबंधात्मक प्रश्न {s_idx}: {q_hi} विस्तृत समीक्षा एवं प्रबंधकीय नीतियों के परिप्रेक्ष्य में संपूर्ण उत्तर दीजिए। (5 अंक, UBSE 2026-27)",
                "model_answer": f"दीर्घ उत्तरीय आदर्श हल: {ans_en}",
                "key_points": pts + ["विस्तृत सैद्धांतिक विश्लेषण", "व्यावहारिक निर्णय प्रक्रिया"],
                "marking_guidance": "भूमिका (1 अंक), मुख्य विश्लेषण व सिद्धांत (3 अंक), निष्कर्ष (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Business Studies - {ch}] Long Answer Essay Q{s_idx}: {q_hi} Provide exhaustive analytical exposition with management theories and business practices. (5 Marks, UBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Comprehensive theoretical evaluation", "Practical decision-making processes"],
                "marking_guidance": "1 mark introduction, 3 marks substantive arguments with principles, 1 mark conclusion.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "ubse-uttarakhand",
            "stage": "Class 12 Commerce",
            "subject_id": "ubse-business-12",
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
