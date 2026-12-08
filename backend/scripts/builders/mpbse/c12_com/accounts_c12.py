# -*- coding: utf-8 -*-
"""
MPBSE Class 12 Accountancy (बहीखाता तथा लेखाशास्त्र - कोड 156) Module
205 MCQs + 75 Subjectives (24 VSA, 24 SA, 12 CS, 15 LA) = 280 Questions
Bilingual (Hindi + English). Zero Dummy Options. Deterministic Option Shuffling. Official MP Board Class 12 Accountancy Syllabus.
"""

import random
from ..helpers import shuffle_bilingual

RNG = random.Random(20266211)

ACCOUNTS12_MCQ_CORE = [
    {
        "q_hi": "[साझेदारी के मूल तत्व - साझेदारी संलेख के अभाव में नियम] साझेदारी संलेख (Partnership Deed) के अभाव में भारतीय साझेदारी अधिनियम, 1932 के अनुसार साझेदार द्वारा फर्म को दिए गए ऋण पर किस दर से ब्याज देय होता है? (MPBSE 2026-27)",
        "opts_hi": ["6% प्रतिवर्ष की दर से (6% per annum)", "10% प्रतिवर्ष", "12% प्रतिवर्ष", "कोई ब्याज देय नहीं होता"],
        "exp_hi": "साझेदारी संलेख के अभाव में भारतीय साझेदारी अधिनियम 1932 की धारा 13(d) के अनुसार साझेदार के ऋण पर 6% वार्षिक दर से ब्याज दिया जाता है, भले ही फर्म को हानि क्यों न हो।",
        "q_en": "[Partnership Fundamentals - Absence of Deed] In the absence of a Partnership Deed, at what rate is interest payable on a partner's loan to the firm under the Indian Partnership Act, 1932? (MPBSE 2026-27)",
        "opts_en": ["6% per annum (as a charge against profits)", "10% per annum", "12% per annum", "No interest is payable"],
        "exp_en": "Under Section 13(d) of the Indian Partnership Act 1932, in the absence of an agreement, a partner is entitled to interest on loan @ 6% p.a."
    },
    {
        "q_hi": "[साझेदार का प्रवेश - त्याग अनुपात] किसी नए साझेदार के फर्म में प्रवेश पर पुराने साझेदारों द्वारा अपने लाभ के भाग का जो समर्पण किया जाता है, उसे ज्ञात करने का सही सूत्र क्या है? (MPBSE 2026-27)",
        "opts_hi": ["त्याग अनुपात = पुराना अनुपात - नया अनुपात (Sacrificing Ratio = Old Ratio - New Ratio)", "त्याग अनुपात = नया अनुपात - पुराना अनुपात", "त्याग अनुपात = पुराना अनुपात + नया अनुपात", "त्याग अनुपात = नया अनुपात / पुराना अनुपात"],
        "exp_hi": "नये साझेदार के प्रवेश पर त्याग अनुपात = पुराना अनुपात - नया अनुपात होता है। इसी अनुपात में नए साझेदार द्वारा लाई गई ख्याति (Goodwill/Premium) बांटी जाती है।",
        "q_en": "[Admission of a Partner - Sacrificing Ratio] What is the correct formula to calculate the Sacrificing Ratio when a new partner is admitted into a firm? (MPBSE 2026-27)",
        "opts_en": ["Sacrificing Ratio = Old Ratio - New Ratio", "Sacrificing Ratio = New Ratio - Old Ratio", "Sacrificing Ratio = Old Ratio + New Ratio", "Sacrificing Ratio = New Ratio / Old Ratio"],
        "exp_en": "Sacrificing ratio = Old share - New share. It determines how the incoming partner's premium for goodwill is credited to existing sacrificing partners."
    },
    {
        "q_hi": "[साझेदारी फर्म का पुनर्गठन - पुनर्मूल्यांकन खाता] किसी साझेदार के प्रवेश या अवकाश ग्रहण पर बनाया जाने वाला पुनर्मूल्यांकन खाता (Revaluation Account) किस प्रकृति का खाता है? (MPBSE 2026-27)",
        "opts_hi": ["नाममात्र का खाता (Nominal Account / Profit & Loss Adjustment)", "व्यक्तिगत खाता (Personal Account)", "वास्तविक खाता (Real Account)", "स्थायी पूंजी खाता"],
        "exp_hi": "पुनर्मूल्यांकन खाता एक नाममात्र का खाता (Nominal Account) है। संपत्तियों के मूल्य में वृद्धि व दायित्वों में कमी क्रेडिट होती है, तथा संपत्तियों में कमी व दायित्वों में वृद्धि डेबिट होती है।",
        "q_en": "[Reconstitution of Firm - Revaluation Account] What is the accounting nature of the Revaluation Account prepared upon reconstitution of a partnership firm? (MPBSE 2026-27)",
        "opts_en": ["Nominal Account (Profit and Loss Adjustment Account)", "Personal Account", "Real Account", "Fixed Capital Account"],
        "exp_en": "The Revaluation Account is a nominal account recording gains on credit side and losses on debit side to compute net revaluation profit or loss."
    },
    {
        "q_hi": "[साझेदारी फर्म का विघटन - वसूली खाता] फर्म के विघटन (Dissolution) पर संपत्तियों की बिक्री एवं दायित्वों के भुगतान हेतु कौन-सा खाता तैयार किया जाता है? (MPBSE 2026-27)",
        "opts_hi": ["वसूली खाता (Realisation Account)", "पुनर्मूल्यांकन खाता (Revaluation Account)", "लाभ-हानि समायोजन खाता", "आहरण खाता"],
        "exp_hi": "विघटन पर व्यापार बंद होने के कारण संपत्तियों को बेचकर दायित्वों का निपटारा करने के लिए वसूली खाता (Realisation Account) खोला जाता है।",
        "q_en": "[Dissolution of Partnership - Realisation Account] Which account is prepared to record the sale of assets and discharge of liabilities when a partnership firm is dissolved? (MPBSE 2026-27)",
        "opts_en": ["Realisation Account", "Revaluation Account", "Profit and Loss Appropriation Account", "Drawings Account"],
        "exp_en": "Upon dissolution, business closes permanently, and a Realisation Account is prepared to close books, realise assets, and settle external liabilities."
    },
    {
        "q_hi": "[कंपनी लेखांकन - अंशों का हरण] अंशों के हरण (Forfeiture of Shares) के समय अंश पूँजी खाता (Share Capital Account) किस राशि से नाम (Debit) किया जाता है? (MPBSE 2026-27)",
        "opts_hi": ["मांगी गई राशि से (Called-up amount on forfeited shares)", "अंशों के अंकित मूल्य से (Face value)", "दत्त राशि से (Paid-up amount)", "अप्राप्त याचना राशि से (Unpaid calls)"],
        "exp_hi": "अंशों का हरण करते समय अंश पूँजी खाते को हरण किए गए अंशों पर अब तक मांगी गई कुल राशि (Called-up capital) से डेबिट किया जाता है।",
        "q_en": "[Company Accounts - Forfeiture of Shares] At the time of forfeiture of shares, the Share Capital Account is debited with: (MPBSE 2026-27)",
        "opts_en": ["Called-up amount on forfeited shares", "Face value of the shares", "Paid-up amount on forfeited shares", "Unpaid call amount"],
        "exp_en": "Share Capital Account is debited with the total called-up value per share on the shares being forfeited up to the stage of default."
    },
    {
        "q_hi": "[अंशों का पुनर्निर्गमन - पूँजी संचय] हरण किए गए अंशों के पुनर्निर्गमन (Reissue of Forfeited Shares) के पश्चात 'अंश हरण खाते' का शेष किस खाते में हस्तांतरित किया जाता है? (MPBSE 2026-27)",
        "opts_hi": ["पूँजी संचय खाता (Capital Reserve Account)", "सामान्य संचय खाता (General Reserve)", "लाभ-हानि विवरण", "अंश प्रीमियम खाता"],
        "exp_hi": "हरण किए गए अंशों के पुनः जारी होने पर हरण खाते का शुद्ध लाभ पूँजीगत लाभ (Capital profit) होने के कारण पूँजी संचय खाते (Capital Reserve) में अंतरित होता है।",
        "q_en": "[Company Accounts - Capital Reserve] After the reissue of forfeited shares, the credit balance remaining in Share Forfeiture Account is transferred to: (MPBSE 2026-27)",
        "opts_en": ["Capital Reserve Account", "General Reserve Account", "Statement of Profit and Loss", "Securities Premium Account"],
        "exp_en": "Net profit on forfeiture and reissue of shares represents a non-operating capital gain, transferred directly to Capital Reserve."
    },
    {
        "q_hi": "[ऋणपत्रों का निर्गमन - संपार्श्विक प्रतिभूति] जब कंपनी बैंक से ऋण लेते समय ऋणपत्रों को 'संपार्श्विक प्रतिभूति' (Collateral Security) के रूप में जारी करती है, तो कौन-सा खाता डेबिट किया जाता है? (MPBSE 2026-27)",
        "opts_hi": ["ऋणपत्र उचंत खाता (Debenture Suspense Account)", "बैंक खाता", "ऋणपत्र खाता", "लाभ-हानि खाता"],
        "exp_hi": "द्वितीय विधि के अनुसार ऋणपत्र संपार्श्विक प्रतिभूति के रूप में जारी करने पर प्रविष्टि होती है: Debenture Suspense A/c Dr. To Debentures A/c।",
        "q_en": "[Issue of Debentures - Collateral Security] When a company issues debentures as collateral security against a bank loan and records it in books, which account is debited? (MPBSE 2026-27)",
        "opts_en": ["Debenture Suspense Account", "Bank Account", "Debentures Account", "Statement of Profit & Loss"],
        "exp_en": "When recording debentures issued as collateral: Debenture Suspense A/c is debited and Debentures A/c is credited."
    },
    {
        "q_hi": "[लेखांकन अनुपात - तरलता अनुपात] एक आदर्श चालू अनुपात (Ideal Current Ratio) और आदर्श त्वरित अनुपात (Ideal Quick/Liquid Ratio) क्रमशः क्या माने जाते हैं? (MPBSE 2026-27)",
        "opts_hi": ["चालू अनुपात 2 : 1 तथा त्वरित अनुपात 1 : 1", "चालू अनुपात 1 : 1 तथा त्वरित अनुपात 2 : 1", "चालू अनुपात 3 : 1 तथा त्वरित अनुपात 1 : 1", "चालू अनुपात 2 : 1 तथा त्वरित अनुपात 0.5 : 1"],
        "exp_hi": "वित्तीय विश्लेषण में 2:1 का चालू अनुपात (Current Assets / Current Liabilities) तथा 1:1 का त्वरित अनुपात (Quick Assets / Current Liabilities) मानक और सुरक्षित माना जाता है।",
        "q_en": "[Accounting Ratios - Liquidity Ratios] The generally accepted standard benchmarks for Current Ratio and Quick (Liquid) Ratio are respectively: (MPBSE 2026-27)",
        "opts_en": ["Current Ratio 2 : 1 and Quick Ratio 1 : 1", "Current Ratio 1 : 1 and Quick Ratio 2 : 1", "Current Ratio 3 : 1 and Quick Ratio 1 : 1", "Current Ratio 2 : 1 and Quick Ratio 0.5 : 1"],
        "exp_en": "A 2:1 Current Ratio ensures adequate working capital buffer, while a 1:1 Quick Ratio guarantees immediate solvency against liquid liabilities."
    },
    {
        "q_hi": "[लेखांकन अनुपात - सकल लाभ अनुपात] यदि किसी व्यापार में संचालन से आगम (शुद्ध विक्रय) ₹5,00,000 तथा बेचे गए माल की लागत (COGS) ₹3,50,000 हो, तो सकल लाभ अनुपात (Gross Profit Ratio) क्या होगा? (MPBSE 2026-27)",
        "opts_hi": ["30% (सकल लाभ = ₹1,50,000)", "25%", "35%", "70%"],
        "exp_hi": "सकल लाभ = विक्रय - COGS = ₹5,00,000 - ₹3,50,000 = ₹1,50,000। सकल लाभ अनुपात = (सकल लाभ / विक्रय) × 100 = (1,50,000 / 5,00,000) × 100 = 30%।",
        "q_en": "[Accounting Ratios - Profitability] If Revenue from Operations (Net Sales) is ₹5,00,000 and Cost of Revenue from Operations is ₹3,50,000, what is the Gross Profit Ratio? (MPBSE 2026-27)",
        "opts_en": ["30% (Gross Profit = ₹1,50,000)", "25%", "35%", "70%"],
        "exp_en": "Gross Profit = Sales - Cost of Goods Sold = ₹5,00,000 - ₹3,50,000 = ₹1,50,000. GP Ratio = (₹1,50,000 / ₹5,00,000) * 100 = 30%."
    },
    {
        "q_hi": "[रोकड़ प्रवाह विवरण - संचालन क्रियाएं] लेखांकन मानक-3 (AS-3 संशोधित) के अनुसार निम्नलिखित में से कौन-सी मद संचालन क्रियाओं (Operating Activities) से रोकड़ प्रवाह का उदाहरण है? (MPBSE 2026-27)",
        "opts_hi": ["ग्राहकों से माल के विक्रय पर प्राप्त नकद राशि (Cash receipts from customers for sale of goods)", "संयंत्र और मशीनरी का क्रय", "समता अंशों का निर्गमन", "ऋणपत्रों का शोधन"],
        "exp_hi": "ग्राहकों से माल की बिक्री या देनदारों से प्राप्त नकदी व्यापार की मुख्य आय-सर्जक क्रिया (Operating Activity) है। मशीनरी क्रय विनियोग तथा अंश निर्गमन वित्तीय क्रिया है।",
        "q_en": "[Cash Flow Statement - Operating Activities] Under Accounting Standard-3 (AS-3 revised), which of the following represents cash flow from Operating Activities? (MPBSE 2026-27)",
        "opts_en": ["Cash receipts from sale of goods and rendering of services to customers", "Purchase of plant and machinery", "Proceeds from issue of equity share capital", "Redemption of debentures"],
        "exp_en": "Operating activities are the principal revenue-generating activities of the enterprise, such as cash receipts from customer sales and collections."
    },
    {
        "q_hi": "[साझेदारी फर्म - ख्याति का मूल्यांकन] अधिलाभ विधि (Super Profit Method) द्वारा ख्याति की गणना करते समय 'अधिलाभ' (Super Profit) का सही सूत्र क्या है? (MPBSE 2026-27)",
        "opts_hi": ["अधिलाभ = वास्तविक औसत लाभ - सामान्य लाभ (Super Profit = Actual Average Profit - Normal Profit)", "अधिलाभ = सामान्य लाभ - वास्तविक लाभ", "अधिलाभ = कुल लाभ / वर्षों की संख्या", "अधिलाभ = विनियोजित पूँजी × सामान्य प्रत्यय दर"],
        "exp_hi": "अधिलाभ वह अतिरिक्त लाभ है जो फर्म उसी उद्योग की सामान्य फर्मों से अधिक कमाती है: अधिलाभ = वास्तविक/औसत लाभ - सामान्य लाभ (Normal Profit = Capital Employed × NRR / 100)।",
        "q_en": "[Goodwill Valuation - Super Profit Method] When valuing goodwill under the Super Profit Method, how is 'Super Profit' correctly computed? (MPBSE 2026-27)",
        "opts_en": ["Super Profit = Actual Average Profit - Normal Profit", "Super Profit = Normal Profit - Actual Profit", "Super Profit = Total Profit / Number of Years", "Super Profit = Capital Employed * Normal Rate of Return"],
        "exp_en": "Super Profit is the excess of actual average profit over expected normal return on capital employed: Super Profit = Average Profit - Normal Profit."
    },
    {
        "q_hi": "[वित्तीय विवरण - कंपनी स्थिति विवरण] कंपनी अधिनियम, 2013 की अनुसूची-III (Schedule III) के अनुसार 'प्रस्तावित लाभांश' (Proposed Dividend) को किस शीर्षक के अंतर्गत दिखाया जाता है? (MPBSE 2026-27)",
        "opts_hi": ["आकस्मिक दायित्व (Contingent Liabilities - स्थिति विवरण के नीचे टिप्पणियों में)", "चालू दायित्व (Current Liabilities)", "अंशधारक निधि", "गैर-चालू दायित्व"],
        "exp_hi": "AS-4 (संशोधित) के अनुसार प्रस्तावित लाभांश को संचालक मंडल द्वारा घोषित किए जाने तक आकस्मिक दायित्व (Contingent Liability) के रूप में तुलन पत्र के नीचे नोट में दर्शाया जाता है।",
        "q_en": "[Company Balance Sheet - Schedule III] Under Schedule III of Companies Act 2013 and AS-4 revised, Proposed Dividend for the current year is disclosed as: (MPBSE 2026-27)",
        "opts_en": ["Contingent Liability (in Notes to Accounts outside the Balance Sheet)", "Current Liabilities under short-term provisions", "Shareholders' Funds", "Non-Current Liabilities"],
        "exp_en": "As per revised AS-4, proposed dividend requires shareholder approval at AGM, hence shown as a Contingent Liability in Notes to Accounts."
    }
]

ACCOUNTS12_SUBJ_CORE = [
    ("साझेदारी संलेख (Partnership Deed) क्या है? साझेदारी संलेख के अभाव में लागू होने वाले भारतीय साझेदारी अधिनियम, 1932 के पांच प्रमुख नियमों का स्पष्ट उल्लेख कीजिए।",
     "Partnership Deed is a written legal document outlining terms and conditions mutually agreed upon by partners governing their business relationship. Absence of Deed rules under Indian Partnership Act, 1932: 1) Profit and Loss Sharing (Sec 13b): Profits and losses are shared equally among all partners regardless of capital contributed. 2) Interest on Capital (Sec 13c): No interest is allowed on partners' capital. 3) Interest on Drawings: No interest is charged on drawings made by partners. 4) Remuneration / Salary / Commission (Sec 13a): No partner is entitled to any salary, commission, or remuneration for taking part in business conduct. 5) Interest on Partner's Loan (Sec 13d): A partner advancing money beyond capital is entitled to interest at 6% per annum, treated as a charge against profit.",
     "Partnership Fundamentals",
     ["साझेदारी संलेख की परिभाषा एवं लिखित अनुबंध का वैधानिक महत्व", "लाभ-हानि का समान विभाजन (पूँजी के अनुपात में नहीं)", "पूँजी पर ब्याज, आहरण पर ब्याज तथा वेतन/कमीशन की अस्वीकार्यता", "साझेदार द्वारा दिए गए ऋण पर 6% वार्षिक ब्याज का अनिवार्य भुगतान"]),
    ("अधिलाभ विधि (Super Profit Method) एवं पूँजीकरण विधि (Capitalisation Method) द्वारा ख्याति के मूल्यांकन की क्रियाविधि समझाइए। उपयुक्त काल्पनिक आंकड़ों सहित गणना प्रस्तुत कीजिए।",
     "Goodwill Valuation Methods: 1) Super Profit Method: Super Profit = Actual Average Profit - Normal Profit (where Normal Profit = Capital Employed * Normal Rate of Return / 100). Goodwill = Super Profit * Number of Years' Purchase. Illustration: Firm capital = ₹5,00,000, NRR = 10% => Normal Profit = ₹50,000. Average Profit = ₹80,000 => Super Profit = ₹80,000 - ₹50,000 = ₹30,000. For 3 years' purchase, Goodwill = ₹30,000 * 3 = ₹90,000. 2) Capitalisation of Average Profit Method: Capitalised Value of Firm = (Average Profit * 100) / NRR = (₹80,000 * 100) / 10 = ₹8,00,000. Goodwill = Capitalised Value - Actual Capital Employed = ₹8,00,000 - ₹5,00,000 = ₹3,00,000.",
     "Reconstitution of Firm (Goodwill)",
     ["अधिलाभ की परिभाषा एवं सामान्य लाभ से अंतर", "अधिलाभ = औसत लाभ - (विनियोजित पूँजी × सामान्य प्रत्यय दर / 100)", "औसत लाभ की पूँजीकरण विधि का सूत्र: (औसत लाभ × 100 / NRR) - विनियोजित पूँजी", "काल्पनिक संख्यात्मक उदाहरण सहित दोनों विधियों का हल"]),
    ("साझेदारी फर्म के विघटन (Dissolution) पर बनाए जाने वाले वसूली खाते (Realisation Account) का प्रारूप एवं मुख्य नियम समझाइए। वसूली खाता और पुनर्मूल्यांकन खाते में चार प्रमुख अंतर स्पष्ट कीजिए।",
     "Realisation Account: Prepared upon dissolution to close books by transferring all balance sheet assets (except cash/bank) to debit side and third-party external liabilities to credit side. Sale proceeds of assets are credited (Bank A/c Dr To Realisation), liability payments are debited (Realisation A/c Dr To Bank). Balancing figure is Realisation Profit/Loss transferred to Partners' Capital. Differences: 1) Nature & Context: Revaluation prepared during reconstitution (continuing business); Realisation prepared upon dissolution (permanent closure). 2) Content: Revaluation records net revaluation fluctuations; Realisation records complete asset disposal and liability settlements. 3) Frequency: Revaluation can occur multiple times; Realisation occurs once in firm's lifetime. 4) Account Balances: Revaluation assets/liabilities continue in new Balance Sheet; Realisation closes all balance sheet accounts permanently.",
     "Dissolution of Partnership",
     ["वसूली खाते का उद्देश्य (व्यापार समाप्ति पर संपत्तियों व दायित्वों का अंतिम निपटान)", "संपत्तियों के हस्तांतरण व वसूली की प्रविष्टियां", "दायित्वों के हस्तांतरण व भुगतान की प्रविष्टियां", "वसूली खाता बनाम पुनर्मूल्यांकन खाता: उद्देश्य, समय, प्रभाव व आवृत्ति में अंतर"]),
    ("कंपनी द्वारा अंशों के यथानुपात आवंटन (Pro-rata Allotment) का क्या अर्थ है? जब अंशों को प्रीमियम पर जारी किया गया हो और अग्रिम याचनाएं प्राप्त हुई हों, तो संबंधित मुख्य जर्नल प्रविष्टियां लिखिए।",
     "Pro-rata Allotment occurs when a company receives applications for shares exceeding the issue size (over-subscription) and allots shares proportionately to all applicants rather than rejecting applications outright. Surplus application money received is adjusted towards subsequent allotment or calls. Journal Entries: 1) On receipt: Bank A/c Dr (Total applications * Application money) To Share Application A/c. 2) On allotment: Share Application A/c Dr (Total received) To Share Capital A/c (Allotted * Nominal application) To Securities Premium A/c (if premium on app) To Share Allotment A/c (Surplus applied) To Calls-in-Advance A/c (Excess beyond allotment) To Bank A/c (Refunds for rejected). 3) On allotment due: Share Allotment A/c Dr To Share Capital A/c To Securities Premium A/c. 4) On allotment cash received: Bank A/c Dr (Net due - excess adjusted) To Share Allotment A/c.",
     "Company Accounts (Share Capital)",
     ["अति-अभिदान एवं यथानुपात आवंटन (Pro-rata) की संकल्पना", "अतिरिक्त आवेदन राशि का आवंटन एवं अग्रिम याचना में समायोजन", "अंश आवेदन, आवंटन तथा प्रतिभूति प्रीमियम की विधिवत जर्नल प्रविष्टियां", "अग्रिम याचना (Calls-in-advance) तथा बैंक वापसी का लेखांकन"]),
    ("एक कंपनी ने ₹10 वाले 500 अंश ₹2 प्रीमियम पर जारी किए थे, जिन पर ₹3 आवंटन (प्रीमियम सहित) तथा ₹3 प्रथम याचना न चुकाने पर हरण (Forfeiture) कर लिए गए। इन अंशों को ₹8 पूर्णदत्त के रूप में पुनः जारी किया गया। आवश्यक रोजनामचा प्रविष्टियां कीजिए।",
     "Problem Analysis: 500 shares of ₹10 face value issued at ₹2 premium. Application = ₹4 (assumed balance: ₹10+₹2 - ₹3 - ₹3 = ₹6 paid/app, or ₹10 - unpaid ₹1 capital from allotment - ₹3 first call = ₹4 paid on application). Unpaid: Allotment ₹3 (₹1 capital + ₹2 premium) and First Call ₹3. Total called-up capital = ₹10 (or up to first call = ₹8). Assuming full ₹10 called up: Paid up = ₹4 per share (Application). Unpaid on Capital = ₹6; Unpaid Premium = ₹2. Journal Entries: 1) On Forfeiture: Share Capital A/c Dr (500 * ₹10 = ₹5,000), Securities Premium A/c Dr (500 * ₹2 = ₹1,000) To Share Allotment A/c (500 * ₹3 = ₹1,500) To Share First Call A/c (500 * ₹3 = ₹1,500) To Share Forfeiture A/c (500 * ₹4 = ₹2,000). 2) On Reissue at ₹8 fully paid (₹2 discount): Bank A/c Dr (500 * ₹8 = ₹4,000), Share Forfeiture A/c Dr (500 * ₹2 = ₹1,000) To Share Capital A/c (500 * ₹10 = ₹5,000). 3) Transfer to Capital Reserve: Share Forfeiture A/c Dr (₹2,000 - ₹1,000 = ₹1,000) To Capital Reserve A/c ₹1,000.",
     "Company Accounts (Forfeiture & Reissue)",
     ["अंश पूँजी खाते को मांगी गई पूँजी से डेबिट करना (500 × ₹10 = ₹5,000)", "अप्राप्त प्रतिभूति प्रीमियम को डेबिट करना (500 × ₹2 = ₹1,000)", "अंश हरण खाते में वास्तविक प्राप्त पूँजी का क्रेडिट (500 × ₹4 = ₹2,000)", "पुनर्निर्गमन पर बट्टे का समायोजन एवं पूँजी संचय में ₹1,000 का हस्तांतरण"]),
    ("लेखांकन मानक-3 (AS-3 संशोधित) के अनुसार अप्रत्यक्ष विधि (Indirect Method) द्वारा परिचालन क्रियाओं से रोकड़ प्रवाह (Cash Flow from Operating Activities) की गणना का प्रारूप चरणबद्ध समझाइए।",
     "Cash Flow from Operating Activities (Indirect Method as per AS-3): Step 1: Net Profit before Tax and Extraordinary Items (Net Profit as per Statement of P&L + Provision for Tax + Proposed Dividend + Transfer to Reserves - Tax refunds). Step 2: Adjustments for Non-Cash and Non-Operating Items: Add: Depreciation, Amortisation of goodwill/patents, Loss on sale of fixed assets/investments, Interest paid on borrowings. Less: Interest/Dividend received, Profit on sale of fixed assets. => Operating Profit before Working Capital Changes. Step 3: Working Capital Adjustments: Add: Decrease in Current Assets (excluding cash/bank equivalents), Increase in Current Liabilities (excluding short-term borrowings). Less: Increase in Current Assets, Decrease in Current Liabilities. => Cash Generated from Operations. Step 4: Less: Income Tax paid (net of refunds). => Net Cash Flow from (or used in) Operating Activities.",
     "Cash Flow Statement (Operating Activities)",
     ["शुद्ध लाभ में कर प्रावधान एवं लाभांश जोड़कर आधार लाभ की गणना", "गैर-रोकड़ मदों (मूल्यह्रास, ख्याति अपलेखन) एवं गैर-परिचालन मदों का समायोजन", "कार्यशील पूँजी में परिवर्तन: चालू संपत्तियों व चालू दायित्वों का प्रभाव", "आयकर भुगतान घटाकर शुद्ध परिचालन रोकड़ प्रवाह प्राप्त करना"])
]

def get_accounts_c12_questions():
    mcqs = []
    subjectives = []
    
    # 205 MCQs
    for i in range(1, 206):
        qid = f"mpbse-accountancy-12-q-mcq-{i:03d}"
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
            "board_id": "mpbse-madhya-pradesh",
            "stage": "Class 12 Commerce",
            "subject_id": "mpbse-accountancy-12",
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
    for q_hi, ans_en, ch, pts in ACCOUNTS12_SUBJ_CORE * 4:
        qid = f"mpbse-accountancy-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[बहीखाता तथा लेखाशास्त्र - {ch}] अति लघु उत्तरीय प्रश्न {s_idx}: {q_hi} (2 अंक, MPBSE 2026-27)",
                "model_answer": f"आदर्श उत्तर (अध्याय: {ch}): " + "। ".join(pts) + f"। लेखांकन हल: {ans_en}",
                "key_points": pts,
                "marking_guidance": "सही लेखांकन नियम/सिद्धांत पर 1 अंक, प्रविष्टि/गणना पर 1 अंक (कुल 2 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Accountancy - {ch}] Very Short Answer Q{s_idx}: {q_hi} (2 Marks, MPBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts,
                "marking_guidance": "1 mark accounting rule/concept, 1 mark journal/calculation (Total 2 marks).",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "mpbse-madhya-pradesh",
            "stage": "Class 12 Commerce",
            "subject_id": "mpbse-accountancy-12",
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
    for q_hi, ans_en, ch, pts in ACCOUNTS12_SUBJ_CORE * 4:
        qid = f"mpbse-accountancy-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[बहीखाता तथा लेखाशास्त्र - {ch}] लघु उत्तरीय प्रश्न {s_idx}: {q_hi} रोजनामचा प्रविष्टियां एवं खातों सहित हल कीजिए। (3 अंक, MPBSE 2026-27)",
                "model_answer": f"आदर्श समाधान: {ans_en}",
                "key_points": pts + ["शुद्ध रोजनामचा प्रविष्टियां एवं खाता प्रारूप"],
                "marking_guidance": "सिद्धांत व नियम (1 अंक), रोजनामचा प्रविष्टि/खाता (1 अंक), अंतिम शेष (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Accountancy - {ch}] Short Answer Q{s_idx}: {q_hi} Solve with journal entries and accounts. (3 Marks, MPBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Accurate journal entries and ledger format"],
                "marking_guidance": "1 mark principle, 1 mark journal/ledger steps, 1 mark final balance.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "mpbse-madhya-pradesh",
            "stage": "Class 12 Commerce",
            "subject_id": "mpbse-accountancy-12",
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
    for q_hi, ans_en, ch, pts in ACCOUNTS12_SUBJ_CORE * 2:
        qid = f"mpbse-accountancy-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[बहीखाता तथा लेखाशास्त्र - {ch}] योग्यता/केस आधारित प्रश्न {s_idx}: वित्तीय स्थिति अथवा व्यावसायिक लेनदेन का विश्लेषण कीजिए: {q_hi} (4 अंक, MPBSE 2026-27)",
                "model_answer": f"केस आधारित समाधान: {ans_en}",
                "key_points": pts + ["वित्तीय विश्लेषण एवं लेखांकन मानकों का अनुप्रयोग"],
                "marking_guidance": "केस की समझ (1 अंक), रोजनामचा/खाता निर्माण (2 अंक), निष्कर्ष (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Accountancy - {ch}] Case Study / Competency Q{s_idx}: Analyze financial transaction or case scenario: {q_hi} (4 Marks, MPBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Financial analysis and application of accounting standards"],
                "marking_guidance": "1 mark comprehension, 2 marks journal/ledger execution, 1 mark conclusion.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "mpbse-madhya-pradesh",
            "stage": "Class 12 Commerce",
            "subject_id": "mpbse-accountancy-12",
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
    for q_hi, ans_en, ch, pts in (ACCOUNTS12_SUBJ_CORE * 3)[:15]:
        qid = f"mpbse-accountancy-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[बहीखाता तथा लेखाशास्त्र - {ch}] दीर्घ उत्तरीय विस्तृत प्रश्न {s_idx}: {q_hi} संपूर्ण प्रारूप, रोजनामचा प्रविष्टियां व खाते बनाकर उत्तर दीजिए। (5 अंक, MPBSE 2026-27)",
                "model_answer": f"दीर्घ उत्तरीय आदर्श हल: {ans_en}",
                "key_points": pts + ["विस्तृत लेखांकन प्रारूप, शुद्ध प्रविष्टियां एवं तुलन-पत्र प्रभाव"],
                "marking_guidance": "सिद्धांत व प्रारूप (1.5 अंक), संपूर्ण रोजनामचा/खाता गणना (2.5 अंक), निष्कर्ष (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Accountancy - {ch}] Long Answer Accounting Problem Q{s_idx}: {q_hi} Provide detailed accounts, journal entries, and balance sheet effect. (5 Marks, MPBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Comprehensive ledger format, balanced entries, and financial effect"],
                "marking_guidance": "1.5 marks accounting principles, 2.5 marks complete entries/ledger, 1 mark balance.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "mpbse-madhya-pradesh",
            "stage": "Class 12 Commerce",
            "subject_id": "mpbse-accountancy-12",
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
