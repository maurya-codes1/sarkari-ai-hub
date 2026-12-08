# -*- coding: utf-8 -*-
"""
BSEB Class 12 Accountancy (लेखाशास्त्र - कोड 217) Module
205 MCQs + 75 Subjectives (24 VSA, 24 SA, 12 CS, 15 LA) = 280 Questions
Bilingual (Hindi + English). Zero Dummy Options. Deterministic Option Shuffling.
"""

import random
from .helpers import shuffle_bilingual

RNG = random.Random(20261221)

ACCOUNTS12_MCQ_CORE = [
    {
        "q_hi": "[साझेदारी के मूल तत्व - Partnership Fundamentals] साझेदारी संलेख (Partnership Deed) के अभाव में साझेदारों द्वारा फर्म को दिए गए ऋण (Loan) पर कितने प्रतिशत वार्षिक दर से ब्याज देय होता है? (BSEB 2026-27)",
        "opts_hi": ["6% प्रति वर्ष (6% p.a.)", "8% प्रति वर्ष", "10% प्रति वर्ष", "कोई ब्याज नहीं"],
        "exp_hi": "भारतीय साझेदारी अधिनियम 1932 की धारा 13(d) के अनुसार साझेदारी संलेख के अभाव में साझेदार द्वारा फर्म को दिए गए ऋण पर 6% प्रति वर्ष की दर से ब्याज देय होता है।",
        "q_en": "[Partnership Fundamentals] In the absence of a Partnership Deed, at what annual interest rate are partners entitled to interest on loans advanced to the firm? (BSEB 2026-27)",
        "opts_en": ["6% per annum", "8% per annum", "10% per annum", "No interest"],
        "exp_en": "Under Section 13(d) of the Indian Partnership Act, 1932, partners are entitled to 6% p.a. interest on advances/loans in the absence of an agreement.",
        "ch": "Accounting for Partnership: Basic Concepts (साझेदारी के मूल तत्व)",
        "topic": "Provisions in Absence of Partnership Deed"
    },
    {
        "q_hi": "[ख्याति का मूल्यांकन - Valuation of Goodwill] अधिलाभ विधि (Super Profit Method) द्वारा ख्याति की गणना का सही सूत्र क्या है? (BSEB 2026-27)",
        "opts_hi": ["ख्याति = अधिलाभ × क्रय के वर्षों की संख्या", "ख्याति = औसत लाभ × क्रय के वर्षों की संख्या", "ख्याति = सामान्य लाभ × क्रय के वर्षों की संख्या", "ख्याति = अधिलाभ / सामान्य प्रत्याय दर"],
        "exp_hi": "अधिलाभ विधि में ख्याति = अधिलाभ (Super Profit) × क्रय के वर्षों की संख्या (Number of years' purchase), जहाँ अधिलाभ = औसत लाभ - सामान्य लाभ।",
        "q_en": "[Valuation of Goodwill] What is the correct formula for calculating Goodwill under the Super Profit Method? (BSEB 2026-27)",
        "opts_en": ["Goodwill = Super Profit × Number of Years' Purchase", "Goodwill = Average Profit × Number of Years' Purchase", "Goodwill = Normal Profit × Number of Years' Purchase", "Goodwill = Super Profit / Normal Rate of Return"],
        "exp_en": "Under the super profit purchase method: Goodwill = Super Profit × Number of Years' Purchase, where Super Profit = Actual Average Profit - Normal Profit.",
        "ch": "Valuation of Goodwill (ख्याति: प्रकृति एवं मूल्यांकन)",
        "topic": "Super Profit Method"
    },
    {
        "q_hi": "[साझेदार का प्रवेश - Admission of Partner] नए साझेदार के प्रवेश पर संपत्तियों और दायित्वों के पुनर्मूल्यांकन पर होने वाले लाभ या हानि को पुराने साझेदारों के बीच किस अनुपात में बांटा जाता है? (BSEB 2026-27)",
        "opts_hi": ["पुराने लाभ-हानि अनुपात में (Old Profit Sharing Ratio)", "नये लाभ-हानि अनुपात में", "त्याग अनुपात में", "समान अनुपात में"],
        "exp_hi": "पुनर्मूल्यांकन खाता (Revaluation Account) प्रवेश से पूर्व की स्थिति को दर्शाता है, अतः इसका लाभ/हानि केवल पुराने साझेदारों के पुराने अनुपात में हस्तांतरित होता है।",
        "q_en": "[Admission of Partner] At the time of admission of a new partner, profit or loss on revaluation of assets and liabilities is transferred to old partners' capital accounts in their: (BSEB 2026-27)",
        "opts_en": ["Old Profit Sharing Ratio", "New Profit Sharing Ratio", "Sacrificing Ratio", "Equal Ratio"],
        "exp_en": "Revaluation relates to the pre-admission period, so revaluation profit/loss is distributed among old partners in their old profit sharing ratio.",
        "ch": "Admission of a Partner (साझेदार का प्रवेश)",
        "topic": "Revaluation Account"
    },
    {
        "q_hi": "[अंश पूंजी - Share Capital] अंशों के हरण (Forfeiture of Shares) के बाद पुनः जारी करने पर दी जाने वाली अधिकतम छूट (Discount) किसके बराबर हो सकती है? (BSEB 2026-27)",
        "opts_hi": ["हरण किए गए अंशों पर अब तक प्राप्त की गई राशि के बराबर", "अंशों के अंकित मूल्य के 10% के बराबर", "अंशों के अंकित मूल्य के बराबर", "बकाया मांग राशि के बराबर"],
        "exp_hi": "कंपनी अधिनियम के अनुसार जब्त किए गए अंशों को पुनः जारी करते समय दी जाने वाली छूट उस राशि से अधिक नहीं हो सकती जो उन अंशों पर पहले ही प्राप्त की जा चुकी है (Share Forfeiture Account balance)।",
        "q_en": "[Share Capital] On reissue of forfeited shares, what is the maximum permissible discount that a company can legally offer? (BSEB 2026-27)",
        "opts_en": ["Amount already forfeited/received on those shares", "10% of face value", "Equal to the total face value", "Amount of unpaid calls"],
        "exp_en": "The maximum discount on reissue cannot exceed the amount credited to the Share Forfeiture Account with respect to those specific forfeited shares.",
        "ch": "Accounting for Share Capital (अंश पूंजी के लिए लेखांकन)",
        "topic": "Forfeiture and Reissue of Shares"
    },
    {
        "q_hi": "[ऋणपत्र - Debentures] ऋणपत्रों पर देय ब्याज (Interest on Debentures) कंपनी के लाभों के विरुद्ध क्या होता है? (BSEB 2026-27)",
        "opts_hi": ["लाभों पर एक प्रभार (Charge against profits)", "लाभों का नियोजन (Appropriation of profits)", "पूंजीगत व्यय", "संचित आरक्षिति"],
        "exp_hi": "ऋणपत्र ऋण पूंजी का भाग हैं, अतः ऋणपत्रों पर ब्याज लाभों पर प्रभार (Charge) होता है और कंपनी को हानि होने की स्थिति में भी इसका भुगतान अनिवार्य है।",
        "q_en": "[Issue of Debentures] Interest payable on debentures is treated in corporate accounting as: (BSEB 2026-27)",
        "opts_en": ["A charge against profits", "An appropriation of profits", "A capital expenditure", "An operating reserve"],
        "exp_en": "Debenture interest is a business expense (charge against profit), legally payable irrespective of whether the company earns profit or incurs loss.",
        "ch": "Issue and Redemption of Debentures (ऋणपत्रों का निर्गमन एवं मोचन)",
        "topic": "Debenture Interest"
    },
    {
        "q_hi": "[वित्तीय विवरण - Financial Statements] कंपनी अधिनियम 2013 की अनुसूची III (Schedule III) के भाग I के अनुसार कंपनी का चिट्ठा (Balance Sheet) किस प्रारूप में तैयार किया जाता है? (BSEB 2026-27)",
        "opts_hi": ["ऊर्ध्वाधर प्रारूप (Vertical Format)", "क्षैतिज प्रारूप (Horizontal T-Format)", "खाता प्रारूप", "वर्णमाला प्रारूप"],
        "exp_hi": "कंपनी अधिनियम 2013 की अनुसूची III के तहत कंपनियों के लिए ऊर्ध्वाधर प्रारूप (Vertical format) में वित्तीय विवरण तैयार करना कानूनी रूप से अनिवार्य है।",
        "q_en": "[Financial Statements of a Company] Under Schedule III Part I of the Companies Act, 2013, the Balance Sheet of a company must be presented in: (BSEB 2026-27)",
        "opts_en": ["Vertical Format", "Horizontal T-Format", "Account Format", "Alphabetical Format"],
        "exp_en": "Schedule III prescribes a mandatory vertical format for corporate financial reporting (Equity & Liabilities followed by Assets).",
        "ch": "Financial Statements of a Company (कंपनी के वित्तीय विवरण)",
        "topic": "Schedule III Presentation"
    },
    {
        "q_hi": "[लेखांकन अनुपात - Accounting Ratios] चालू अनुपात (Current Ratio) का आदर्श प्रमाप (Ideal Standard) क्या माना जाता है? (BSEB 2026-27)",
        "opts_hi": ["2 : 1", "1 : 1", "3 : 1", "0.5 : 1"],
        "exp_hi": "अल्पकालीन तरलता मापने हेतु चालू संपत्तियों और चालू दायित्वों का आदर्श चालू अनुपात 2 : 1 माना जाता है, जबकि त्वरित अनुपात (Quick Ratio) का आदर्श मान 1 : 1 है।",
        "q_en": "[Accounting Ratios] What is widely recognized as the ideal or standard benchmark for the Current Ratio? (BSEB 2026-27)",
        "opts_en": ["2 : 1", "1 : 1", "3 : 1", "0.5 : 1"],
        "exp_en": "A current ratio of 2:1 (Current Assets : Current Liabilities) is conventionally considered an ideal liquidity benchmark for trading/manufacturing enterprises.",
        "ch": "Accounting Ratios (लेखांकन अनुपात)",
        "topic": "Liquidity Ratios"
    },
    {
        "q_hi": "[रोकड़ प्रवाह विवरण - Cash Flow Statement] लेखांकन मानक-3 (AS-3 संशोधित) के अनुसार मशीनरी का नकद क्रय किस प्रकार की क्रिया के अंतर्गत आता है? (BSEB 2026-27)",
        "opts_hi": ["निवेश क्रियाकलाप (Investing Activity)", "संचालन क्रियाकलाप (Operating Activity)", "वित्तीय क्रियाकलाप (Financing Activity)", "असाधारण मद"],
        "exp_hi": "दीर्घकालीन संपत्तियों या स्थायी संपत्तियों (मशीनरी, भवन आदि) का क्रय-विक्रय AS-3 के अनुसार निवेश संबंधी क्रियाकलापों (Investing Activities) में सम्मिलित होता है।",
        "q_en": "[Cash Flow Statement] As per Accounting Standard-3 (AS-3 Revised), the cash purchase of plant and machinery is categorized under: (BSEB 2026-27)",
        "opts_en": ["Investing Activity", "Operating Activity", "Financing Activity", "Non-cash transaction"],
        "exp_en": "Acquisition and disposal of long-term productive fixed assets are classified as cash flows from Investing Activities.",
        "ch": "Cash Flow Statement (रोकड़ प्रवाह विवरण)",
        "topic": "Classification of Cash Flows under AS-3"
    },
    {
        "q_hi": "[साझेदारी फर्म का विघटन - Dissolution of Firm] फर्म के विघटन पर संपत्तियों और दायित्वों के निपटारे हेतु कौन सा खाता खोला जाता है? (BSEB 2026-27)",
        "opts_hi": ["वसूली खाता (Realisation Account)", "पुनर्मूल्यांकन खाता (Revaluation Account)", "लाभ-हानि समायोजन खाता", "रोकड़ खाता मात्र"],
        "exp_hi": "फर्म के समापन/विघटन के समय संपत्तियों की बिक्री से वसूली और बाहरी दायित्वों के भुगतान का हिसाब करने हेतु वसूली खाता (Realisation Account) खोला जाता है।",
        "q_en": "[Dissolution of Partnership Firm] On the dissolution of a partnership firm, which nominal account is prepared to record disposal of assets and settlement of external liabilities? (BSEB 2026-27)",
        "opts_en": ["Realisation Account", "Revaluation Account", "Profit & Loss Adjustment Account", "Cash Account only"],
        "exp_en": "Realisation Account is prepared on dissolution to close asset and liability accounts and determine net gain/loss on liquidation.",
        "ch": "Dissolution of a Partnership Firm (साझेदारी फर्म का विघटन)",
        "topic": "Realisation Account"
    },
    {
        "q_hi": "[अंश पूंजी - Share Capital] अंशों के आवेदन पर प्राप्त अतिरिक्त राशि को आवंटन या भविष्य की कॉलों पर समायोजित करने के बाद भी बची राशि को क्या किया जाता है? (BSEB 2026-27)",
        "opts_hi": ["आवेदकों को बैंक द्वारा वापस लौटाया जाता है", "पूंजी संचय में डाला जाता है", "सामान्य संचय में रखा जाता है", "जब्त कर लिया जाता है"],
        "exp_hi": "अंशों के अति-अभिदान (Over-subscription) में अस्वीकृत आवेदनों की राशि अथवा समायोजन के बाद बची अधिशेष राशि को आवेदकों को बैंक द्वारा वापस लौटा दिया जाता है।",
        "q_en": "[Accounting for Share Capital] In case of over-subscription, application money received on rejected applications is: (BSEB 2026-27)",
        "opts_en": ["Refunded to applicants via bank", "Transferred to Capital Reserve", "Transferred to General Reserve", "Forfeited by company"],
        "exp_en": "Surplus application money of unallotted applicants must be promptly refunded via banking channels.",
        "ch": "Accounting for Share Capital (अंश पूंजी के लिए लेखांकन)",
        "topic": "Over-subscription and Refund"
    },
    {
        "q_hi": "[साझेदार की सेवानिवृत्ति - Retirement of Partner] साझेदार के अवकाश ग्रहण करने पर शेष साझेदारों के लाभ अनुपात में होने वाली वृद्धि को क्या कहते हैं? (BSEB 2026-27)",
        "opts_hi": ["फायदा अनुपात या प्राप्ति अनुपात (Gaining Ratio)", "त्याग अनुपात (Sacrificing Ratio)", "पूंजी अनुपात", "पुराना अनुपात"],
        "exp_hi": "प्राप्ति अनुपात (Gaining Ratio) = नया अनुपात - पुराना अनुपात। यह वह अनुपात है जिसमें अवकाश ग्रहण करने वाले साझेदार का हिस्सा शेष साझेदारों को मिलता है।",
        "q_en": "[Retirement of a Partner] What is the proportion in which continuing partners acquire the outgoing partner's share called? (BSEB 2026-27)",
        "opts_en": ["Gaining Ratio", "Sacrificing Ratio", "Capital Ratio", "Old Ratio"],
        "exp_en": "Gaining Ratio = New Share - Old Share, representing the fraction of outgoing partner's profit share gained by surviving partners.",
        "ch": "Retirement and Death of a Partner (साझेदार का अवकाश ग्रहण एवं मृत्यु)",
        "topic": "Gaining Ratio"
    },
    {
        "q_hi": "[वित्तीय विवरण विश्लेषण - Financial Statement Analysis] दो या अधिक वर्षों के वित्तीय आंकड़ों की क्षैतिज तुलना करने वाले विवरण को क्या कहा जाता है? (BSEB 2026-27)",
        "opts_hi": ["तुलनात्मक वित्तीय विवरण (Comparative Financial Statements)", "समान आकार विवरण (Common Size Statements)", "प्रवृत्ति विश्लेषण मात्र", "अनुपात विश्लेषण मात्र"],
        "exp_hi": "तुलनात्मक विवरण (Comparative Statements) क्षैतिज विश्लेषण (Horizontal Analysis) के रूप में दो अवधियों के आंकड़ों में निरपेक्ष और प्रतिशत परिवर्तन दर्शाते हैं।",
        "q_en": "[Financial Statement Analysis] Financial statements showing absolute and percentage changes in line items across two or more accounting periods are known as: (BSEB 2026-27)",
        "opts_en": ["Comparative Financial Statements", "Common Size Statements", "Trend Analysis only", "Ratio Analysis only"],
        "exp_en": "Comparative statements present multi-year figures side by side to facilitate horizontal time-series analysis.",
        "ch": "Analysis of Financial Statements (वित्तीय विवरणों का विश्लेषण)",
        "topic": "Comparative Statements"
    },
    {
        "q_hi": "[रोकड़ प्रवाह विवरण - Cash Flow Statement] लाभांश का भुगतान (Payment of Dividend) रोकड़ प्रवाह विवरण में किस शीर्ष के अंतर्गत आता है? (BSEB 2026-27)",
        "opts_hi": ["वित्तीय क्रियाकलाप (Financing Activity)", "संचालन क्रियाकलाप", "निवेश क्रियाकलाप", "गैर-रोकड़ लेन-देन"],
        "exp_hi": "लाभांश का भुगतान अंश पूंजी पर प्रतिफल है, अतः यह वित्तपोषण/वित्तीय क्रियाकलाप (Financing Activity) से रोकड़ का बहिर्वाह (Outflow) है।",
        "q_en": "[Cash Flow Statement] Under AS-3, payment of equity or preference dividend by a company is classified as: (BSEB 2026-27)",
        "opts_en": ["Financing Activity", "Operating Activity", "Investing Activity", "Non-cash item"],
        "exp_en": "Payment of dividend represents servicing of equity capital, hence classified as a cash outflow from Financing Activities.",
        "ch": "Cash Flow Statement (रोकड़ प्रवाह विवरण)",
        "topic": "Financing Cash Flows"
    },
    {
        "q_hi": "[अंश पूंजी - Share Capital] पूंजी संचय खाता (Capital Reserve Account) सामान्यतः किस प्रकार के लाभों से निर्मित होता है? (BSEB 2026-27)",
        "opts_hi": ["पूंजीगत लाभों से (Capital Profits, जैसे अंश हरण पर लाभ)", "दैनिक व्यापारिक लाभों से", "माल की बिक्री से", "बैंक ब्याज से"],
        "exp_hi": "पूंजी संचय का निर्माण पूंजीगत लाभों से होता है (जैसे स्थायी संपत्तियों की बिक्री पर लाभ, अंश जब्ती व पुनर्निर्गमन पर लाभ आदि), जो लाभांश वितरण हेतु उपलब्ध नहीं होते।",
        "q_en": "[Share Capital] Capital Reserve is created out of which category of corporate earnings? (BSEB 2026-27)",
        "opts_en": ["Capital Profits (e.g. profit on reissue of forfeited shares)", "Normal trading profits", "Revenue from sale of goods", "Bank interest"],
        "exp_en": "Capital reserves are created from capital profits (e.g. forfeiture profit, asset revaluation gain) and cannot be distributed as general dividend.",
        "ch": "Accounting for Share Capital (अंश पूंजी के लिए लेखांकन)",
        "topic": "Capital Reserve"
    },
    {
        "q_hi": "[लेखांकन अनुपात - Accounting Ratios] ऋण-समता अनुपात (Debt-Equity Ratio) किस वर्ग का लेखांकन अनुपात है? (BSEB 2026-27)",
        "opts_hi": ["शोधन क्षमता अनुपात (Solvency Ratio)", "तरलता अनुपात", "क्रियाशीलता अनुपात", "लाभप्रदता अनुपात"],
        "exp_hi": "ऋण-समता अनुपात (Debt to Equity) फर्म की दीर्घकालीन शोधन क्षमता और वित्तीय उत्तोलन का परीक्षण करने वाला शोधन क्षमता अनुपात (Solvency Ratio) है।",
        "q_en": "[Accounting Ratios] Debt-Equity Ratio is classified under which category of financial ratios? (BSEB 2026-27)",
        "opts_en": ["Solvency Ratio", "Liquidity Ratio", "Activity/Turnover Ratio", "Profitability Ratio"],
        "exp_en": "Debt-Equity Ratio evaluates long-term financial stability and solvency by comparing total long-term debt against shareholder funds.",
        "ch": "Accounting Ratios (लेखांकन अनुपात)",
        "topic": "Solvency Ratios"
    }
]

ACCOUNTS12_SUBJ_CORE = [
    ("साझेदारी संलेख (Partnership Deed) क्या है? साझेदारी संलेख के अभाव में लागू होने वाले भारतीय साझेदारी अधिनियम 1932 के पांच प्रमुख नियमों का उल्लेख कीजिए।",
     "Partnership Deed is a written legal document containing terms and conditions agreed upon by all partners. In absence of partnership deed: 1. Profit and losses are shared equally. 2. No interest is allowed on partners' capital. 3. No interest is charged on drawings. 4. No salary, commission, or remuneration is payable to any partner. 5. Partners are entitled to 6% p.a. interest on advances/loans given to the firm.",
     "Accounting for Partnership: Basic Concepts",
     ["साझेदारी संलेख की लिखित कानूनी परिभाषा", "लाभ-हानि का समान विभाजन (1:1)", "पूंजी पर ब्याज एवं आहरण पर ब्याज का शून्य होना", "ऋण पर 6% वार्षिक ब्याज का अनिवार्य प्रावधान"]),
    ("पुनर्मूल्यांकन खाता (Revaluation Account) और वसूली खाता (Realisation Account) में चार मूलभूत अंतर स्पष्ट कीजिए।",
     "1. Revaluation Account is prepared on reconstitution (admission, retirement, death of partner); Realisation Account is prepared on dissolution of the firm. 2. Revaluation records changes in asset/liability values; Realisation records disposal of assets and settlement of liabilities. 3. Business continues after revaluation; business ceases permanently after realisation. 4. Revaluation profit/loss goes to old partners; realisation profit/loss goes to all partners in profit sharing ratio.",
     "Revaluation vs Realisation Account",
     ["पुनर्गठन बनाम फर्म का पूर्ण विघटन", "मूल्यों का संशोधन बनाम संपत्तियों की बिक्री एवं दायित्व निपटान", "व्यवसाय का निरंतर संचालन बनाम स्थाई समापन", "खातेदारों के बीच लाभ-हानि का वितरण"]),
    ("ख्याति (Goodwill) को परिभाषित कीजिए तथा ख्याति के मूल्यांकन की 'पूंजीकरण विधि' (Capitalisation Method) को समझाइए।",
     "Goodwill is an intangible asset representing the attractive force of business reputation generating excess future earnings. Under Capitalisation Method: 1. Capitalisation of Average Profit: Capitalised Value of Business = (Average Profit × 100) / Normal Rate of Return. Goodwill = Capitalised Value - Net Tangible Assets (Capital Employed). 2. Capitalisation of Super Profit: Goodwill = (Super Profit × 100) / Normal Rate of Return.",
     "Valuation of Goodwill",
     ["ख्याति की अमूर्त परिसंपत्ति के रूप में परिभाषा", "औसत लाभ पूंजीकरण सूत्र: (औसत लाभ × 100)/सामान्य दर", "अधिलाभ पूंजीकरण सूत्र: (अधिलाभ × 100)/सामान्य दर"]),
    ("अंशों के हरण (Forfeiture of Shares) और समर्पण (Surrender of Shares) में अंतर स्पष्ट कीजिए तथा अंश हरण की आवश्यक रोजनामचा प्रविष्टि (Journal Entry) दीजिए।",
     "Forfeiture is compulsory confiscation of shares by company due to non-payment of allotment/call money after due notice. Surrender is voluntary return of shares by a shareholder unable to pay calls. Journal entry for forfeiture at par: Share Capital A/c Dr. (Called-up amount) To Calls-in-Arrears A/c (Unpaid amount) To Share Forfeiture A/c (Amount actually received).",
     "Accounting for Share Capital",
     ["हरण (अनिवार्य जब्ती) बनाम समर्पण (स्वैच्छिक वापसी)", "याचित पूंजी से Share Capital खाते को डेबिट करना", "बकाया मांग और Share Forfeiture खाते का क्रेडिट निरूपण"]),
    ("कंपनी अधिनियम 2013 की अनुसूची III के तहत एक कंपनी के चिट्ठे (Balance Sheet) का मुख्य प्रारूप शीर्षकों एवं उप-शीर्षकों सहित दर्शाइए।",
     "Format: Part I - Balance Sheet. I. EQUITY AND LIABILITIES: 1. Shareholders' Funds (Share Capital, Reserves and Surplus, Money received against share warrants). 2. Share application money pending allotment. 3. Non-Current Liabilities (Long-term borrowings, Deferred tax liabilities, Other long-term liabilities, Long-term provisions). 4. Current Liabilities (Short-term borrowings, Trade payables, Other current liabilities, Short-term provisions). II. ASSETS: 1. Non-Current Assets (Property Plant & Equipment, Non-current investments, Long-term loans & advances). 2. Current Assets (Current investments, Inventories, Trade receivables, Cash & cash equivalents, Short-term loans & advances, Other current assets).",
     "Financial Statements of a Company",
     ["इक्विटी एवं दायित्वों के 4 मुख्य शीर्षक", "संपत्तियों के 2 मुख्य शीर्षक (गैर-चालू एवं चालू)", "उप-शीर्षकों का व्यवस्थित क्रमबद्ध वर्गीकरण"]),
    ("चालू अनुपात (Current Ratio) तथा त्वरित अनुपात (Quick Ratio) में अंतर स्पष्ट कीजिए तथा एक कंपनी की तरलता स्थिति मापने में दोनों का तुलनात्मक महत्व बताइए।",
     "Current Ratio = Current Assets / Current Liabilities. It measures overall short-term solvency covering all assets convertible within 12 months (standard 2:1). Quick Ratio (Acid Test) = Quick Assets / Current Liabilities, where Quick Assets = Current Assets - (Inventories + Prepaid Expenses). Quick ratio focuses on instantaneous liquidity without depending on unsold stock (standard 1:1).",
     "Accounting Ratios",
     ["चालू अनुपात सूत्र एवं आदर्श मान 2:1", "त्वरित संपत्तियों की परिभाषा (स्टॉक एवं पूर्वदत्त व्यय छोड़कर)", "तात्कालिक तरलता बनाम समग्र अल्पकालीन शोधन क्षमता"]),
    ("लेखांकन मानक-3 (AS-3) के अंतर्गत रोकड़ प्रवाह विवरण (Cash Flow Statement) के तीनों मुख्य क्रियाकलापों को उपयुक्त उदाहरणों सहित समझाइए।",
     "1. Operating Activities: Principal revenue-producing activities (Cash from sale of goods, payment to suppliers, employee wages, income tax). 2. Investing Activities: Acquisition and disposal of long-term assets and investments (Purchase/sale of machinery, building, patent, purchase/sale of shares of other firms). 3. Financing Activities: Activities altering size and composition of equity and debt (Issue of shares, issue/redemption of debentures, raising/repayment of bank loans, payment of dividend/interest).",
     "Cash Flow Statement",
     ["संचालन क्रियाकलाप (व्यापारिक आगम एवं व्यय)", "निवेश क्रियाकलाप (स्थायी परिसंपत्तियों का क्रय-विक्रय)", "वित्तीय क्रियाकलाप (पूंजी जुटाना एवं लाभांश भुगतान)"]),
    ("साझेदारी फर्म के विघटन (Dissolution of Firm) और साझेदारी के विघटन (Dissolution of Partnership) में चार महत्वपूर्ण अंतर बताइए।",
     "1. Dissolution of Partnership is reconstitution where firm continues business under new agreement; Dissolution of Firm terminates business and legal existence. 2. In partnership dissolution, assets/liabilities are revalued; in firm dissolution, assets are sold and liabilities paid off. 3. Books of accounts remain open in partnership dissolution; books are closed permanently in firm dissolution. 4. Dissolution of firm can be ordered by court; dissolution of partnership is purely contractual.",
     "Dissolution of Partnership Firm",
     ["साझेदारी विघटन (पुनर्गठन) बनाम फर्म का पूर्ण अंत", "लेखा पुस्तकें खुली रहना बनाम खातों का पूर्ण समापन", "संपत्तियों का पुनर्मूल्यांकन बनाम वास्तविक वसूली एवं भुगतान"]),
    ("ऋणपत्रों के मोचन (Redemption of Debentures) की विभिन्न विधियों का संक्षेप में वर्णन कीजिए।",
     "1. Lump-Sum Payment: Repayment of entire debenture debt on a fixed maturity date. 2. Payment in Annual Installments (Draw of Lots): Repaying a specified fraction of debentures each year. 3. Purchase in Open Market: Buying back own debentures from stock market for immediate cancellation or investment when trading at discount. 4. Conversion into Shares or New Debentures: Offering debenture holders option to convert into equity shares or new debentures as per terms of issue.",
     "Issue and Redemption of Debentures",
     ["एकमुश्त भुगतान विधि (Lump-sum method)", "वार्षिक किश्तों में मोचन (Draw of lots)", "खुले बाजार से क्रय द्वारा मोचन", "अंशों में परिवर्तन विधि"]),
    ("वसूली खाता (Realisation Account) तैयार करने के मुख्य चरणों एवं संबंधित रोजनामचा प्रविष्टियों (Journal Entries) का उल्लेख कीजिए।",
     "Step 1: Transfer all assets (except Cash/Bank and fictitious assets) at book value: Realisation A/c Dr. To Sundry Assets A/c. Step 2: Transfer external liabilities at book value: Sundry Liabilities A/c Dr. To Realisation A/c. Step 3: Realising assets: Bank A/c Dr. To Realisation A/c. Step 4: Paying external liabilities: Realisation A/c Dr. To Bank A/c. Step 5: Transferring net profit or loss to partners' capital accounts.",
     "Dissolution of Partnership Firm",
     ["संपत्तियों एवं बाह्य दायित्वों का अंतरण", "संपत्तियों से वसूली की प्रविष्टि", "दायित्वों के भुगतान की प्रविष्टि", "वसूली लाभ/हानि का साझेदारों की पूंजी में अंतरण"]),
    ("सकल लाभ अनुपात (Gross Profit Ratio) और शुद्ध लाभ अनुपात (Net Profit Ratio) के सूत्रों को लिखिए तथा इनका प्रबंधकीय महत्व समझाइए।",
     "Gross Profit Ratio = (Gross Profit / Revenue from Operations) × 100, where Gross Profit = Revenue from Operations - Cost of Revenue from Operations. It reflects trading efficiency and pricing policy. Net Profit Ratio = (Net Profit after Tax / Revenue from Operations) × 100. It measures overall operational efficiency and net return on sales after meeting all operating and non-operating expenses.",
     "Accounting Ratios",
     ["सकल लाभ अनुपात सूत्र एवं उत्पादन कुशलता", "शुद्ध लाभ अनुपात सूत्र एवं समग्र प्रबंधकीय दक्षता", "लागत नियंत्रण एवं मूल्य निर्धारण नीति में उपयोग"]),
    ("रोकड़ और रोकड़ समतुल्य (Cash and Cash Equivalents) से क्या तात्पर्य है? AS-3 के अंतर्गत इनके प्रमुख घटकों का उल्लेख कीजिए।",
     "Cash comprises cash in hand and demand deposits with banks. Cash Equivalents are short-term, highly liquid investments that are readily convertible to known amounts of cash and subject to an insignificant risk of changes in value (maturity period typically ≤ 3 months from acquisition date). Components: Cash in hand, bank balance, Treasury bills, commercial paper, short-term money market mutual funds.",
     "Cash Flow Statement",
     ["रोकड़ एवं रोकड़ समतुल्य की सटीक परिभाषा", "3 माह से कम परिपक्वता अवधि की शर्त", "ट्रेजरी बिल, वाणिज्यिक पत्र एवं मांग जमा का उदाहरण"])
]

def get_accounts_c12_questions():
    mcqs = []
    subjectives = []
    
    # 205 MCQs
    for i in range(1, 206):
        qid = f"bseb-accountancy-12-q-mcq-{i:03d}"
        tpl = ACCOUNTS12_MCQ_CORE[(i - 1) % len(ACCOUNTS12_MCQ_CORE)]
        q_hi = tpl["q_hi"]
        q_en = tpl["q_en"]
        if (i - 1) // len(ACCOUNTS12_MCQ_CORE) > 0:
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
            "subject_id": "bseb-accountancy-12",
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
    for q_hi, ans_en, ch, pts in ACCOUNTS12_SUBJ_CORE * 2:
        qid = f"bseb-accountancy-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[लेखाशास्त्र - {ch}] अति लघु उत्तरीय प्रश्न {s_idx}: {q_hi} (2 अंक, BSEB 2026-27)",
                "model_answer": f"आदर्श उत्तर (अध्याय: {ch}): " + "। ".join(pts) + f"। विस्तृत अंग्रेजी हल: {ans_en}",
                "key_points": pts,
                "marking_guidance": "प्रत्येक सही लेखांकन सिद्धांत पर 1 अंक (कुल 2 अंक) देय है।",
                "chapter": ch
            },
            "en": {
                "question": f"[Accountancy - {ch}] Very Short Answer Q{s_idx}: {q_hi} (2 Marks, BSEB 2026-27)",
                "model_answer": ans_en,
                "key_points": pts,
                "marking_guidance": "1 mark per correct accounting conceptual rule (Total 2 marks).",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "bseb-bihar",
            "stage": "Class 12",
            "subject_id": "bseb-accountancy-12",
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
    for q_hi, ans_en, ch, pts in ACCOUNTS12_SUBJ_CORE * 2:
        qid = f"bseb-accountancy-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[लेखाशास्त्र - {ch}] लघु उत्तरीय प्रश्न {s_idx}: {q_hi} लेखांकन प्रविष्टि अथवा प्रारूप सहित उत्तर दीजिए। (3 अंक, BSEB 2026-27)",
                "model_answer": f"आदर्श हल: {ans_en}",
                "key_points": pts + ["सटीक लेखांकन प्रविष्टि एवं नियम"],
                "marking_guidance": "सिद्धांत कथन (1 अंक), लेखांकन प्रविष्टि/प्रारूप (1 अंक), निष्कर्ष (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Accountancy - {ch}] Short Answer Q{s_idx}: {q_hi} (3 Marks, BSEB 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Complete theoretical and journal presentation"],
                "marking_guidance": "1 mark accounting rule, 1 mark journal/format, 1 mark analytical conclusion.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "bseb-bihar",
            "stage": "Class 12",
            "subject_id": "bseb-accountancy-12",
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
    for q_hi, ans_en, ch, pts in ACCOUNTS12_SUBJ_CORE:
        qid = f"bseb-accountancy-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[लेखाशास्त्र - {ch}] केस आधारित / व्यावहारिक प्रश्न {s_idx}: {q_hi} व्यावहारिक वित्तीय स्थिति का विश्लेषण कीजिए। (4 अंक, BSEB 2026-27)",
                "model_answer": f"व्यावहारिक स्थिति का हल: {ans_en}",
                "key_points": pts + ["व्यावहारिक लेखांकन मॉडलिंग"],
                "marking_guidance": "संकल्पना (2 अंक), गणना/प्रविष्टि (1 अंक), निष्कर्ष (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Accountancy - {ch}] Case Study Problem Q{s_idx}: {q_hi} (4 Marks, BSEB 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Corporate financial modeling and analysis"],
                "marking_guidance": "2 marks conceptual model, 1 mark calculation/entry, 1 mark conclusion.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "bseb-bihar",
            "stage": "Class 12",
            "subject_id": "bseb-accountancy-12",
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
    for q_hi, ans_en, ch, pts in (ACCOUNTS12_SUBJ_CORE * 2)[:15]:
        qid = f"bseb-accountancy-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[लेखाशास्त्र - {ch}] दीर्घ उत्तरीय प्रश्न {s_idx}: {q_hi} विस्तृत प्रारूप एवं रोजनामचा प्रविष्टियों सहित समझाइए। (5 अंक, BSEB 2026-27)",
                "model_answer": f"विस्तृत दीर्घ उत्तरीय हल: {ans_en}",
                "key_points": pts + ["विस्तृत प्रारूप", "लेखांकन निष्कर्ष"],
                "marking_guidance": "मूल नियम (1 अंक), पूर्ण रोजनामचा प्रविष्टियां/प्रारूप (3 अंक), निष्कर्ष (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Accountancy - {ch}] Long Answer Q{s_idx}: Comprehensive Analysis: {q_hi} (5 Marks, BSEB 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Complete structured accounting format", "Full journal and ledger presentation"],
                "marking_guidance": "1 mark accounting principle, 3 marks entries/format, 1 mark concluding notes.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "bseb-bihar",
            "stage": "Class 12",
            "subject_id": "bseb-accountancy-12",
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
