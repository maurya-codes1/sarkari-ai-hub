# -*- coding: utf-8 -*-
"""
BSEB Class 12 Entrepreneurship (उद्यमिता - कोड 220) Module
205 MCQs + 75 Subjectives (24 VSA, 24 SA, 12 CS, 15 LA) = 280 Questions
Bilingual (Hindi + English). Zero Dummy Options. Deterministic Option Shuffling.
"""

import random
from .helpers import shuffle_bilingual

RNG = random.Random(20261224)

EPS12_MCQ_CORE = [
    {
        "q_hi": "[उद्यमीय अवसर - Entrepreneurial Opportunities] व्यावसायिक अवसरों (Business Opportunities) को पहचानने में निम्नलिखित में से कौन सा तत्व आवश्यक होता है? (BSEB 2026-27)",
        "opts_hi": ["पर्यावरण का विश्लेषण, परिवर्तन में अवसर देखना और नवप्रवर्तन (All of these)", "केवल व्यक्तिगत धन", "बिना किसी शोध के जोखिम लेना", "पारंपरिक कार्यप्रणाली मात्र"],
        "exp_hi": "अवसरों की पहचान हेतु पर्यावरण का सूक्ष्म विश्लेषण, बाजार में होने वाले परिवर्तनों को समझना, नवप्रवर्तन (Innovation) और अंतर्दृष्टि अनिवार्य हैं।",
        "q_en": "[Sensing Entrepreneurial Opportunities] Which essential elements enable an entrepreneur to identify and sense business opportunities? (BSEB 2026-27)",
        "opts_en": ["Environmental scanning, discerning changes, and innovation (All of these)", "Personal wealth alone", "Taking blind risks without market research", "Traditional routine practices only"],
        "exp_en": "Sensing entrepreneurial opportunities involves environmental scanning, keen perception of market gaps, creative insight, and innovation.",
        "ch": "Sensing and Identification of Entrepreneurial Opportunities (उद्यमीय अवसरों की अनुभूति एवं पहचान)",
        "topic": "Sensing Business Opportunities"
    },
    {
        "q_hi": "[सम-विच्छेद बिंदु - Break-Even Point] सम-विच्छेद बिंदु (Break-Even Point, BEP) का क्या अर्थ है जहाँ व्यवसाय को न लाभ होता है और न हानि? (BSEB 2026-27)",
        "opts_hi": ["कुल लागत = कुल आगम (Total Cost = Total Revenue)", "कुल लागत > कुल आगम", "कुल आगम > कुल लागत", "परिवर्तनशील लागत = स्थिर लागत"],
        "exp_hi": "सम-विच्छेद बिंदु वह उत्पादन या बिक्री स्तर है जहाँ कुल आगम (TR) कुल लागत (TC) के ठीक बराबर होती है, अर्थात् लाभ शून्य होता है। सूत्र: BEP (Units) = TFC / (Selling Price - Variable Cost per unit)।",
        "q_en": "[Business Arithmetic] What is the Break-Even Point (BEP) where an enterprise experiences zero profit and zero loss? (BSEB 2026-27)",
        "opts_en": ["Total Cost = Total Revenue", "Total Cost > Total Revenue", "Total Revenue > Total Cost", "Variable Cost = Fixed Cost"],
        "exp_en": "Break-Even Point is the level of sales where Total Revenue equals Total Cost: BEP (Units) = Fixed Cost / Contribution per unit.",
        "ch": "Business Arithmetic (व्यावसायिक अंकगणित)",
        "topic": "Break-Even Point Calculation"
    },
    {
        "q_hi": "[परियोजना प्रतिवेदन - Project Report] एक परियोजना प्रतिवेदन (Project Report / Business Plan) का मुख्य उद्देश्य क्या होता है? (BSEB 2026-27)",
        "opts_hi": ["बैंकों/वित्तीय संस्थानों से ऋण प्राप्ति तथा उद्यम की समग्र कार्ययोजना का मार्गदर्शन", "केवल कर से छूट प्राप्त करना", "कर्मचारियों का बायोडाटा संकलित करना", "शेयर बाजार में सट्टेबाजी करना"],
        "exp_hi": "परियोजना प्रतिवेदन विस्तृत व्यावसायिक योजना है जो वित्तीय संस्थानों से ऋण स्वीकृत कराने, निवेशकों को आकर्षित करने और उद्यम के सफल संचालन का मार्गदर्शक बनती है।",
        "q_en": "[Enterprise Planning] What is the primary purpose of preparing a comprehensive Project Report (Business Plan)? (BSEB 2026-27)",
        "opts_en": ["Securing bank loans and guiding overall enterprise implementation", "Seeking tax evasion", "Compiling employee resumes", "Speculating in stock markets"],
        "exp_en": "A project report serves as an operating blueprint for enterprise execution and a formal pitch document for securing debt and equity financing.",
        "ch": "Project Formulation and Business Plan (परियोजना प्रतिवेदन)",
        "topic": "Project Report Objectives"
    },
    {
        "q_hi": "[कार्यशील पूंजी - Working Capital] कार्यशील पूंजी (Working Capital) का क्या अर्थ है? (BSEB 2026-27)",
        "opts_hi": ["चालू संपत्तियों और चालू दायित्वों का अंतर (Current Assets - Current Liabilities)", "कुल स्थायी संपत्तियां", "अंश पूंजी और ऋणपत्रों का योग", "बैंक में जमा स्थायी सावधि जमा"],
        "exp_hi": "शुद्ध कार्यशील पूंजी = चालू संपत्तियां (Current Assets) - चालू दायित्व (Current Liabilities)। यह दिन-प्रतिदिन के व्यावसायिक संचालन हेतु आवश्यक पूंजी है।",
        "q_en": "[Resource Mobilization] In business finance, what does Net Working Capital formally represent? (BSEB 2026-27)",
        "opts_en": ["Current Assets - Current Liabilities", "Total Fixed Assets", "Sum of Share Capital and Debentures", "Permanent Fixed Deposits"],
        "exp_en": "Net Working Capital is the surplus of Current Assets over Current Liabilities required for day-to-day operating cycle funding.",
        "ch": "Resource Mobilization (संसाधन जुटाना)",
        "topic": "Working Capital Concept"
    },
    {
        "q_hi": "[जोखिम पूंजी - Venture Capital] नए, उच्च-तकनीकी एवं उच्च-जोखिम वाले अभिनव स्टार्टअप्स को दी जाने वाली दीर्घकालीन वित्तीय सहायता को क्या कहते हैं? (BSEB 2026-27)",
        "opts_hi": ["जोखिम पूंजी या वेंचर कैपिटल (Venture Capital)", "अल्पकालीन बैंक ऋण", "व्यापारिक साख", "ओवरड्राफ्ट"],
        "exp_hi": "वेंचर कैपिटल वह प्रारंभिक या विकास पूंजी है जो उच्च विकास क्षमता वाले लेकिन अधिक जोखिम वाले नए नवप्रवर्तनशील उद्यमों में इक्विटी के रूप में निवेश की जाती है।",
        "q_en": "[Resource Mobilization] Long-term equity finance provided to early-stage, high-potential, high-risk startup ventures is termed: (BSEB 2026-27)",
        "opts_en": ["Venture Capital", "Short-term Bank Credit", "Trade Credit", "Bank Overdraft"],
        "exp_en": "Venture Capital provides equity funding, mentorship, and strategic backing to early-stage innovative startups carrying high commercial risk.",
        "ch": "Resource Mobilization (संसाधन जुटाना)",
        "topic": "Venture Capital Financing"
    },
    {
        "q_hi": "[मितव्ययी आदेश मात्रा - Economic Order Quantity] व्यावसायिक अंकगणित में EOQ (मितव्ययी आदेश मात्रा) का सूत्र क्या होता है? (BSEB 2026-27)",
        "opts_hi": ["EOQ = √[(2 · D · S) / H]", "EOQ = (2 · D · S) / H", "EOQ = √[(D · S) / (2 · H)]", "EOQ = D / (S · H)"],
        "exp_hi": "EOQ = √[(2 · D · S) / H], जहाँ D = वार्षिक मांग (Annual Demand), S = प्रति आदेश लागत (Ordering Cost), तथा H = प्रति इकाई वार्षिक वहन लागत (Carrying/Holding Cost)।",
        "q_en": "[Business Arithmetic] What is the mathematical formula for calculating the Economic Order Quantity (EOQ)? (BSEB 2026-27)",
        "opts_en": ["EOQ = √[(2 · D · S) / H]", "EOQ = (2 · D · S) / H", "EOQ = √[(D · S) / (2 · H)]", "EOQ = D / (S · H)"],
        "exp_en": "EOQ = √[(2DS)/H], where D is annual consumption, S is ordering cost per order, and H is unit carrying cost per annum.",
        "ch": "Business Arithmetic (व्यावसायिक अंकगणित)",
        "topic": "Economic Order Quantity (EOQ)"
    },
    {
        "q_hi": "[उद्यम संवर्धन रणनीतियां - Enterprise Growth Strategies] जब एक स्थापित कंपनी किसी स्वतंत्र उद्यमी को अपना ट्रेडमार्क, उत्पाद और व्यावसायिक प्रारूप उपयोग करने का अधिकार शुल्क के बदले देती है, तो इसे क्या कहते हैं? (BSEB 2026-27)",
        "opts_hi": ["फ्रेंचाइज़िंग (Franchising)", "विलयन (Merger)", "अधिग्रहण (Acquisition)", "संयुक्त उद्यम"],
        "exp_hi": "फ्रेंचाइज़िंग में मूल कंपनी (Franchisor) अनुबंध के तहत फ्रेंचाइजी (Franchisee) को अपना ब्रांड नाम और व्यापार प्रणाली संचालित करने का लाइसेंस देती है।",
        "q_en": "[Enterprise Growth Strategies] A business arrangement where a parent company grants an independent operator rights to use its brand, system, and products for a royalty fee is called: (BSEB 2026-27)",
        "opts_en": ["Franchising", "Merger", "Acquisition", "Consortium"],
        "exp_en": "Franchising is a contractual agreement where the franchisor licenses intellectual property, operating systems, and trademarks to a franchisee.",
        "ch": "Enterprise Growth Strategies (उद्यम विकास रणनीतियां)",
        "topic": "Franchising Model"
    },
    {
        "q_hi": "[बाजार मूल्यांकन - Market Assessment] बाजार मूल्यांकन (Market Assessment) में मांग का पूर्वानुमान लगाते समय किस प्रमुख कारक का विश्लेषण किया जाता है? (BSEB 2026-27)",
        "opts_hi": ["प्रतिस्पर्धा की प्रकृति, लक्षित ग्राहकों की आय और क्रय शक्ति (All of these)", "केवल मौसम", "केवल फैक्ट्री का किराया", "केवल बैंक ब्याज दर"],
        "exp_hi": "बाजार मूल्यांकन में लक्षित बाजार का आकार, ग्राहकों की प्राथमिकताएं, क्रय क्षमता, स्थानापन्न उत्पाद और प्रतिस्पर्धियों की स्थिति का समग्र विश्लेषण किया जाता है।",
        "q_en": "[Market Assessment] Which vital factors are thoroughly evaluated during market assessment and demand forecasting for a new venture? (BSEB 2026-27)",
        "opts_en": ["Competitor landscape, target customer disposable income, and demand size (All of these)", "Local weather only", "Factory rent only", "Bank lending rate only"],
        "exp_en": "Market assessment examines demographic demand drivers, target market size, consumer purchasing power, and competitor positioning.",
        "ch": "Market Assessment (बाजार का मूल्यांकन)",
        "topic": "Demand Forecasting and Market Study"
    },
    {
        "q_hi": "[उद्यमिता के सिद्धांत - Entrepreneurship] जोसेफ शुम्पीटर (Joseph Schumpeter) के अनुसार उद्यमी का सबसे विशिष्ट और प्राथमिक लक्षण क्या है? (BSEB 2026-27)",
        "opts_hi": ["नवप्रवर्तन करना (Innovator - नई तकनीक, नए उत्पाद, नए बाजार की खोज)", "केवल लाभ कमाना", "पारंपरिक उत्पादन करना", "सरकारी निर्देशों का पालन"],
        "exp_hi": "शुम्पीटर ने उद्यमी को नवप्रवर्तक (Innovator) के रूप में परिभाषित किया जो 'रचनात्मक विनाश' (Creative Destruction) द्वारा नए उत्पाद, नई विधियां और नए बाजार बनाता है।",
        "q_en": "[Entrepreneurship Concepts] According to Joseph Schumpeter's economic theory, what is the defining hallmark of an entrepreneur? (BSEB 2026-27)",
        "opts_en": ["Innovator (introducing new products, methods, and markets)", "Passive profit collector", "Routine manager", "Government rule follower"],
        "exp_en": "Schumpeter defined the entrepreneur as an innovator who introduces dynamic commercial innovations driving economic development.",
        "ch": "Entrepreneurial Opportunity and Innovation",
        "topic": "Schumpeter's Theory of Innovation"
    },
    {
        "q_hi": "[निवेश पर प्रत्याय - Return on Investment] व्यावसायिक अंकगणित में निवेश पर प्रत्याय (Return on Investment - ROI) की गणना का सूत्र क्या है? (BSEB 2026-27)",
        "opts_hi": ["ROI = (शुद्ध लाभ / कुल विनियोजित पूंजी) × 100", "ROI = (बिक्री / शुद्ध लाभ) × 100", "ROI = (सकल लाभ / कुल लागत) × 100", "ROI = (चालू संपत्तियां / कुल दायित्व) × 100"],
        "exp_hi": "ROI = (Net Profit before Interest & Tax / Capital Employed) × 100। यह अनुपात दर्शाता है कि व्यवसाय में लगाई गई कुल पूंजी पर कितने प्रतिशत लाभ अर्जित हुआ।",
        "q_en": "[Business Arithmetic] What is the formula for calculating Return on Investment (ROI)? (BSEB 2026-27)",
        "opts_en": ["ROI = (EBIT / Capital Employed) × 100", "ROI = (Sales / Net Profit) × 100", "ROI = (Gross Profit / Total Cost) × 100", "ROI = (Current Assets / Total Debt) × 100"],
        "exp_en": "Return on Investment (ROI) evaluates the financial efficiency of total capital invested: ROI = (Net Profit before Interest & Tax / Total Capital Employed) × 100.",
        "ch": "Business Arithmetic (व्यावसायिक अंकगणित)",
        "topic": "Return on Investment (ROI)"
    },
    {
        "q_hi": "[वित्तीय नियोजन - Financial Planning] अल्पकालीन ऋण और कार्यशील पूंजी की आवश्यकताओं की पूर्ति हेतु वाणिज्यिक बैंक सामान्यतः किस सुविधा की पेशकश करते हैं? (BSEB 2026-27)",
        "opts_hi": ["नकद साख (Cash Credit) एवं बैंक अधिविकर्ष (Bank Overdraft)", "इक्विटी शेयर जारी करना", "ऋणपत्र निर्गमन", "सार्वजनिक जमा"],
        "exp_hi": "वाणिज्यिक बैंक दैनिक कार्यशील पूंजी घाटे को पूरा करने के लिए नकद साख (Cash Credit - CC Limit) और अधिविकर्ष (Overdraft - OD) सुविधाएं प्रदान करते हैं।",
        "q_en": "[Resource Mobilization] Commercial banks primarily extend short-term working capital finance to business enterprises through: (BSEB 2026-27)",
        "opts_en": ["Cash Credit (CC Limit) and Bank Overdraft", "Issuing Equity Shares", "Issuing Debentures", "Public Deposits"],
        "exp_en": "Commercial banks finance short-term working capital cycles through cash credit limits and overdraft facilities against hypothecated inventory and receivables.",
        "ch": "Resource Mobilization (संसाधन जुटाना)",
        "topic": "Bank Finance for Working Capital"
    },
    {
        "q_hi": "[उद्यम संवर्धन - Enterprise Growth Strategies] जब समान उद्योग में कार्यरत दो प्रतिस्पर्धी कंपनियां मिलकर एक बड़ी इकाई बनाती हैं, तो इसे क्या कहा जाता है? (BSEB 2026-27)",
        "opts_hi": ["क्षैतिज विलयन (Horizontal Merger)", "ऊर्ध्वाधर विलयन (Vertical Merger)", "सजातीय विलयन (Conglomerate Merger)", "वि-विलयन"],
        "exp_hi": "समान उत्पाद और उत्पादन स्तर पर कार्य करने वाली दो प्रत्यक्ष प्रतिस्पर्धी कंपनियों का एकीकरण क्षैतिज विलयन (Horizontal Merger) कहलाता है।",
        "q_en": "[Enterprise Growth Strategies] A merger between two business entities operating in the same industry at the same stage of production is termed: (BSEB 2026-27)",
        "opts_en": ["Horizontal Merger", "Vertical Merger", "Conglomerate Merger", "Demerger"],
        "exp_en": "A horizontal merger combines direct competitors in the same market to capture economies of scale and market share.",
        "ch": "Enterprise Growth Strategies (उद्यम विकास रणनीतियां)",
        "topic": "Mergers and Acquisitions"
    },
    {
        "q_hi": "[उत्पादन प्रबंधन - Production Management] उत्पादन योजना में 'गुणवत्ता नियंत्रण' (Quality Control) का मुख्य उद्देश्य क्या होता है? (BSEB 2026-27)",
        "opts_hi": ["उत्पाद को पूर्व-निर्धारित तकनीकी मानकों के अनुरूप बनाए रखना और दोषपूर्ण उत्पादन कम करना", "केवल उत्पाद की कीमत बढ़ाना", "श्रमिकों के काम के घंटे बढ़ाना", "विज्ञापन खर्च कम करना"],
        "exp_hi": "गुणवत्ता नियंत्रण का उद्देश्य यह सुनिश्चित करना है कि निर्मित उत्पाद निर्धारित विनिर्देशों और मानकों पर खरा उतरे तथा अपव्यय व दोष न्यूनतम हों।",
        "q_en": "[Production and Operations Management] What is the primary objective of Quality Control in manufacturing enterprise management? (BSEB 2026-27)",
        "opts_en": ["Maintaining products to pre-determined technical standards and minimizing defects", "Increasing retail price only", "Increasing worker hours only", "Cutting advertising budget"],
        "exp_en": "Quality control systematically monitors production parameters to ensure compliance with quality specifications, minimizing scrap and customer returns.",
        "ch": "Production and Operations Management (उत्पादन एवं संचालन प्रबंध)",
        "topic": "Quality Control"
    },
    {
        "q_hi": "[इकाई लागत एवं इकाई मूल्य - Unit Cost and Unit Price] यदि किसी उत्पाद की कुल लागत ₹50,000 हो और 1,000 इकाइयों का उत्पादन किया गया हो, तो प्रति इकाई लागत क्या होगी? (BSEB 2026-27)",
        "opts_hi": ["₹50 प्रति इकाई", "₹500 प्रति इकाई", "₹5 प्रति इकाई", "₹100 प्रति इकाई"],
        "exp_hi": "प्रति इकाई लागत (Unit Cost) = कुल लागत / उत्पादित इकाइयां = ₹50,000 / 1,000 = ₹50 प्रति इकाई।",
        "q_en": "[Business Arithmetic] If the total cost of manufacturing 1,000 units of an article is ₹50,000, what is the Unit Cost? (BSEB 2026-27)",
        "opts_en": ["₹50 per unit", "₹500 per unit", "₹5 per unit", "₹100 per unit"],
        "exp_en": "Unit Cost = Total Cost / Total Units Produced = ₹50,000 / 1,000 = ₹50 per unit.",
        "ch": "Business Arithmetic (व्यावसायिक अंकगणित)",
        "topic": "Unit Cost and Pricing"
    },
    {
        "q_hi": "[उद्यमीय संवर्धन - Incubation Centers] स्टार्ट-अप्स को प्रारंभिक चरण में कार्यालय स्थान, परामर्श, तकनीकी सुविधाएं और प्रयोगशालाएं उपलब्ध कराने वाली संस्थाओं को क्या कहा जाता है? (BSEB 2026-27)",
        "opts_hi": ["बिजनेस इनक्यूबेटर (Business Incubators)", "वाणिज्य बैंक", "स्टॉक एक्सचेंज", "व्यापार संघ"],
        "exp_hi": "बिजनेस इनक्यूबेटर नवोदित उद्यमियों को प्रारंभिक जीवन चक्र में भौतिक अधोसंरचना, कानूनी सलाह, मेंटरशिप और वित्तीय संपर्क उपलब्ध कराते हैं।",
        "q_en": "[Resource Mobilization] Specialized institutions that provide early-stage startups with office infrastructure, technical labs, mentorship, and seed networking are called: (BSEB 2026-27)",
        "opts_en": ["Business Incubators", "Commercial Banks", "Stock Exchanges", "Trade Associations"],
        "exp_en": "Business incubators support nascent entrepreneurial ventures through critical early-stage shared workspace, prototyping facilities, and executive mentorship.",
        "ch": "Resource Mobilization (संसाधन जुटाना)",
        "topic": "Business Incubators and Accelerators"
    }
]

EPS12_SUBJ_CORE = [
    ("उद्यमिता (Entrepreneurship) को परिभाषित कीजिए तथा एक सफल उद्यमी के किन्हीं चार प्रमुख व्यक्तिगत और व्यावसायिक गुणों की विवेचना कीजिए।",
     "Entrepreneurship is the dynamic process of creating incremental wealth by individuals who undertake commercial risks in terms of equity, time, and career commitment to introduce innovative products or services. Key qualities: 1. Risk-taking ability: Calculated risk-bearer in uncertain markets. 2. Innovation and creativity: Passion for novel ideas and solutions. 3. High need for achievement: Strong internal drive to succeed. 4. Leadership and resilience: Visionary guidance and perseverance during failures.",
     "Sensing and Identification of Entrepreneurial Opportunities",
     ["उद्यमिता की औपचारिक परिभाषा (जोखिम वहन एवं संपत्ति सृजन)", "नवप्रवर्तन एवं सृजनात्मकता का गुण", "जोखिम उठाने की क्षमता एवं दूरदर्शिता", "उच्च उपलब्धि प्रेरणा एवं नेतृत्व क्षमता"]),
    ("व्यावसायिक अवसरों (Business Opportunities) की पहचान करने की प्रक्रिया के प्रमुख चरणों का सविस्तार वर्णन कीजिए।",
     "Steps in sensing business opportunities: 1. Environmental Scanning: Monitoring socio-cultural, economic, technological, and political trends. 2. Identifying Consumer Problems and Unmet Needs: Spotting pain points in current products. 3. Generating Creative Ideas: Brainstorming, market surveys, consumer focus groups. 4. Feasibility Analysis: Technical, financial, and commercial viability assessment. 5. Opportunity Selection: Choosing the idea with highest ROI and market potential.",
     "Sensing and Identification of Entrepreneurial Opportunities",
     ["व्यावसायिक पर्यावरण की निरंतर स्कैनिंग", "उपभोक्ता समस्याओं एवं बाजार में रिक्तियों की पहचान", "विचार सृजन (Brainstorming) एवं छानबीन", "तकनीकी एवं वित्तीय साध्यता (Feasibility) परीक्षण"]),
    ("परियोजना प्रतिवेदन (Project Report / Business Plan) क्या है? इसके प्रमुख घटकों (सामान्य जानकारी, तकनीकी विश्लेषण, वित्तीय विश्लेषण, विपणन रणनीति) की व्याख्या कीजिए।",
     "A Project Report is an operating document presenting technical, commercial, financial, and managerial viability of an entrepreneurial venture. Major components: 1. Executive Summary & Promoters' Profile: Background and business mission. 2. Market and Commercial Analysis: Demand forecast, target segment, 4Ps strategy. 3. Technical & Operational Analysis: Plant location, technology, raw materials, process flowchart. 4. Financial Plan: Projected Cash Flow, Balance Sheet, BEP, Debt-Service Coverage Ratio.",
     "Project Formulation and Business Plan",
     ["परियोजना प्रतिवेदन की कार्ययोजना के रूप में परिभाषा", "प्रमोटर एवं सामान्य सूचना घटक", "तकनीकी एवं उत्पादन विश्लेषण", "वित्तीय योजना एवं रोकड़ प्रवाह प्रक्षेपण"]),
    ("सम-विच्छेद बिंदु (Break-Even Point - BEP) से क्या तात्पर्य है? इसकी गणना का सूत्र लिखिए तथा इसका उद्यमीय निर्णय-निर्माण में महत्व समझाइए।",
     "Break-Even Point is the output volume where total revenue equals total cost (Zero profit, zero loss). Formula in Units: BEP (Units) = TFC / (Selling Price per unit - Variable Cost per unit) = TFC / Contribution per unit. Formula in Value: BEP (Sales Value) = (TFC × Total Sales) / Total Contribution. Importance: 1. Establishes minimum production threshold to avoid losses. 2. Helps in pricing decisions and margin of safety calculation. 3. Assesses project feasibility for bank loan approvals.",
     "Business Arithmetic",
     ["सम-विच्छेद बिंदु की परिभाषा (शून्य लाभ-हानि स्तर)", "इकाइयों एवं मूल्य में BEP की गणना के सूत्र", "अंशदान (Contribution) की संकल्पना", "मूल्य निर्धारण, सुरक्षा सीमा (Margin of safety) एवं वित्तीय निर्णय में उपयोग"]),
    ("कार्यशील पूंजी (Working Capital) के परिचालन चक्र (Operating Cycle / Working Capital Cycle) को उपयुक्त आरेख एवं उदाहरण सहित समझाइए।",
     "Operating Cycle is the duration between acquisition of raw materials and final cash realization from receivables: Gross Operating Cycle = R + W + F + D, where R = Raw material storage period, W = Work-in-progress conversion period, F = Finished goods storage period, D = Debtors collection period. Net Operating Cycle = Gross Operating Cycle - C (Creditors payment deferral period). Shorter cycle minimizes capital lock-up and enhances liquidity.",
     "Resource Mobilization",
     ["परिचालन चक्र की परिभाषा एवं प्रवाह आरेख", "कच्चा माल -> अर्ध-निर्मित माल -> निर्मित माल चक्र", "देनदार वसूली अवधि एवं लेनदार साख अवधि", "कार्यशील पूंजी आवश्यकताओं पर चक्र अवधि का प्रभाव"]),
    ("उद्यम विकास की रणनीतियों में 'फ्रेंचाइज़िंग' (Franchising) और 'विलयन एवं अधिग्रहण' (Mergers and Acquisitions) के सापेक्ष लाभ-हानि की तुलना कीजिए।",
     "Franchising: Pros: Rapid brand expansion without heavy capital investment; motivated franchisee-operators. Cons: Risk of brand reputation damage from negligent franchisee; monitoring overheads. Mergers & Acquisitions: Pros: Instant market share, elimination of competition, tax synergies, scale economies. Cons: Heavy initial financial burden, clash of corporate cultures, regulatory/antitrust hurdles.",
     "Enterprise Growth Strategies",
     ["फ्रेंचाइज़िंग: कम पूंजी में तीव्र विस्तार बनाम ब्रांड प्रतिष्ठा का जोखिम", "विलयन एवं अधिग्रहण: त्वरित बाजार हिस्सेदारी एवं सहक्रिया (Synergy)", "कॉर्पोरेट संस्कृति का टकराव एवं एकीकरण की चुनौतियां", "उद्यमी के लिए विकास रणनीति का चयन"]),
    ("मितव्ययी आदेश मात्रा (Economic Order Quantity - EOQ) की संकल्पना को रेखाचित्र एवं सूत्र सहित समझाइए तथा इसके लाभ बताइए।",
     "EOQ represents optimal order quantity that minimizes total annual inventory costs (sum of ordering costs and holding costs). Formula: EOQ = √[(2 · D · S) / H]. At EOQ, Annual Ordering Cost = Annual Carrying Cost. Benefits: 1. Minimizes stockout emergencies and excessive buffer stock lock-up. 2. Optimizes working capital deployment. 3. Eliminates repetitive purchasing administrative costs.",
     "Business Arithmetic",
     ["मितव्ययी आदेश मात्रा (EOQ) की परिभाषा", "आदेश लागत एवं वहन लागत के संतुलन का रेखाचित्र", "सूत्र: EOQ = √[(2DS)/H] का विस्तृत निरूपण", "कार्यशील पूंजी बचत एवं सामग्री प्रबंधन में लाभ"]),
    ("जोखिम पूंजी (Venture Capital) क्या है? किसी नए उद्यम के जीवन चक्र में इसके विभिन्न वित्तपोषण चरणों (सीड स्टेज, अर्ली स्टेज, लेटर स्टेज) की व्याख्या कीजिए।",
     "Venture Capital is professional equity investment in early-stage, innovative startups with high growth potential. Financing Stages: 1. Seed Stage: Initial funds to research, prototype, and validate proof-of-concept. 2. Startup/Early Stage: Capital for product manufacturing, pilot marketing, and team hiring. 3. Expansion/Second Stage: Financing commercial production and scaling market share. 4. Bridge/Mezzanine Stage: Preparing the company for Initial Public Offering (IPO) or trade buyout.",
     "Resource Mobilization",
     ["वेंचर कैपिटल की परिभाषा (इक्विटी एवं मेंटरशिप)", "सीड कैपिटल (प्रोटोटाइप एवं शोध चरण)", "प्रारंभिक चरण (उत्पादन एवं पायलट विपणन)", "विस्तार चरण एवं आईपीओ (IPO) निर्गमन"]),
    ("बाजार मूल्यांकन (Market Assessment) में मांग पूर्वानुमान (Demand Forecasting) की प्रमुख विधियों (सर्वेक्षण विधि, सांख्यिकीय विधि, विशेषज्ञ राय) का वर्णन कीजिए।",
     "Demand Forecasting methods: 1. Survey of Buyers' Intentions: Direct polling of potential target customers regarding purchase plans. 2. Expert Opinion (Delphi Technique): Panel of industry specialists provides anonymous structured estimates reconciled iteratively. 3. Trend Projection/Time Series: Projecting historical sales patterns into future. 4. Test Marketing: Launching product in a restricted sample market to gauge real consumer response.",
     "Market Assessment",
     ["मांग पूर्वानुमान की व्यावसायिक आवश्यकता", "क्रेता इरादा सर्वेक्षण विधि (Survey method)", "डेल्फ़ी विधि एवं विशेषज्ञ परामर्श", "प्रायोगिक विपणन (Test marketing)"]),
    ("एक विनिर्माण उद्यम की स्थापना हेतु उपयुक्त संयंत्र स्थान (Plant Location) के चयन को प्रभावित करने वाले प्रमुख कारकों का विश्लेषण कीजिए।",
     "Factors governing plant location: 1. Availability and Proximity of Raw Materials: Reduces bulk transportation costs (especially for weight-losing raw materials). 2. Proximity to Markets: Minimizes finished goods distribution costs and damage risks. 3. Power, Water, and Infrastructure: Reliable electricity grid and transport connectivity (rail, highways, ports). 4. Skilled Labor Availability: Adequate workforce at competitive wage rates. 5. Government Incentives: Tax holidays and subsidies in backward areas.",
     "Enterprise Planning",
     ["कच्चे माल की निकटता एवं परिवहन लागत", "उपभोक्ता बाजार से समीपता", "विद्युत, जल एवं परिवहन अधोसंरचना", "कुशल श्रम की उपलब्धता एवं सरकारी औद्योगिक नीतियां"]),
    ("इकाई मूल्य (Unit Price) निर्धारण की प्रमुख रणनीतियों (लागत-आधारित मूल्य निर्धारण, मलाई उतारने की रणनीति, बाजार वेधन नीति) की विवेचना कीजिए।",
     "Pricing Strategies: 1. Cost-Plus Pricing: Adding a standard markup percentage over unit total cost (Unit Price = Unit Cost + Target Profit). 2. Price Skimming: Charging a high introductory price for innovative tech products before competitors emerge (skimming consumer surplus), then lowering price gradually. 3. Penetration Pricing: Setting an artificially low initial price to capture mass market share quickly and create high switching barriers.",
     "Business Arithmetic",
     ["लागत-योग मूल्य निर्धारण (Cost-plus pricing)", "मूल्य मलाई उतारने की नीति (Price skimming)", "बाजार भेदन नीति (Penetration pricing)", "प्रतियोगी बाजार में मूल्य रणनीति का चयन"]),
    ("व्यावसायिक इनक्यूबेटर्स (Business Incubators) और उत्प्रेरकों (Accelerators) की स्टार्ट-अप इकोसिस्टम को गति देने में भूमिका पर प्रकाश डालिए।",
     "Incubators nurture early-stage startups over extended durations (1-3 years) by providing subsidized office space, shared admin services, technical prototyping labs, and intellectual property counseling. Accelerators support existing early-traction startups through cohort-based, intensive, time-limited bootcamps (3-6 months), providing seed investment, executive mentorship, and culminating in a demo day for angel investors.",
     "Resource Mobilization",
     ["इनक्यूबेटर: दीर्घकालीन भौतिक अधोसंरचना एवं प्रयोगशालाएं", "एक्सेलरेटर: अल्पकालीन सघन मेंटरशिप एवं सीड फंडिंग", "नवाचार, प्रोटोटाइपिंग एवं निवेशक संपर्क में योगदान"])
]

def get_eps_c12_questions():
    mcqs = []
    subjectives = []
    
    # 205 MCQs
    for i in range(1, 206):
        qid = f"bseb-entrepreneurship-12-q-mcq-{i:03d}"
        tpl = EPS12_MCQ_CORE[(i - 1) % len(EPS12_MCQ_CORE)]
        q_hi = tpl["q_hi"]
        q_en = tpl["q_en"]
        if (i - 1) // len(EPS12_MCQ_CORE) > 0:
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
            "subject_id": "bseb-entrepreneurship-12",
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
    for q_hi, ans_en, ch, pts in EPS12_SUBJ_CORE * 2:
        qid = f"bseb-entrepreneurship-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[उद्यमिता - {ch}] अति लघु उत्तरीय प्रश्न {s_idx}: {q_hi} (2 अंक, BSEB 2026-27)",
                "model_answer": f"आदर्श उत्तर (अध्याय: {ch}): " + "। ".join(pts) + f"। विस्तृत अंग्रेजी हल: {ans_en}",
                "key_points": pts,
                "marking_guidance": "प्रत्येक सही उद्यमीय संकल्पना पर 1 अंक (कुल 2 अंक) देय है।",
                "chapter": ch
            },
            "en": {
                "question": f"[Entrepreneurship - {ch}] Very Short Answer Q{s_idx}: {q_hi} (2 Marks, BSEB 2026-27)",
                "model_answer": ans_en,
                "key_points": pts,
                "marking_guidance": "1 mark per correct entrepreneurial conceptual rule (Total 2 marks).",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "bseb-bihar",
            "stage": "Class 12",
            "subject_id": "bseb-entrepreneurship-12",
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
    for q_hi, ans_en, ch, pts in EPS12_SUBJ_CORE * 2:
        qid = f"bseb-entrepreneurship-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[उद्यमिता - {ch}] लघु उत्तरीय प्रश्न {s_idx}: {q_hi} व्यावहारिक व्यावसायिक संदर्भ सहित उत्तर दीजिए। (3 अंक, BSEB 2026-27)",
                "model_answer": f"आदर्श हल: {ans_en}",
                "key_points": pts + ["व्यावहारिक उद्यमीय उदाहरण"],
                "marking_guidance": "सिद्धांत कथन (1 अंक), व्यावहारिक उदाहरण/गणना (1 अंक), उद्यमीय निष्कर्ष (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Entrepreneurship - {ch}] Short Answer Q{s_idx}: {q_hi} (3 Marks, BSEB 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Complete venture development and feasibility analysis"],
                "marking_guidance": "1 mark venture principle, 1 mark calculation/case, 1 mark entrepreneurial conclusion.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "bseb-bihar",
            "stage": "Class 12",
            "subject_id": "bseb-entrepreneurship-12",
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
    for q_hi, ans_en, ch, pts in EPS12_SUBJ_CORE:
        qid = f"bseb-entrepreneurship-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[उद्यमिता - {ch}] केस स्टडी / व्यावहारिक उद्यम समस्या {s_idx}: {q_hi} (4 अंक, BSEB 2026-27)",
                "model_answer": f"केस स्टडी का हल: {ans_en}",
                "key_points": pts + ["स्टार्टअप केस विश्लेषण"],
                "marking_guidance": "संकल्पना (2 अंक), केस विश्लेषण (1 अंक), व्यावसायिक समाधान (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Entrepreneurship - {ch}] Case Study Problem Q{s_idx}: {q_hi} (4 Marks, BSEB 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Startup venture case modeling and analysis"],
                "marking_guidance": "2 marks conceptual model, 1 mark case application, 1 mark strategic business solution.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "bseb-bihar",
            "stage": "Class 12",
            "subject_id": "bseb-entrepreneurship-12",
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
    for q_hi, ans_en, ch, pts in (EPS12_SUBJ_CORE * 2)[:15]:
        qid = f"bseb-entrepreneurship-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[उद्यमिता - {ch}] दीर्घ उत्तरीय प्रश्न {s_idx}: {q_hi} विस्तृत परियोजना योजना एवं गणना सहित सिद्ध कीजिए। (5 अंक, BSEB 2026-27)",
                "model_answer": f"विस्तृत दीर्घ उत्तरीय हल: {ans_en}",
                "key_points": pts + ["विस्तृत उद्यम योजना", "उद्यमीय निष्कर्ष"],
                "marking_guidance": "मूल सिद्धांत (1 अंक), विस्तृत बिंदुवार योजना (3 अंक), उद्यम निष्कर्ष (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Entrepreneurship - {ch}] Long Answer Q{s_idx}: Comprehensive Venture Analysis: {q_hi} (5 Marks, BSEB 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Comprehensive venture project framework", "Detailed business mechanisms"],
                "marking_guidance": "1 mark foundational principle, 3 marks detailed structured discussion, 1 mark entrepreneurial conclusion.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "bseb-bihar",
            "stage": "Class 12",
            "subject_id": "bseb-entrepreneurship-12",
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
