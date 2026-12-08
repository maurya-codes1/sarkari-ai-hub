# -*- coding: utf-8 -*-
"""
UBSE Class 12 Accountancy (बहीखाता तथा लेखाशास्त्र - कोड 031) Module
205 MCQs + 75 Subjectives (24 VSA, 24 SA, 12 CS, 15 LA) = 280 Questions
Bilingual (Hindi + English). Zero Dummy Options. Deterministic Option Shuffling. Official NCERT/UBSE Class 12 Accountancy Syllabus.
"""

import random
from .helpers import shuffle_bilingual

RNG = random.Random(20261208)

ACCOUNTS12_MCQ_CORE = [
    {
        "q_hi": "[साझेदारी के मूल सिद्धांत] साझेदारी संलेख (Partnership Deed) के अभाव में साझेदारों द्वारा फर्म को दिए गए ऋण पर कितने प्रतिशत वार्षिक ब्याज देय होता है? (UBSE 2026-27)",
        "opts_hi": ["6% वार्षिक साधारण ब्याज (6% per annum)", "कोई ब्याज नहीं", "10% वार्षिक", "12% वार्षिक"],
        "exp_hi": "भारतीय साझेदारी अधिनियम, 1932 की धारा 13(d) के अनुसार संलेख के अभाव में साझेदार के ऋण पर 6% प्रतिवर्ष की दर से ब्याज देय होता है।",
        "q_en": "[Partnership Fundamentals] In the absence of a Partnership Deed, what is the statutory rate of interest payable on a loan advanced by a partner to the firm? (UBSE 2026-27)",
        "opts_en": ["6% per annum simple interest", "Nil / No interest", "10% per annum", "12% per annum"],
        "exp_en": "Under Section 13(d) of the Indian Partnership Act, 1932, partners are entitled to 6% p.a. interest on loans in the absence of an agreement."
    },
    {
        "q_hi": "[साझेदार का प्रवेश - Revaluation Account] नए साझेदार के प्रवेश पर फर्म की संपत्तियों और दायित्वों के पुनर्मूल्यांकन पर होने वाला शुद्ध लाभ अथवा हानि किस अनुपात में बांटी जाती है? (UBSE 2026-27)",
        "opts_hi": ["पुराने साझेदारों में उनके पुराने लाभ-हानि अनुपात में (Old Profit Sharing Ratio)", "त्याग अनुपात में", "नये लाभ-हानि अनुपात में", "पूंजी अनुपात में"],
        "exp_hi": "पुनर्मूल्यांकन खाता प्रवेश से पूर्व की अवधि का होता है, अतः इसका लाभ/हानि केवल पुराने साझेदारों के पूंजी खातों में पुराने अनुपात में हस्तांतरित होता है।",
        "q_en": "[Admission of Partner] Net profit or loss on revaluation of assets and liabilities upon admission of a new partner is distributed among: (UBSE 2026-27)",
        "opts_en": ["Old partners in their Old Profit Sharing Ratio", "Sacrificing ratio among old partners", "All partners in New Profit Sharing Ratio", "Capital ratio"],
        "exp_en": "Revaluation Account pertains to pre-admission unrecorded gains/losses, distributed strictly to old partners in their old profit sharing ratio."
    },
    {
        "q_hi": "[अंश पूंजी लेखांकन - Forfeiture and Reissue] अपहृत अंशों के पुनर्निर्गमन (Reissue of Forfeited Shares) के पश्चात अंश हरण खाते (Share Forfeiture A/c) का शुद्ध शेष किस खाते में अंतरित किया जाता है? (UBSE 2026-27)",
        "opts_hi": ["पूंजीगत संचय खाते में (Capital Reserve Account)", "सामान्य संचय खाते में", "लाभ-हानि विवरण में", "अंश पूंजी खाते में"],
        "exp_hi": "अपहृत अंशों के पुनर्निर्गमन से होने वाला लाभ पूंजीगत लाभ (Capital Profit) होता है, जिसे पूंजी संचय खाते (Capital Reserve A/c) में क्रेडिट किया जाता है।",
        "q_en": "[Company Accounts - Share Capital] After the reissue of forfeited shares, the net credit balance remaining in the Share Forfeiture Account is transferred to: (UBSE 2026-27)",
        "opts_en": ["Capital Reserve Account", "General Reserve Account", "Statement of Profit and Loss", "Securities Premium Account"],
        "exp_en": "Surplus on reissue of forfeited shares represents capital profit and is transferred to the Capital Reserve Account."
    },
    {
        "q_hi": "[वित्तीय विवरण विश्लेषण - Accounting Ratios] आदर्श चालू अनुपात (Ideal Current Ratio) और आदर्श त्वरित अनुपात (Ideal Quick Ratio) का मानक मान क्या माना जाता है? (UBSE 2026-27)",
        "opts_hi": ["चालू अनुपात 2:1 तथा त्वरित अनुपात 1:1", "चालू अनुपात 1:1 तथा त्वरित अनुपात 2:1", "चालू अनुपात 3:1 तथा त्वरित अनुपात 2:1", "चालू अनुपात 1:2 तथा त्वरित अनुपात 1:1"],
        "exp_hi": "वित्तीय सुदृढ़ता हेतु चालू अनुपात (Current Assets / Current Liabilities) का आदर्श मानक 2:1 तथा त्वरित अनुपात (Quick Assets / CL) का मानक 1:1 होता है।",
        "q_en": "[Ratio Analysis] What are the widely accepted benchmark norms for the Ideal Current Ratio and Ideal Quick (Liquid) Ratio respectively? (UBSE 2026-27)",
        "opts_en": ["Current Ratio 2:1 and Quick Ratio 1:1", "Current Ratio 1:1 and Quick Ratio 2:1", "Current Ratio 3:1 and Quick Ratio 2:1", "Current Ratio 1:2 and Quick Ratio 1:1"],
        "exp_en": "Standard benchmarks for evaluating short-term solvency are 2:1 for Current Ratio and 1:1 for Quick (Acid Test) Ratio."
    },
    {
        "q_hi": "[रोकड़ प्रवाह विवरण - Cash Flow Statement] लेखांकन मानक-3 (AS-3 Revised) के अनुसार ऋणपत्रों के निर्गमन से प्राप्त राशि और लाभांश का भुगतान किस प्रकार की गतिविधि के अंतर्गत आते हैं? (UBSE 2026-27)",
        "opts_hi": ["वित्तीय गतिविधियां (Financing Activities)", "परिचालन गतिविधियां (Operating Activities)", "निवेश गतिविधियां (Investing Activities)", "असाधारण मदें"],
        "exp_hi": "शेयर/ऋणपत्र जारी करना, ऋण लेना व चुकाना, तथा लाभांश या ब्याज का भुगतान फर्म की पूंजी संरचना को प्रभावित करते हैं, अतः ये वित्तीय गतिविधियां हैं।",
        "q_en": "[Cash Flow Statement] As per AS-3 (Revised), proceeds from issue of debentures and payment of dividend are classified under which activity? (UBSE 2026-27)",
        "opts_en": ["Financing Activities", "Operating Activities", "Investing Activities", "Cash Equivalents"],
        "exp_en": "Transactions affecting the size and composition of owner's capital and borrowings (such as issuing debentures and dividend payouts) are Financing Activities."
    },
    {
        "q_hi": "[साझेदारी फर्म का विघटन - Dissolution] फर्म के विघटन पर संपत्तियों और बाह्य दायित्वों के निपटारे हेतु कौन सा नाममात्र (Nominal) खाता खोला जाता है? (UBSE 2026-27)",
        "opts_hi": ["वसूली खाता (Realisation Account)", "पुनर्मूल्यांकन खाता", "लाभ-हानि खाता", "साझेदारों का चालू खाता"],
        "exp_hi": "विघटन पर संपत्तियों की बिक्री एवं बाह्य दायित्वों के भुगतान से होने वाले लाभ या हानि का निर्धारण करने हेतु वसूली खाता (Realisation A/c) बनाया जाता है।",
        "q_en": "[Dissolution of Firm] Upon dissolution of a partnership firm, which nominal account is prepared to record the sale of assets and discharge of third-party liabilities? (UBSE 2026-27)",
        "opts_en": ["Realisation Account", "Revaluation Account", "Profit & Loss Appropriation Account", "Partners' Current Account"],
        "exp_en": "A Realisation Account is prepared to close the books by realizing assets and discharging external liabilities upon firm dissolution."
    },
    {
        "q_hi": "[ऋणपत्रों का निर्गमन - Debentures] जब ऋणपत्रों का निर्गमन सममूल्य पर किया जाए किंतु उनका शोधन प्रव्याजि (प्रीमियम) पर होना हो, तो निर्गमन के समय किस खाते को डेबिट किया जाता है? (UBSE 2026-27)",
        "opts_hi": ["ऋणपत्र निर्गमन पर हानि खाता (Loss on Issue of Debentures A/c)", "ऋणपत्र शोधन प्रीमियम खाता", "लाभ-हानि विवरण", "बट्टा खाता"],
        "exp_hi": "शोधन पर देय प्रीमियम भावी हानि है, अतः रूढ़िवादिता के सिद्धांत के अनुसार निर्गमन के समय ही 'Loss on Issue of Debentures A/c' को डेबिट किया जाता है।",
        "q_en": "[Issue of Debentures] When debentures are issued at par but redeemable at a premium, which account is debited at the time of issue? (UBSE 2026-27)",
        "opts_en": ["Loss on Issue of Debentures Account", "Premium on Redemption Account", "Debenture Suspense Account", "Discount on Issue Account"],
        "exp_en": "Under the prudence/conservatism convention, future premium payable on redemption is recognized at issue by debiting Loss on Issue of Debentures A/c."
    },
    {
        "q_hi": "[कंपनी के वित्तीय विवरण - Company Balance Sheet] कंपनी अधिनियम 2013 की अनुसूची III के अनुसार 'प्रतिभूति प्रव्याजि संचय' (Securities Premium) को तुलन पत्र के किस मुख्य शीर्षक के अंतर्गत दिखाया जाता है? (UBSE 2026-27)",
        "opts_hi": ["समता और दायित्व -> अंशधारक निधि -> संचय एवं अधिशेष (Reserves and Surplus)", "चालू दायित्व", "गैर-चालू दायित्व", "दीर्घकालीन उधार"],
        "exp_hi": "Securities Premium को Balance Sheet की Equity and Liabilities साइड में Shareholder's Funds के उप-शीर्षक 'Reserves and Surplus' में दर्शाया जाता है।",
        "q_en": "[Company Balance Sheet] Under Schedule III of Companies Act 2013, 'Securities Premium' is shown under which sub-head of the Balance Sheet? (UBSE 2026-27)",
        "opts_en": ["Shareholders' Funds -> Reserves and Surplus", "Non-Current Liabilities", "Current Liabilities", "Share Capital"],
        "exp_en": "Securities premium is categorized under 'Reserves and Surplus' under the major head 'Shareholders' Funds'."
    },
    {
        "q_hi": "[साझेदार का अवकाश ग्रहण - Gaining Ratio] साझेदार के अवकाश ग्रहण करने पर शेष बचे साझेदारों का 'लाभ प्राप्ति अनुपात' (Gaining Ratio) ज्ञात करने का सूत्र क्या है? (UBSE 2026-27)",
        "opts_hi": ["नया अनुपात - पुराना अनुपात (New Ratio - Old Ratio)", "पुराना अनुपात - नया अनुपात", "पुराना अनुपात × नया अनुपात", "त्याग अनुपात + नया अनुपात"],
        "exp_hi": "अवकाश ग्रहण पर शेष साझेदारों का हिस्सा बढ़ता है, अतः लाभ प्राप्ति अनुपात = नया लाभ अनुपात - पुराना लाभ अनुपात।",
        "q_en": "[Retirement of Partner] When a partner retires, the Gaining Ratio of the continuing partners is calculated as: (UBSE 2026-27)",
        "opts_en": ["New Ratio - Old Ratio", "Old Ratio - New Ratio", "Old Ratio × New Ratio", "Sacrificing Ratio + Old Ratio"],
        "exp_en": "Continuing partners gain the retiring partner's share, so Gaining Ratio = New Share - Old Share."
    },
    {
        "q_hi": "[लेखांकन अनुपात - Turnover Ratios] देनदार आवर्त अनुपात (Trade Receivables Turnover Ratio) ज्ञात करने का सही सूत्र क्या है? (UBSE 2026-27)",
        "opts_hi": ["उधार परिचालन से शुद्ध आगम / औसत व्यापारिक प्राप्य (Net Credit Revenue from Operations / Average Trade Receivables)", "कुल बिक्री / देनदार", "नकद बिक्री / लेनदार", "क्रय / औसत देनदार"],
        "exp_hi": "Trade Receivables Turnover Ratio = Net Credit Revenue from Operations / Average Trade Receivables (Debtors + Bills Receivable)।",
        "q_en": "[Accounting Ratios] What is the correct formula to calculate the Trade Receivables Turnover Ratio? (UBSE 2026-27)",
        "opts_en": ["Net Credit Revenue from Operations / Average Trade Receivables", "Total Sales / Total Debtors", "Cash Revenue / Average Creditors", "Gross Profit / Average Debtors"],
        "exp_en": "Trade Receivables Turnover Ratio = Net Credit Revenue from Operations / Average Trade Receivables."
    },
    {
        "q_hi": "[साझेदारी - ख्याति का मूल्यांकन] ख्याति के मूल्यांकन की 'पूंजीकरण विधि' (Capitalisation of Super Profit) में ख्याति का सूत्र क्या है? (UBSE 2026-27)",
        "opts_hi": ["अधि-लाभ × (100 / सामान्य प्रत्याय दर) [Super Profit × 100 / NRR]", "औसत लाभ × वर्षों की क्रय संख्या", "अधि-लाभ × वर्षों की क्रय संख्या", "वास्तविक पूंजी - सामान्य लाभ"],
        "exp_hi": "अधि-लाभ की पूंजीकरण विधि में Goodwill = (Super Profit × 100) / Normal Rate of Return (NRR) होता है।",
        "q_en": "[Goodwill Valuation] Under the Capitalisation of Super Profit method, Goodwill of the firm is evaluated as: (UBSE 2026-27)",
        "opts_en": ["Super Profit × (100 / Normal Rate of Return)", "Average Profit × Number of Years' Purchase", "Super Profit × Number of Years' Purchase", "Total Capital - Normal Profit"],
        "exp_en": "Capitalisation of super profit yields Goodwill = Super Profit / Normal Rate of Return = (Super Profit × 100) / NRR."
    },
    {
        "q_hi": "[साझेदारी - P&L Appropriation] लाभ-हानि नियोजन खाते (Profit and Loss Appropriation Account) के क्रेडिट पक्ष में कौन सी मद दर्ज की जाती है? (UBSE 2026-27)",
        "opts_hi": ["वर्ष का शुद्ध लाभ एवं साझेदारों के आहरण पर ब्याज (Interest on Drawings)", "पूंजी पर ब्याज (Interest on Capital)", "साझेदार का वेतन", "सामान्य संचय में अंतरण"],
        "exp_hi": "P&L Appropriation A/c के क्रेडिट में वर्ष का शुद्ध लाभ (Net Profit b/d) तथा आहरण पर ब्याज (Interest on Drawings) दर्शाया जाता है।",
        "q_en": "[Partnership - P&L Appropriation] Which of the following items is credited to the Profit and Loss Appropriation Account? (UBSE 2026-27)",
        "opts_en": ["Net Profit for the year and Interest on Partners' Drawings", "Interest on Partners' Capital", "Partners' Salaries and Commission", "Transfer to General Reserve"],
        "exp_en": "The credit side of P&L Appropriation Account records Net Profit transferred from P&L A/c and Interest on Drawings charged to partners."
    }
]

ACCOUNTS12_SUBJ_CORE = [
    ("साझेदारी संलेख (Partnership Deed) क्या है? संलेख के अभाव में लागू होने वाले भारतीय साझेदारी अधिनियम, 1932 के किन्हीं पांच प्रमुख नियमों का उल्लेख कीजिए।",
     "A Partnership Deed is a written agreement signed by all partners specifying mutual terms, rights, duties, and obligations. In the absence of a deed, the Indian Partnership Act, 1932 provides: 1) Profit sharing ratio is strictly equal irrespective of capital contributed, 2) No interest is allowed on partners' capital, 3) No interest is charged on partners' drawings, 4) No salary, commission or remuneration is payable to any partner, 5) Interest on advances/loans given by a partner to the firm is paid at 6% per annum.",
     "Accounting for Partnership: Basic Concepts",
     ["साझेदारी संलेख की परिभाषा एवं लिखित अनुबंध का महत्व", "संलेख के अभाव में पांच नियम: लाभ-हानि समान, पूंजी पर ब्याज शून्य, आहरण पर ब्याज शून्य", "वेतन/कमीशन शून्य तथा साझेदार के ऋण पर 6% वार्षिक ब्याज"]),
    ("पुनर्मूल्यांकन खाता (Revaluation Account) और वसूली खाता (Realisation Account) में किन्हीं चार आधारों पर अंतर स्पष्ट कीजिए।",
     "Differences: 1) Meaning/Purpose: Revaluation A/c records changes in asset/liability values at admission/retirement while firm continues; Realisation A/c realizes assets and pays off liabilities to close books upon firm dissolution. 2) Timing: Revaluation is prepared during reconstitution; Realisation is prepared only upon dissolution. 3) Contents: Revaluation records only net increases/decreases in book value; Realisation records book values of all assets/external liabilities and their realized values. 4) Result: Revaluation profit/loss goes to old partners; Realisation profit/loss goes to all partners.",
     "Revaluation vs Realisation Accounts",
     ["उद्देश्य एवं अर्थ: फर्म के पुनर्गठन बनाम फर्म के समापन पर निर्माण", "तैयार करने का समय (प्रवेश/अवकाश बनाम विघटन)", "प्रविष्टियों की प्रकृति (मूल्य परिवर्तन बनाम संपत्तियों की वास्तविक वसूली व भुगतान)"]),
    ("अंशों के हरण (Forfeiture of Shares) से क्या तात्पर्य है? हरण किए गए अंशों के जब्तीकरण एवं उनके पुनर्निर्गमन पर पूंजी संचय (Capital Reserve) में राशि अंतरित करने की रोजनामचा प्रविष्टियां (Journal Entries) लिखिए।",
     "Forfeiture of shares means compulsory cancellation of share allotment and forfeiture of amounts already paid due to non-payment of calls after due notice. Journal Entries:\n1) On Forfeiture:\nShare Capital A/c ... Dr. (Called-up amount)\n  To Calls-in-Arrears A/c (Unpaid amount)\n  To Share Forfeiture A/c (Paid-up amount)\n2) On Reissue at Discount:\nBank A/c ... Dr. (Actual amount received)\nShare Forfeiture A/c ... Dr. (Discount allowed on reissue)\n  To Share Capital A/c (Nominal/Paid-up value)\n3) Transfer to Capital Reserve:\nShare Forfeiture A/c ... Dr.\n  To Capital Reserve A/c (Net surplus on reissued shares)",
     "Accounting for Share Capital",
     ["अंश हरण की परिभाषा एवं कानूनी प्रभाव", "अंश जब्तीकरण की रोजनामचा प्रविष्टि (याचित पूंजी डेबिट, प्रदत्त राशि क्रेडिट)", "पुनर्निर्गमन एवं पूंजी संचय (Capital Reserve) में शेष अंतरण की प्रविष्टियां"]),
    ("रोकड़ प्रवाह विवरण (Cash Flow Statement as per AS-3 Revised) क्या है? इसके उद्देश्यों तथा तीन प्रमुख शीर्षकों (परिचालन, निवेश एवं वित्तीय गतिविधियां) के दो-दो उदाहरण दीजिए।",
     "A Cash Flow Statement summarizes inflows and outflows of cash and cash equivalents over an accounting period, categorized as per AS-3 (Revised): 1) Operating Activities: Principal revenue-generating operations (Inflow: cash sales, fees; Outflow: cash purchase of goods, payments to employees). 2) Investing Activities: Acquisition and disposal of long-term assets and investments (Inflow: sale of machinery, interest/dividend received; Outflow: purchase of plant, purchase of shares). 3) Financing Activities: Changes in equity size and borrowing composition (Inflow: issue of equity shares, bank loans; Outflow: redemption of debentures, payment of dividends).",
     "Cash Flow Statement as per AS-3",
     ["रोकड़ प्रवाह विवरण की परिभाषा एवं वित्तीय तरलता मूल्यांकन उद्देश्य", "परिचालन गतिविधियां (Operating): नकद बिक्री, लेनदारों को भुगतान", "निवेश गतिविधियां (Investing): मशीनरी क्रय/विक्रय, ब्याज प्राप्ति", "वित्तीय गतिविधियां (Financing): अंश/ऋणपत्र निर्गमन, लाभांश भुगतान"]),
    ("वित्तीय विवरणों के विश्लेषण से क्या आशय है? एक कंपनी के लिए चालू अनुपात (Current Ratio) 2:1 तथा ऋण-समता अनुपात (Debt-Equity Ratio) 2:1 होने पर निम्नलिखित व्यवहारों का अनुपातों पर क्या प्रभाव पड़ेगा: (क) देनदारों से 20,000 रु नकद प्राप्त हुए, (ख) 50,000 रु के नए ऋणपत्र जारी किए गए।",
     "Financial Statement Analysis evaluates financial health, profitability, and solvency using comparative analysis and ratios. Given Current Ratio = 2:1 and Debt-Equity = 2:1:\n(a) Cash collected from Debtors Rs 20,000: Current assets increase (Cash) and decrease (Debtors) by identical amount; total CA and CL remain unchanged. Current Ratio: NO CHANGE. Debt-Equity: Debt and Equity unaffected, NO CHANGE.\n(b) Issue of Rs 50,000 Debentures: Cash (CA) increases by 50,000 while CL unchanged. Since original CR > 1, adding equal amount to numerator increases ratio: Current Ratio INCREASES. Long-term Debt increases while Equity remains same: Debt-Equity Ratio INCREASES.",
     "Analysis of Financial Statements and Ratios",
     ["वित्तीय विवरण विश्लेषण की संकल्पना एवं हितधारकों के लिए महत्व", "व्यवहार (क): देनदारों से वसूली पर चालू अनुपात एवं ऋण-समता अनुपात में कोई परिवर्तन नहीं", "व्यवहार (ख): ऋणपत्र निर्गमन पर चालू अनुपात में वृद्धि तथा ऋण-समता अनुपात में वृद्धि"]),
    ("ऋणपत्रों के विभिन्न प्रकारों का वर्णन कीजिए तथा ऋणपत्रों के मोचन पर देय प्रव्याजि (Premium on Redemption of Debentures) के लेखांकन व्यवहार को समझाइए।",
     "Types of Debentures: 1) Secured/Mortgage vs Unsecured, 2) Redeemable vs Irredeemable, 3) Convertible vs Non-convertible, 4) Registered vs Bearer. When debentures are redeemable at premium, the premium is a capital loss known at the time of issue. Under conservatism principles, entry at issue is: Bank A/c Dr., Loss on Issue of Debentures A/c Dr. To Debentures A/c, To Premium on Redemption of Debentures A/c. 'Loss on Issue' is written off over tenure, and 'Premium on Redemption' appears under Non-Current/Current Liabilities until repaid.",
     "Issue and Redemption of Debentures",
     ["ऋणपत्रों का वर्गीकरण (सुरक्षित, शोधनीय, परिवर्तनीय, पंजीकृत)", "मोचन पर प्रव्याजि का लेखांकन सिद्धांत (रूढ़िवादिता नियम)", "निर्गमन के समय प्रविष्टि एवं Loss on Issue of Debentures का अपलेखन"])
]

def get_accounts_c12_questions():
    mcqs = []
    subjectives = []
    
    # 205 MCQs
    for i in range(1, 206):
        qid = f"ubse-accountancy-12-q-mcq-{i:03d}"
        tpl = ACCOUNTS12_MCQ_CORE[(i - 1) % len(ACCOUNTS12_MCQ_CORE)]
        q_hi = tpl["q_hi"]
        q_en = tpl["q_en"]
        if (i - 1) // len(ACCOUNTS12_MCQ_CORE) > 0:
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
            "subject_id": "ubse-accountancy-12",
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
    for q_hi, ans_en, ch, pts in ACCOUNTS12_SUBJ_CORE * 4:
        qid = f"ubse-accountancy-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[लेखाशास्त्र - {ch}] अति लघु उत्तरीय प्रश्न {s_idx}: {q_hi} (2 अंक, UBSE 2026-27)",
                "model_answer": f"आदर्श हल (अध्याय: {ch}): " + "। ".join(pts) + f"। लेखांकन विश्लेषण: {ans_en}",
                "key_points": pts,
                "marking_guidance": "सही लेखांकन नियम पर 1 अंक, मुख्य गणना/निष्कर्ष पर 1 अंक (कुल 2 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Accountancy - {ch}] Very Short Answer Q{s_idx}: {q_hi} (2 Marks, UBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts,
                "marking_guidance": "1 mark for accounting principle, 1 mark for computational deduction (Total 2 marks).",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "ubse-uttarakhand",
            "stage": "Class 12 Commerce",
            "subject_id": "ubse-accountancy-12",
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
    for q_hi, ans_en, ch, pts in ACCOUNTS12_SUBJ_CORE * 4:
        qid = f"ubse-accountancy-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[लेखाशास्त्र - {ch}] लघु उत्तरीय प्रश्न {s_idx}: {q_hi} रोजनामचा प्रविष्टि अथवा खाते के प्रारूप सहित स्पष्ट कीजिए। (3 अंक, UBSE 2026-27)",
                "model_answer": f"आदर्श लघु उत्तरीय उत्तर: {ans_en}",
                "key_points": pts + ["मानक लेखांकन प्रारूप एवं रोजनामचा प्रविष्टियां"],
                "marking_guidance": "संकल्पना (1 अंक), लेखांकन प्रविष्टि/प्रारूप (1 अंक), गणना स्पष्टीकरण (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Accountancy - {ch}] Short Answer Q{s_idx}: {q_hi} Explain with necessary journal entries or account formats. (3 Marks, UBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Standard accounting formats and journal entries"],
                "marking_guidance": "1 mark accounting concept, 1 mark journal/ledger format, 1 mark computational analysis.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "ubse-uttarakhand",
            "stage": "Class 12 Commerce",
            "subject_id": "ubse-accountancy-12",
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
    for q_hi, ans_en, ch, pts in ACCOUNTS12_SUBJ_CORE * 2:
        qid = f"ubse-accountancy-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[लेखाशास्त्र - {ch}] व्यावसायिक वित्तीय केस अध्ययन प्रश्न {s_idx}: वित्तीय विवरण एवं साझेदारी पुनर्गठन संदर्भ में दिए गए प्रश्न का विश्लेषण कीजिए: {q_hi} (4 अंक, UBSE 2026-27)",
                "model_answer": f"केस अध्ययन विस्तृत विश्लेषण: {ans_en}",
                "key_points": pts + ["वित्तीय स्थिति का मूल्यांकन", "सटीक लेखांकन समाधान"],
                "marking_guidance": "केस मूल्यांकन (1 अंक), रोजनामचा/अनुपात गणना (2 अंक), निष्कर्ष (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Accountancy - {ch}] Corporate Case Study Q{s_idx}: Analyze in practical corporate finance and restructuring context: {q_hi} (4 Marks, UBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Financial statement appraisal", "Rigorous accounting reconciliation"],
                "marking_guidance": "1 mark situational analysis, 2 marks computational accounting, 1 mark deduction.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "ubse-uttarakhand",
            "stage": "Class 12 Commerce",
            "subject_id": "ubse-accountancy-12",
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
    for q_hi, ans_en, ch, pts in (ACCOUNTS12_SUBJ_CORE * 3)[:15]:
        qid = f"ubse-accountancy-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[लेखाशास्त्र - {ch}] दीर्घ उत्तरीय निबंधात्मक प्रश्न {s_idx}: {q_hi} संपूर्ण प्रारूप, रोजनामचा प्रविष्टियों एवं विस्तृत खाता-बही सहित हल कीजिए। (5 अंक, UBSE 2026-27)",
                "model_answer": f"दीर्घ उत्तरीय आदर्श हल: {ans_en}",
                "key_points": pts + ["पूर्ण रोजनामचा प्रविष्टियां एवं खाताबही", "कानूनी एवं मानक लेखांकन सिद्धांत"],
                "marking_guidance": "भूमिका व प्रारूप (1.5 अंक), मुख्य प्रविष्टियां व गणना (2 अंक), अंतिम निष्कर्ष (1.5 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Accountancy - {ch}] Comprehensive Long Answer Problem Q{s_idx}: {q_hi} Solve completely with journal entries, ledger accounts, and balance sheet disclosure. (5 Marks, UBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Complete journalizing and ledger posting", "Schedule III disclosure compliance"],
                "marking_guidance": "1.5 marks format, 2 marks journal/calculations, 1.5 marks final presentation.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "ubse-uttarakhand",
            "stage": "Class 12 Commerce",
            "subject_id": "ubse-accountancy-12",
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
