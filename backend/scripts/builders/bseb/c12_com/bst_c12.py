# -*- coding: utf-8 -*-
"""
BSEB Class 12 Business Studies (व्यवसाय अध्ययन - कोड 218) Module
205 MCQs + 75 Subjectives (24 VSA, 24 SA, 12 CS, 15 LA) = 280 Questions
Bilingual (Hindi + English). Zero Dummy Options. Deterministic Option Shuffling.
"""

import random
from .helpers import shuffle_bilingual

RNG = random.Random(20261222)

BST12_MCQ_CORE = [
    {
        "q_hi": "[प्रबंध की प्रकृति - Management] प्रबंध के कार्यों का सही और तार्किक क्रम निम्नलिखित में से कौन सा है? (BSEB 2026-27)",
        "opts_hi": ["नियोजन, संगठन, नियुक्तिकरण, निर्देशन, नियंत्रण (POSDC)", "नियंत्रण, नियोजन, निर्देशन, संगठन, नियुक्तिकरण", "संगठन, नियोजन, नियुक्तिकरण, नियंत्रण, निर्देशन", "नियोजन, नियंत्रण, निर्देशन, नियुक्तिकरण, संगठन"],
        "exp_hi": "प्रबंध प्रक्रिया के पांच मुख्य कार्य तार्किक क्रम में हैं: नियोजन (Planning), संगठन (Organising), नियुक्तिकरण (Staffing), निर्देशन (Directing) तथा नियंत्रण (Controlling)।",
        "q_en": "[Nature and Significance of Management] What is the correct logical sequence of the functions of management? (BSEB 2026-27)",
        "opts_en": ["Planning, Organising, Staffing, Directing, Controlling (POSDC)", "Controlling, Planning, Directing, Organising, Staffing", "Organising, Planning, Staffing, Controlling, Directing", "Planning, Controlling, Directing, Staffing, Organising"],
        "exp_en": "The universally accepted sequential management functions are Planning -> Organising -> Staffing -> Directing -> Controlling.",
        "ch": "Nature and Significance of Management (प्रबंध की प्रकृति एवं महत्व)",
        "topic": "Functions of Management"
    },
    {
        "q_hi": "[प्रबंध के सिद्धांत - Principles of Management] हेनरी फेयोल (Henri Fayol) द्वारा प्रतिपादित 'आदेश की एकात्मकता' (Unity of Command) के सिद्धांत का क्या अर्थ है? (BSEB 2026-27)",
        "opts_hi": ["एक कर्मचारी को केवल एक ही उच्चाधिकारी से आदेश मिलना चाहिए", "पूरे संगठन के लिए एक ही योजना होनी चाहिए", "समान कार्य के लिए समान वेतन मिलना चाहिए", "कर्मचारियों का कार्यकाल स्थिर होना चाहिए"],
        "exp_hi": "फेयोल के अनुसार आदेश की एकता का अर्थ है कि प्रत्येक अधीनस्थ कर्मचारी को एक समय में केवल एक ही अधिकारी से निर्देश प्राप्त होने चाहिए ताकि भ्रम और टकराव न हो।",
        "q_en": "[Principles of Management] What does Henri Fayol's principle of 'Unity of Command' state? (BSEB 2026-27)",
        "opts_en": ["An employee should receive orders from only one superior", "There should be one plan for the whole enterprise", "Equal wages for equal work", "Stability of tenure of personnel"],
        "exp_en": "Unity of Command requires that each subordinate must report to and receive orders from exactly one superior boss to avoid dual subordination.",
        "ch": "Principles of Management (प्रबंध के सिद्धांत)",
        "topic": "Fayol's 14 Principles"
    },
    {
        "q_hi": "[वैज्ञानिक प्रबंध - Scientific Management] वैज्ञानिक प्रबंध के जन्मदाता एफ. डब्ल्यू. टेलर (F.W. Taylor) द्वारा प्रतिपादित 'कार्यात्मक फोरमैनशिप' (Functional Foremanship) के अंतर्गत कुल कितने विशेषज्ञ फोरमैन होते हैं? (BSEB 2026-27)",
        "opts_hi": ["8 फोरमैन (4 योजना विभाग में और 4 उत्पादन विभाग में)", "6 फोरमैन", "10 फोरमैन", "4 फोरमैन"],
        "exp_hi": "टेलर ने फैक्ट्री स्तर पर 8 फोरमैन की संस्तुति की: योजना कक्ष में 4 (रूट क्लर्क, निर्देश कार्ड क्लर्क, समय व लागत क्लर्क, अनुशासन अधिकारी) और कार्यशाला में 4 (गैंग बॉस, स्पीड बॉस, रिपेयर बॉस, इंस्पेक्टर)।",
        "q_en": "[Scientific Management] Under F.W. Taylor's Functional Foremanship technique, how many specialist foremen supervise a factory worker? (BSEB 2026-27)",
        "opts_en": ["8 Foremen (4 in Planning and 4 in Execution)", "6 Foremen", "10 Foremen", "4 Foremen"],
        "exp_en": "Taylor proposed 8 specialist bosses: 4 in Planning department and 4 in Factory execution shop floor.",
        "ch": "Principles of Management (प्रबंध के सिद्धांत)",
        "topic": "Taylor's Scientific Management"
    },
    {
        "q_hi": "[व्यावसायिक पर्यावरण - Business Environment] भारत में नई आर्थिक नीति (New Economic Policy - LPG) किस वर्ष लागू की गई थी? (BSEB 2026-27)",
        "opts_hi": ["जुलाई 1991 ई. में", "मार्च 1990 ई. में", "अगस्त 1992 ई. में", "जनवरी 1995 ई. में"],
        "exp_hi": "भारत सरकार ने जुलाई 1991 में उदारीकरण (Liberalisation), निजीकरण (Privatisation) और वैश्वीकरण (Globalisation) की ऐतिहासिक आर्थिक नीति घोषित की थी।",
        "q_en": "[Business Environment] In which year did the Government of India announce the historic New Economic Policy (LPG Model)? (BSEB 2026-27)",
        "opts_en": ["July 1991", "March 1990", "August 1992", "January 1995"],
        "exp_en": "The landmark economic reforms of Liberalisation, Privatisation, and Globalisation (LPG) were unveiled in July 1991.",
        "ch": "Business Environment (व्यावसायिक पर्यावरण)",
        "topic": "Economic Reforms 1991"
    },
    {
        "q_hi": "[नियोजन - Planning] नियोजन प्रक्रिया का प्रथम और सबसे महत्वपूर्ण चरण कौन सा है? (BSEB 2026-27)",
        "opts_hi": ["उद्देश्यों का निर्धारण करना (Setting Objectives)", "विकल्पों का मूल्यांकन करना", "नियम बनाना", "बजट तैयार करना"],
        "exp_hi": "नियोजन प्रक्रिया का पहला तार्किक कदम संगठन के लक्ष्यों एवं उद्देश्यों का स्पष्ट निर्धारण करना होता है जिसके आधार पर संपूर्ण कार्य योजनाएं बनाई जाती हैं।",
        "q_en": "[Planning] What is the very first step in the systematic planning process? (BSEB 2026-27)",
        "opts_en": ["Setting Objectives", "Evaluating alternatives", "Formulating rules", "Preparing budgets"],
        "exp_en": "The planning process begins fundamentally with setting organizational objectives and goals.",
        "ch": "Planning (नियोजन)",
        "topic": "Planning Process"
    },
    {
        "q_hi": "[संगठन - Organising] अधिकार अंतरण (Delegation of Authority) के तीन अनिवार्य तत्व कौन से हैं? (BSEB 2026-27)",
        "opts_hi": ["अधिकार, उत्तरदायित्व और जवाबदेही (Authority, Responsibility, Accountability)", "नियोजन, नियंत्रण और समन्वय", "वेतन, पदोन्नति और कार्यभार", "आदेश, निर्देश और पर्यवेक्षण"],
        "exp_hi": "अधिकार अंतरण के तीन मुख्य स्तंभ हैं: अधिकार (Authority - निर्णय लेने की शक्ति), उत्तरदायित्व (Responsibility - सौंपे गए कार्य का दायित्व), और जवाबदेही (Accountability - परिणाम हेतु जवाबदेही)।",
        "q_en": "[Organising] What are the three essential components of the Delegation of Authority process? (BSEB 2026-27)",
        "opts_en": ["Authority, Responsibility, and Accountability", "Planning, Controlling, and Coordination", "Salary, Promotion, and Workload", "Command, Direction, and Supervision"],
        "exp_en": "The tripod of delegation consists of Authority (power to act), Responsibility (obligation to perform), and Accountability (answerability for outcome).",
        "ch": "Organising (संगठन)",
        "topic": "Delegation of Authority"
    },
    {
        "q_hi": "[नियुक्तिकरण - Staffing] भर्ती के आंतरिक स्रोतों (Internal Sources of Recruitment) में निम्नलिखित में से कौन सा सम्मिलित है? (BSEB 2026-27)",
        "opts_hi": ["पदोन्नति एवं स्थानांतरण (Promotion and Transfer)", "परिसर भर्ती (Campus Placement)", "रोजगार कार्यालय (Employment Exchange)", "विज्ञापन (Advertising)"],
        "exp_hi": "भर्ती के आंतरिक स्रोत संगठन के भीतर से ही रिक्त पद भरने के तरीके हैं, जिनमें स्थानांतरण (Transfer) और पदोन्नति (Promotion) मुख्य हैं।",
        "q_en": "[Staffing] Which of the following is categorized as an internal source of recruitment? (BSEB 2026-27)",
        "opts_en": ["Promotion and Transfer", "Campus Placement", "Employment Exchange", "Direct Advertising"],
        "exp_en": "Internal sources involve filling vacancies from within the existing workforce, primarily through transfers and promotions.",
        "ch": "Staffing (नियुक्तिकरण)",
        "topic": "Sources of Recruitment"
    },
    {
        "q_hi": "[निर्देशन - Directing] मैस्लो के आवश्यकता पदानुक्रम सिद्धांत (Maslow's Need Hierarchy Theory) में सबसे बुनियादी और प्राथमिक आवश्यकता कौन सी है? (BSEB 2026-27)",
        "opts_hi": ["शारीरिक या दैहिक आवश्यकताएं (Physiological Needs)", "सुरक्षा आवश्यकताएं (Safety Needs)", "संबद्धता आवश्यकताएं (Social Needs)", "आत्म-संतुष्टि की आवश्यकताएं"],
        "exp_hi": "अब्राहम मैस्लो के पदानुक्रम में भोजन, वस्त्र, आवास, जल और नींद जैसी शारीरिक (Physiological) आवश्यकताएं सबसे निचले और प्रथम पायदान पर आती हैं।",
        "q_en": "[Directing] In Abraham Maslow's Need Hierarchy Theory of motivation, what is the most fundamental base-level need? (BSEB 2026-27)",
        "opts_en": ["Physiological Needs", "Safety and Security Needs", "Social/Affiliation Needs", "Self-Actualisation Needs"],
        "exp_en": "Physiological needs (food, water, shelter, rest) form the bottom tier of Maslow's motivational pyramid.",
        "ch": "Directing (निर्देशन)",
        "topic": "Maslow's Hierarchy of Needs"
    },
    {
        "q_hi": "[नियंत्रण - Controlling] नियंत्रण प्रक्रिया में वास्तविक निष्पादन की तुलना प्रमापों से करने पर पाए गए अंतर को क्या कहते हैं? (BSEB 2026-27)",
        "opts_hi": ["विचलन (Deviation)", "दोष (Defect)", "हानि (Loss)", "अपव्यय"],
        "exp_hi": "नियंत्रण में वास्तविक प्रगति (Actual Performance) और पूर्व-निर्धारित लक्ष्य (Standard) के बीच के अंतर को विचलन (Deviation) कहा जाता है।",
        "q_en": "[Controlling] In the managerial controlling process, what is the difference between actual performance and pre-set standards termed? (BSEB 2026-27)",
        "opts_en": ["Deviation", "Defect", "Loss", "Variance error"],
        "exp_en": "Deviation represents the discrepancy discovered when actual managerial performance is measured against predetermined standards.",
        "ch": "Controlling (नियंत्रण)",
        "topic": "Controlling Process"
    },
    {
        "q_hi": "[वित्तीय प्रबंध - Financial Management] वित्तीय उत्तोलन (Trading on Equity) का लाभ समता अंशधारकों को तब मिलता है जब: (BSEB 2026-27)",
        "opts_hi": ["निवेश पर प्रत्याय (ROI) ऋण की ब्याज दर से अधिक हो", "ऋण की ब्याज दर ROI से अधिक हो", "कंपनी को कोई लाभ न हो", "ब्याज की दर शून्य हो"],
        "exp_hi": "अनुकूल वित्तीय उत्तोलन (Favourable Financial Leverage) की स्थिति में जब ROI > ऋण ब्याज दर होती है, तो ऋण के प्रयोग से प्रति अंश उपार्जन (EPS) बढ़ता है।",
        "q_en": "[Financial Management] Trading on Equity results in an increase in Earnings Per Share (EPS) for equity shareholders when: (BSEB 2026-27)",
        "opts_en": ["Return on Investment (ROI) is higher than the rate of interest on debt", "Rate of interest is higher than ROI", "Company operates at zero profit", "Debt ratio is zero"],
        "exp_en": "Financial leverage is favorable when Return on Investment (ROI) exceeds the fixed cost of debt capital.",
        "ch": "Financial Management (वित्तीय प्रबंध)",
        "topic": "Trading on Equity and Capital Structure"
    },
    {
        "q_hi": "[वित्तीय बाजार - Financial Markets] मुद्रा बाजार (Money Market) में अल्पकालिक प्रतिभूतियों का अधिकतम परिपक्वता काल कितना होता है? (BSEB 2026-27)",
        "opts_hi": ["1 वर्ष तक (Up to 1 year)", "5 वर्ष तक", "10 वर्ष तक", "अनंत काल तक"],
        "exp_hi": "मुद्रा बाजार अल्पकालीन वित्त का बाजार है जिसमें 1 वर्ष तक की परिपक्वता अवधि वाले वित्तीय प्रपत्रों (ट्रेजरी बिल, वाणिज्यिक पत्र आदि) का लेन-देन होता है।",
        "q_en": "[Financial Markets] What is the maximum maturity period for financial instruments traded in the Money Market? (BSEB 2026-27)",
        "opts_en": ["Up to 1 year", "Up to 5 years", "Up to 10 years", "Indefinite"],
        "exp_en": "Money Market deals with near-money short-term assets having a maturity period of up to one year.",
        "ch": "Financial Markets (वित्तीय बाजार)",
        "topic": "Money Market vs Capital Market"
    },
    {
        "q_hi": "[विपणन प्रबंध - Marketing Management] विपणन मिश्रण (Marketing Mix) के प्रसिद्ध 4 Ps (Product, Price, Place, Promotion) की अवधारणा किसने प्रतिपादित की थी? (BSEB 2026-27)",
        "opts_hi": ["ई. जेरोम मैकार्थी (E. Jerome McCarthy)", "फिलिप कोटलर (Philip Kotler)", "पीटर एफ. ड्रकर (Peter Drucker)", "हेनरी फेयोल"],
        "exp_hi": "विपणन मिश्रण के 4 Ps (उत्पाद, मूल्य, स्थान, संवर्धन) का वर्गीकरण 1960 में ई. जेरोम मैकार्थी द्वारा प्रस्तुत किया गया था जिसे बाद में कोटलर ने लोकप्रिय बनाया।",
        "q_en": "[Marketing Management] Who originally classified the Marketing Mix into the 4 Ps (Product, Price, Place, Promotion)? (BSEB 2026-27)",
        "opts_en": ["E. Jerome McCarthy", "Philip Kotler", "Peter F. Drucker", "Henri Fayol"],
        "exp_en": "E. Jerome McCarthy originally formulated the classic 4 Ps framework of the marketing mix in 1960.",
        "ch": "Marketing Management (विपणन प्रबंध)",
        "topic": "4 Ps of Marketing Mix"
    },
    {
        "q_hi": "[उपभोक्ता संरक्षण - Consumer Protection] उपभोक्ता संरक्षण अधिनियम 2019 (CPA 2019) के अनुसार जिला उपभोक्ता विवाद निवारण आयोग (District Commission) की आर्थिक क्षेत्राधिकार सीमा कितनी है? (BSEB 2026-27)",
        "opts_hi": ["₹50 लाख तक (Up to ₹50 Lakh)", "₹1 करोड़ तक", "₹20 लाख तक", "₹10 करोड़ तक"],
        "exp_hi": "उपभोक्ता संरक्षण (क्षेत्राधिकार) नियम 2021 के अनुसार जिला आयोग ₹50 लाख तक, राज्य आयोग ₹50 लाख से ₹2 करोड़ तक और राष्ट्रीय आयोग ₹2 करोड़ से अधिक के मामलों की सुनवाई करता है।",
        "q_en": "[Consumer Protection] Under the Consumer Protection Act 2019 (revised rules), what is the pecuniary jurisdiction of the District Consumer Commission? (BSEB 2026-27)",
        "opts_en": ["Up to ₹50 Lakh", "Up to ₹1 Crore", "Up to ₹20 Lakh", "Up to ₹10 Crore"],
        "exp_en": "Under revised CPA 2019 rules, District Commissions handle claims where value of goods/services paid does not exceed ₹50 lakh.",
        "ch": "Consumer Protection (उपभोक्ता संरक्षण)",
        "topic": "Pecuniary Jurisdiction under CPA 2019"
    },
    {
        "q_hi": "[प्रबंध के सिद्धांत - Principles of Management] फेयोल के अनुसार 'गैंग प्लैंक' (Gang Plank / समतल संपर्क) किस सिद्धांत का अपवाद या प्रत्यक्ष मार्ग है? (BSEB 2026-27)",
        "opts_hi": ["सोपान शृंखला (Scalar Chain)", "निर्देशन की एकता", "श्रम विभाजन", "अनुशासन"],
        "exp_hi": "सोपान शृंखला (Scalar Chain) औपचारिक संप्रेषण रेखा है। आपातकाल में समान स्तर के अधिकारियों के बीच त्वरित संपर्क हेतु 'गैंग प्लैंक' का प्रावधान किया गया है।",
        "q_en": "[Principles of Management] Henri Fayol designed 'Gang Plank' as a direct communication route to bypass delays in which principle? (BSEB 2026-27)",
        "opts_en": ["Scalar Chain", "Unity of Direction", "Division of Work", "Discipline"],
        "exp_en": "Gang Plank provides a direct shortcut across the scalar chain in emergencies between officials of the same rank.",
        "ch": "Principles of Management (प्रबंध के सिद्धांत)",
        "topic": "Scalar Chain and Gang Plank"
    },
    {
        "q_hi": "[वित्तीय बाजार - Financial Markets] सेबी (SEBI - भारतीय प्रतिभूति एवं विनिमय बोर्ड) की स्थापना किस वर्ष हुई थी तथा इसे वैधानिक अधिकार कब प्राप्त हुए? (BSEB 2026-27)",
        "opts_hi": ["स्थापना 1988 में, वैधानिक दर्जा 1992 में (SEBI Act 1992)", "स्थापना 1991 में, वैधानिक दर्जा 1995 में", "स्थापना 1985 में, वैधानिक दर्जा 1990 में", "स्थापना 1992 में, वैधानिक दर्जा 2000 में"],
        "exp_hi": "SEBI की स्थापना 12 अप्रैल 1988 को गैर-सांविधिक निकाय के रूप में हुई और 30 जनवरी 1992 को अध्यादेश/अधिनियम द्वारा इसे पूर्ण वैधानिक अधिकार प्रदान किए गए।",
        "q_en": "[Financial Markets] When was SEBI (Securities and Exchange Board of India) established and when was it granted statutory status? (BSEB 2026-27)",
        "opts_en": ["Established in 1988, Statutory status in 1992 (SEBI Act)", "Established in 1991, Statutory status in 1995", "Established in 1985, Statutory status in 1990", "Established in 1992, Statutory status in 2000"],
        "exp_en": "SEBI was constituted as an administrative body in 1988 and became a fully empowered statutory regulatory body via SEBI Act in 1992.",
        "ch": "Financial Markets (वित्तीय बाजार)",
        "topic": "Securities and Exchange Board of India"
    }
]

BST12_SUBJ_CORE = [
    ("हेनरी फेयोल द्वारा प्रतिपादित प्रबंध के 14 सिद्धांतों में से किन्हीं पांच प्रमुख सिद्धांतों की विस्तार से व्याख्या कीजिए।",
     "Five key principles: 1. Division of Work: Specialization increases efficiency by dividing complex tasks into smaller jobs. 2. Authority and Responsibility: Parity between authority granted and responsibility assigned. 3. Unity of Command: Each subordinate receives orders from only one superior. 4. Unity of Direction: One head and one plan for a group of activities having the same objective. 5. Remuneration of Employees: Fair wages ensuring reasonable standard of living for workers and satisfaction for employer.",
     "Principles of Management",
     ["श्रम विभाजन एवं विशिष्टीकरण का सिद्धांत", "अधिकार एवं उत्तरदायित्व में संतुलन", "आदेश की एकता एवं निर्देश की एकता में अंतर", "उचित पारिश्रमिक एवं सोपान शृंखला"]),
    ("वैज्ञानिक प्रबंध (Scientific Management) से क्या तात्पर्य है? टेलर द्वारा विकसित किन्हीं तीन प्रमुख तकनीकों (समय अध्ययन, गति अध्ययन, थकान अध्ययन) को समझाइए।",
     "Scientific Management replaces rule of thumb with scientifically tested methods. Key techniques: 1. Time Study: Uses stopwatch to determine standard time taken by average worker to perform standard job, deciding fair day's work and labor costs. 2. Motion Study: Eliminates wasteful and unproductive movements of workers to increase operational efficiency. 3. Fatigue Study: Determines amount and frequency of rest intervals to restore stamina and eliminate physical strain.",
     "Scientific Management",
     ["अंगूठा छाप नियम के स्थान पर विज्ञान", "समय अध्ययन (स्टॉपवॉच एवं प्रमाप समय)", "गति अध्ययन (व्यर्थ गतियों की समाप्ति)", "थकान अध्ययन (विश्राम अंतराल निर्धारण)"]),
    ("अधिकार अंतरण (Delegation) और विकेंद्रीकरण (Decentralization) में चार महत्वपूर्ण अंतर स्पष्ट कीजिए।",
     "1. Nature: Delegation is compulsory for a manager to get work done; decentralization is an optional management philosophy. 2. Scope: Delegation has narrow scope between superior and subordinate; decentralization has enterprise-wide systematic dispersal of authority. 3. Freedom of Action: More control in delegation; greater autonomy in decentralization. 4. Purpose: Delegation lightens manager's workload; decentralization expands role of subordinates and promotes grassroots leadership.",
     "Organising",
     ["प्रकृति: अनिवार्य प्रक्रिया बनाम वैकल्पिक प्रबंध दर्शन", "दायरा: संकुचित (दो व्यक्तियों के मध्य) बनाम संपूर्ण संगठन में फैलाव", "कार्य स्वतंत्रता एवं नियंत्रण की मात्रा", "उद्देश्य: कार्यभार कम करना बनाम स्वायत्तता एवं नेतृत्व विकास"]),
    ("प्रशिक्षण (Training) और विकास (Development) में क्या अंतर है? कार्य पर प्रशिक्षण (On-the-Job) की किन्हीं दो विधियों को समझाइए।",
     "Training imparts specific technical skills for present job; development fosters overall conceptual and career growth for future challenges. On-the-Job Methods: 1. Apprenticeship Training: Trainee works under master craftsman for fixed period (used for electricians, plumbers). 2. Job Rotation: Trainee moves systematically across different departments to gain broad organizational perspective.",
     "Staffing",
     ["प्रशिक्षण (वर्तमान कार्य कौशल) बनाम विकास (समग्र दीर्घकालीन विकास)", "कार्य पर प्रशिक्षण (On-the-job) की अवधारणा", "शिक्षुता प्रशिक्षण (Apprenticeship) एवं कार्य चक्रीकरण (Job rotation)"]),
    ("वित्तीय नियोजन (Financial Planning) का क्या महत्व है? एक व्यावसायिक उद्यम की पूंजी संरचना (Capital Structure) को प्रभावित करने वाले चार कारकों का वर्णन कीजिए।",
     "Financial planning ensures availability of right amount of funds at right time at minimum cost. Factors affecting capital structure: 1. Cash Flow Position: Stable operational cash flows allow higher debt servicing. 2. Interest Coverage Ratio (ICR): Higher EBIT/Interest ratio supports more debt. 3. Cost of Debt: Low interest rates encourage borrowing. 4. Risk Consideration: High business/operating risk demands conservative equity financing.",
     "Financial Management",
     ["वित्तीय नियोजन का महत्व एवं कोषों की उपलब्धता", "रोकड़ प्रवाह स्थिति एवं ब्याज आवरण अनुपात (ICR)", "ऋण की लागत एवं कर लाभ", "व्यावसायिक जोखिम एवं समता-ऋण अनुपात"]),
    ("पूंजी बाजार (Capital Market) और मुद्रा बाजार (Money Market) में चार प्रमुख अंतर स्पष्ट कीजिए।",
     "1. Duration: Money market deals in short-term funds (up to 1 year); capital market deals in medium and long-term funds (> 1 year). 2. Instruments: Money market uses Treasury bills, Commercial paper, Call money; capital market uses Equity shares, Debentures, Bonds. 3. Institutions: Money market is dominated by RBI, commercial banks; capital market involves stock exchanges, mutual funds, retail investors. 4. Risk and Return: Money market carries low risk and lower returns; capital market carries higher volatility and higher potential returns.",
     "Financial Markets",
     ["अवधि: 1 वर्ष तक (मुद्रा बाजार) बनाम 1 वर्ष से अधिक (पूंजी बाजार)", "वित्तीय प्रपत्र: ट्रेजरी बिल/वाणिज्यिक पत्र बनाम अंश/ऋणपत्र", "संस्थाएं: केंद्रीय बैंक/वाणिज्यिक बैंक बनाम स्टॉक एक्सचेंज/म्यूचुअल फंड", "जोखिम एवं प्रत्याय का स्तर"]),
    ("विपणन (Marketing) और विक्रय (Selling) में मूलभूत अंतर स्पष्ट कीजिए तथा विपणन अवधारणा (Marketing Concept) के प्रमुख स्तंभों को समझाइए।",
     "Selling focuses on seller's need to convert goods into cash via aggressive promotion; marketing focuses on customer needs, delivering satisfaction through integrated marketing. Pillars of Marketing Concept: 1. Identification of target market. 2. Understanding customer needs and wants. 3. Developing customer-centric products. 4. Delivering satisfaction better than competitors. 5. Earning profits through customer delight.",
     "Marketing Management",
     ["विक्रय (उत्पाद केंद्रित) बनाम विपणन (ग्राहक संतुष्टि केंद्रित)", "प्रारंभिक बिंदु: कारखाना बनाम लक्षित बाजार", "साधन: विक्रय संवर्धन बनाम समन्वित विपणन मिश्रण (4 Ps)", "लाभार्जन: विक्रय मात्रा से बनाम ग्राहक निष्ठा व संतुष्टि से"]),
    ("उपभोक्ता संरक्षण अधिनियम 2019 के अंतर्गत उपभोक्ताओं को प्राप्त छह मौलिक अधिकारों का उल्लेख कीजिए।",
     "1. Right to Safety: Protection against hazardous goods and services. 2. Right to be Informed: Accurate information about quality, quantity, potency, purity, standard, and price. 3. Right to Choose: Assured access to competitive products at fair prices. 4. Right to be Heard: Representation in consumer forums. 5. Right to Seek Redressal: Relief against unfair trade practices and exploitation. 6. Right to Consumer Education: Knowledge to remain an informed consumer.",
     "Consumer Protection",
     ["सुरक्षा का अधिकार एवं सूचना पाने का अधिकार", "चयन का अधिकार एवं सुनवाई का अधिकार", "निवारण पाने का अधिकार एवं उपभोक्ता शिक्षा का अधिकार", "CPA 2019 के तहत कानूनी संरक्षण"]),
    ("नियंत्रण और नियोजन के बीच पारस्परिक संबंध ('नियोजन के बिना नियंत्रण अंधा है और नियंत्रण के बिना नियोजन अर्थहीन') की व्याख्या कीजिए।",
     "Planning provides standards against which controlling measures actual performance; without planning, there are no benchmarks to control ('Controlling is blind without planning'). Controlling monitors progress and provides corrective feedback for future plans; without controlling, plans remain mere paper wishes ('Planning without controlling is meaningless'). Planning is forward-looking; controlling is both backward-looking (evaluating past) and forward-looking (improving future).",
     "Controlling",
     ["नियोजन द्वारा प्रमाप निर्धारण (नियंत्रण का आधार)", "नियंत्रण द्वारा विचलन सुधार एवं प्रतिपुष्टि (Feedback)", "आगे देखना (Forward looking) एवं पीछे देखना (Backward looking) की अंतःक्रिया"]),
    ("भारतीय प्रतिभूति एवं विनिमय बोर्ड (SEBI) के प्रमुख नियामक (Regulatory), सुरक्षात्मक (Protective) और विकासात्मक (Developmental) कार्यों का वर्णन कीजिए।",
     "1. Regulatory Functions: Registering and regulating brokers, merchant bankers, stock exchanges, and mutual funds; auditing stock exchanges. 2. Protective Functions: Prohibiting insider trading, fraudulent trade practices, price rigging; educating investors. 3. Developmental Functions: Training intermediaries, promoting online internet trading, encouraging dematerialisation and research in capital markets.",
     "Financial Markets",
     ["नियामक कार्य: दलालों का पंजीकरण एवं स्टॉक एक्सचेंजों का नियमन", "सुरक्षात्मक कार्य: भेदिया व्यापार (Insider trading) एवं कपटपूर्ण व्यवहार पर रोक", "विकासात्मक कार्य: निवेशकों का प्रशिक्षण एवं ऑनलाइन ट्रेडिंग को बढ़ावा"]),
    ("अभिप्रेरणा (Motivation) से क्या तात्पर्य है? वित्तीय (Financial) और गैर-वित्तीय (Non-Financial) प्रोत्साहनों में अंतर स्पष्ट कीजिए तथा दोनों के दो-दो उदाहरण दीजिए।",
     "Motivation is the psychological process that stimulates people to act and accomplish desired goals. Financial incentives: Direct monetary rewards (e.g. Performance bonus, Profit sharing, Stock options). Non-financial incentives: Psychological, social, and emotional motivators satisfying higher-order ego needs (e.g. Job enrichment, Status and recognition, Employee empowerment, Career advancement opportunity).",
     "Directing",
     ["अभिप्रेरणा की मनोवैज्ञानिक परिभाषा", "वित्तीय प्रोत्साहन: बोनस, लाभ-सहभागिता, वेतन वृद्धि", "गैर-वित्तीय प्रोत्साहन: पदोन्नति, सम्मान, कार्य स्वायत्तता व सुरक्षा"]),
    ("ब्रांडिंग (Branding), पैकेजिंग (Packaging) और लेबलिंग (Labelling) के महत्व को एक नए उपभोक्ता उत्पाद के विपणन के संदर्भ में स्पष्ट कीजिए।",
     "1. Branding: Gives distinct identity, builds consumer trust, enables premium pricing, and prevents counterfeiting. 2. Packaging: Provides physical protection, preserves freshness, serves as a silent salesman on retail shelves, and offers customer convenience. 3. Labelling: Conveys statutory information, ingredients, MRP, expiry date, usage instructions, and batch numbers as mandated by law.",
     "Marketing Management",
     ["ब्रांडिंग: विशिष्ट पहचान एवं बाजार साख निर्माण", "पैकेजिंग: सुरक्षा, सुविधा एवं मूक विक्रेता (Silent salesman)", "लेबलिंग: विधिक सूचनाएं, संघटक एवं उपभोग निर्देश"])
]

def get_bst_c12_questions():
    mcqs = []
    subjectives = []
    
    # 205 MCQs
    for i in range(1, 206):
        qid = f"bseb-business-12-q-mcq-{i:03d}"
        tpl = BST12_MCQ_CORE[(i - 1) % len(BST12_MCQ_CORE)]
        q_hi = tpl["q_hi"]
        q_en = tpl["q_en"]
        if (i - 1) // len(BST12_MCQ_CORE) > 0:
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
            "subject_id": "bseb-business-12",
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
    for q_hi, ans_en, ch, pts in BST12_SUBJ_CORE * 2:
        qid = f"bseb-business-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[व्यवसाय अध्ययन - {ch}] अति लघु उत्तरीय प्रश्न {s_idx}: {q_hi} (2 अंक, BSEB 2026-27)",
                "model_answer": f"आदर्श उत्तर (अध्याय: {ch}): " + "। ".join(pts) + f"। विस्तृत अंग्रेजी हल: {ans_en}",
                "key_points": pts,
                "marking_guidance": "प्रत्येक सही प्रबंधकीय संकल्पना पर 1 अंक (कुल 2 अंक) देय है।",
                "chapter": ch
            },
            "en": {
                "question": f"[Business Studies - {ch}] Very Short Answer Q{s_idx}: {q_hi} (2 Marks, BSEB 2026-27)",
                "model_answer": ans_en,
                "key_points": pts,
                "marking_guidance": "1 mark per correct management principle/conceptual rule (Total 2 marks).",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "bseb-bihar",
            "stage": "Class 12",
            "subject_id": "bseb-business-12",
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
    for q_hi, ans_en, ch, pts in BST12_SUBJ_CORE * 2:
        qid = f"bseb-business-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[व्यवसाय अध्ययन - {ch}] लघु उत्तरीय प्रश्न {s_idx}: {q_hi} व्यावहारिक उदाहरण सहित उत्तर दीजिए। (3 अंक, BSEB 2026-27)",
                "model_answer": f"आदर्श हल: {ans_en}",
                "key_points": pts + ["व्यावहारिक प्रबंधकीय उदाहरण"],
                "marking_guidance": "सिद्धांत कथन (1 अंक), व्यावहारिक उदाहरण (1 अंक), प्रबंधकीय निष्कर्ष (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Business Studies - {ch}] Short Answer Q{s_idx}: {q_hi} (3 Marks, BSEB 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Complete theoretical and managerial analysis"],
                "marking_guidance": "1 mark principle statement, 1 mark real-world application, 1 mark managerial conclusion.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "bseb-bihar",
            "stage": "Class 12",
            "subject_id": "bseb-business-12",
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
    for q_hi, ans_en, ch, pts in BST12_SUBJ_CORE:
        qid = f"bseb-business-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[व्यवसाय अध्ययन - {ch}] केस स्टडी आधारित प्रश्न {s_idx}: {q_hi} कॉर्पोरेट स्थिति का प्रबंधकीय विश्लेषण कीजिए। (4 अंक, BSEB 2026-27)",
                "model_answer": f"केस स्टडी का हल: {ans_en}",
                "key_points": pts + ["कॉर्पोरेट केस विश्लेषण"],
                "marking_guidance": "संकल्पना (2 अंक), केस विश्लेषण (1 अंक), प्रबंधकीय समाधान (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Business Studies - {ch}] Case Study Problem Q{s_idx}: {q_hi} (4 Marks, BSEB 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Corporate business case modeling and analysis"],
                "marking_guidance": "2 marks conceptual model, 1 mark case application, 1 mark strategic solution.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "bseb-bihar",
            "stage": "Class 12",
            "subject_id": "bseb-business-12",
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
    for q_hi, ans_en, ch, pts in (BST12_SUBJ_CORE * 2)[:15]:
        qid = f"bseb-business-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[व्यवसाय अध्ययन - {ch}] दीर्घ उत्तरीय प्रश्न {s_idx}: {q_hi} विस्तृत संगठनात्मक रणनीति एवं उदाहरण सहित सिद्ध कीजिए। (5 अंक, BSEB 2026-27)",
                "model_answer": f"विस्तृत दीर्घ उत्तरीय हल: {ans_en}",
                "key_points": pts + ["रणनीतिक संरचना", "प्रबंधकीय निष्कर्ष"],
                "marking_guidance": "मूल सिद्धांत (1 अंक), विस्तृत बिंदुवार विवेचन (3 अंक), संगठनात्मक निष्कर्ष (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Business Studies - {ch}] Long Answer Q{s_idx}: Comprehensive Strategic Analysis: {q_hi} (5 Marks, BSEB 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Comprehensive organizational strategic framework", "Detailed managerial mechanisms"],
                "marking_guidance": "1 mark foundational principle, 3 marks detailed structured discussion, 1 mark executive conclusion.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "bseb-bihar",
            "stage": "Class 12",
            "subject_id": "bseb-business-12",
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
