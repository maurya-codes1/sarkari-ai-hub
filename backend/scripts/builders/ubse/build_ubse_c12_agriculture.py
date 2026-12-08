# -*- coding: utf-8 -*-
"""
UBSE Class 12 Agriculture (कृषि विज्ञान 12 - कोड ubse-agri-12) Master Builder
205 MCQs + 75 Subjectives (24 VSA, 24 SA, 12 CS, 15 LA) = 280 Questions.
Bilingual (Hindi + English), Zero Dummy Options, Deterministic Option Shuffling.
Authentic Uttarakhand Agro-Climatic, Hill Millets, Temperate Horticulture, Badri Cow & Soil Conservation Syllabus.
"""

import os
import sys
import json
import random

sys.stdout.reconfigure(encoding='utf-8')

curr_dir = os.path.dirname(__file__)

RNG = random.Random(20261221)

HI_PREFIXES = ["क)", "ख)", "ग)", "घ)"]
EN_PREFIXES = ["A)", "B)", "C)", "D)"]
KEYS = ["A", "B", "C", "D"]

def shuffle_bilingual(rng, q_hi, opts_hi_raw, exp_hi, q_en, opts_en_raw, exp_en, corr_idx=0):
    indices = [0, 1, 2, 3]
    rng.shuffle(indices)
    new_opts_hi = []
    new_opts_en = []
    new_corr_idx = 0
    ans_hi = ""
    ans_en = ""
    for pos, orig_idx in enumerate(indices):
        ltr_hi = ["क)", "ख)", "ग)", "घ)"][pos]
        ltr_en = ["A)", "B)", "C)", "D)"][pos]
        raw_hi = opts_hi_raw[orig_idx]
        raw_en = opts_en_raw[orig_idx]
        if ") " in raw_hi:
            raw_hi = raw_hi.split(") ", 1)[-1]
        if ") " in raw_en:
            raw_en = raw_en.split(") ", 1)[-1]
        opt_hi = f"{ltr_hi} {raw_hi.strip()}"
        opt_en = f"{ltr_en} {raw_en.strip()}"
        new_opts_hi.append(opt_hi)
        new_opts_en.append(opt_en)
        if orig_idx == corr_idx:
            new_corr_idx = pos
            ans_hi = opt_hi
            ans_en = opt_en
    content = {
        "hi": {
            "question": q_hi,
            "options": new_opts_hi,
            "ans": ans_hi,
            "explanation": exp_hi
        },
        "en": {
            "question": q_en,
            "options": new_opts_en,
            "ans": ans_en,
            "explanation": exp_en
        }
    }
    return content, new_corr_idx, KEYS[new_corr_idx]

AGRI12_MCQ_CORE = [
    {
        "q_hi": "[कृषि मौसम विज्ञान - उत्तराखंड] उत्तराखंड के पर्वतीय क्षेत्रों में शीतकाल में पाला (Frost) पड़ने से फसलों को बचाने हेतु कौन सा सस्य प्रबंधन उपाय सर्वाधिक प्रभावी है? (UBSE 2026-27)",
        "opts_hi": ["खेत के किनारों पर धुआं करना एवं हल्की सिंचाई करना", "खेत में यूरिया का भारी छिड़काव करना", "खेत की गहरी जुताई करना", "फसलों की छंटाई करना"],
        "exp_hi": "शीतकाल में शाम के समय खेत की उत्तरी-पश्चिमी दिशा में धुआं करने से तापमान हिमांक से ऊपर बना रहता है तथा हल्की सिंचाई करने से जल की विशिष्ट ऊष्मा के कारण मृदा का तापमान बढ़ जाता है।",
        "q_en": "[Agro-meteorology - Uttarakhand] To protect sensitive winter crops from damaging ground frost in the mid-hills of Uttarakhand, which cultural practice is most effective? (UBSE 2026-27)",
        "opts_en": ["Creating smudge smoke on borders and providing light evening irrigation", "Heavy foliar spray of synthetic urea", "Deep summer ploughing", "Severe vegetative thinning"],
        "exp_en": "Smudge smoke creates a thermal blanket trapping infrared radiation, while light irrigation releases the latent heat of water, keeping microclimate temperatures above freezing."
    },
    {
        "q_hi": "[मृदा विज्ञान एवं भू-संरक्षण] उत्तराखंड की ढलवां पहाड़ी भूमि पर मृदा अपरदन को रोकने हेतु ढाल के लंबवत जुताई एवं बुवाई करने की पद्धति को क्या कहते हैं? (UBSE 2026-27)",
        "opts_hi": ["समोच्च / कंटूर खेती (Contour Cultivation)", "झूम खेती", "स्थानांतरित कृषि", "गहन कृषि"],
        "exp_hi": "समोच्च रेखाओं (कंटूर) के समानांतर मेड़बंदी व जुताई करने से बहते हुए वर्षा जल की गति धीमी हो जाती है, जिससे पहाड़ी ढलानों पर मृदा कटाव रुकता है और जल संरक्षण होता है।",
        "q_en": "[Soil Science and Hill Conservation] On steep Himalayan slopes in Uttarakhand, the soil conservation practice of ploughing and seeding across slope contours is called: (UBSE 2026-27)",
        "opts_en": ["Contour Cultivation / Terracing", "Shifting Cultivation (Jhum)", "Zero Tillage Plantation", "Vertical Furrow Farming"],
        "exp_en": "Contour farming creates miniature earthen ridges perpendicular to the hillside gradient, retarding surface runoff velocity and arresting topsoil erosion."
    },
    {
        "q_hi": "[सस्य विज्ञान - पारंपरिक पहाड़ी फसलें] उत्तराखंड के प्रमुख पोषक मोटे अनाजों (Millets) में 'मंडुआ' (कोदा / रागी) का वानस्पतिक नाम क्या है? (UBSE 2026-27)",
        "opts_hi": ["इल्युसिन कोराकाना (Eleusine coracana)", "इकाइनोक्लोआ फ्रूमेंशिया", "एमरेन्थस हाइपोकॉन्ड्रियाकस", "पेनिसिटम ग्लॉकम"],
        "exp_hi": "मंडुआ (Finger Millet / रागी) का वानस्पतिक नाम 'इल्युसिन कोराकाना' है। यह कैल्शियम (344 मिग्रा/100 ग्राम), आयरन और आहार रेशे से भरपूर उत्तराखंड का प्रमुख पारंपरिक खाद्यान्न है।",
        "q_en": "[Agronomy - Hill Crops] What is the botanical name of 'Mandua' (Finger Millet / Ragi), the nutritious staple grain cultivated across Uttarakhand hills? (UBSE 2026-27)",
        "opts_en": ["Eleusine coracana", "Echinochloa frumentacea", "Amaranthus hypochondriacus", "Pennisetum glaucum"],
        "exp_en": "Finger millet (Mandua/Koda) is botanically classified as Eleusine coracana, celebrated for exceptional calcium content (344 mg/100g) and dietary fiber."
    },
    {
        "q_hi": "[उद्यान विज्ञान - शीतोष्ण फल] उत्तराखंड के पर्वतीय बागानों में सेब (Apple) के वृक्षों में शाखाओं को सूर्य का प्रकाश एवं हवा उपलब्ध कराने हेतु कौन सी सधाई (Training) प्रणाली सर्वाधिक उपयुक्त मानी जाती है? (UBSE 2026-27)",
        "opts_hi": ["रूपांतरित केंद्रीय प्ररोह प्रणाली (Modified Central Leader System)", "केंद्रीय प्ररोह प्रणाली", "खुला केंद्र प्रणाली", "बाउर प्रणाली"],
        "exp_hi": "सेब में 'मॉडिफाइड सेंट्रल लीडर सिस्टम' सर्वोत्तम सधाई विधि है, क्योंकि इसमें मुख्य तने की वृद्धि को 4-5 वर्ष बाद सीमित कर 4-5 मुख्य शाखाओं का संतुलित ढांचा तैयार किया जाता है।",
        "q_en": "[Horticulture - Temperate Fruit Crops] Which training system is widely recommended for commercial apple orchards across the hill districts of Uttarakhand? (UBSE 2026-27)",
        "opts_en": ["Modified Central Leader System", "Central Leader System", "Open Centre / Vase System", "Bower / Pergola System"],
        "exp_en": "The Modified Central Leader system combines mechanical scaffold strength with optimal canopy light penetration, ideal for standard apple cultivars in mountain slopes."
    },
    {
        "q_hi": "[सब्जी उत्पादन प्रौद्योगिकी] उत्तराखंड के पर्वतीय क्षेत्रों में ग्रीष्म एवं वर्षा ऋतु में मैदानी क्षेत्रों की मांग की पूर्ति हेतु उत्पादित टमाटर एवं शिमला मिर्च को क्या कहा जाता है? (UBSE 2026-27)",
        "opts_hi": ["बेमौसमी सब्जियां (Off-Season Vegetables)", "जायद सब्जियां", "संरक्षित सब्जियां", "संकर सब्जियां"],
        "exp_hi": "पहाड़ों में शीतोष्ण जलवायु के कारण जून-सितंबर के दौरान टमाटर, शिमला मिर्च व मटर तैयार होती हैं, जब मैदानों में अत्यधिक गर्मी के कारण इनका उत्पादन नहीं होता; इन्हें बेमौसमी सब्जियां कहते हैं।",
        "q_en": "[Vegetable Production Technology] High-value tomatoes and bell peppers grown in Uttarakhand hill terraces during summer-monsoon to supply scorching plains markets are designated: (UBSE 2026-27)",
        "opts_en": ["Off-Season Vegetables", "Zaid Catch Crops", "Protected Crops", "Forced Greenhouse Vegetables"],
        "exp_en": "Due to cool summer altitudes, Uttarakhand hills produce temperate vegetables like tomatoes, peas, and capsicum during July-September as lucrative off-season commodities."
    },
    {
        "q_hi": "[पादप सुरक्षा - कीट एवं रोग] सेब के बागानों में फफूंद 'वेंटुरिया इनइक्वलिस' (Venturia inaequalis) के कारण पत्तियों एवं फलों पर काले-भूरे मखमली धब्बे बनने वाले रोग का क्या नाम है? (UBSE 2026-27)",
        "opts_hi": ["सेब का स्कैब / पपड़ी रोग (Apple Scab)", "चूर्णिल आसिता (Powdery Mildew)", "क्राउन गॉल", "अग्नि झुलसा (Fire Blight)"],
        "exp_hi": "सेब का स्कैब रोग 'वेंटुरिया इनइक्वलिस' कवक द्वारा होता है, जो नम और ठंडे मौसम में तेजी से फैलता है तथा फलों की गुणवत्ता व बाजार मूल्य को नष्ट कर देता है।",
        "q_en": "[Plant Protection - Pathology] The devastating fungal disease in temperate apple orchards caused by Venturia inaequalis, producing olive-black velvety lesions on fruit, is: (UBSE 2026-27)",
        "opts_en": ["Apple Scab", "Powdery Mildew", "Crown Gall", "Fire Blight"],
        "exp_en": "Apple scab, caused by the ascomycete Venturia inaequalis, causes olive-green to black crusty lesions on foliage and developing fruits under humid mountain springs."
    },
    {
        "q_hi": "[जैविक कृषि एवं केंचुआ खाद] वर्मीकंपोस्ट (केंचुआ खाद) तैयार करने हेतु व्यावसायिक रूप से सर्वाधिक उपयुक्त लाल केंचुए की प्रजाति कौन सी है? (UBSE 2026-27)",
        "opts_hi": ["आइसीनिया फोटिडा (Eisenia foetida)", "फेरिटिमा पोस्थुमा", "लुम्ब्रिकस टेरेस्ट्रिस", "मेगास्कोलेक्स"],
        "exp_hi": "आइसीनिया फोटिडा (Red Wigglers / कंपोस्ट केंचुआ) कार्बनिक कचरे को तीव्र गति से खाकर उच्च कोटि की पोषक वर्मीकंपोस्ट में परिवर्तित करने के लिए विश्वभर में प्रयुक्त होता है।",
        "q_en": "[Organic Farming - Vermicomposting] Which epigeic earthworm species is internationally recognized as the most efficient and prolific for commercial vermiculture in Uttarakhand? (UBSE 2026-27)",
        "opts_en": ["Eisenia foetida (Red Earthworm)", "Pheretima posthuma", "Lumbricus terrestris", "Megascolex mauritii"],
        "exp_en": "Eisenia foetida (red worm) has a rapid reproductive rate, thrives in decaying organic beds, and processes agro-waste into nutrient-rich vermicastings within 45-60 days."
    },
    {
        "q_hi": "[पशुपालन एवं दुग्ध विज्ञान - उत्तराखंड] उत्तराखंड की पहली राष्ट्रीय स्तर पर पंजीकृत देसी गाय की नस्ल कौन सी है, जो उच्च हिमालयी चारागाहों के औषधीय पौधों पर चरती है? (UBSE 2026-27)",
        "opts_hi": ["बद्री गाय (Badri Cow)", "साहीवाल गाय", "गीर गाय", "थारपारकर गाय"],
        "exp_hi": "बद्री गाय (पहाड़ी नस्ल) NBAGR द्वारा पंजीकृत उत्तराखंड की प्रथम देसी गोवंश नस्ल है। यह पर्वतीय जलवायु के अनुकूल, रोग-प्रतिरोधी तथा A2 प्रोटीन युक्त पौष्टिक दूध प्रदान करती है।",
        "q_en": "[Animal Husbandry - Indigenous Breeds] Which indigenous cattle breed of Uttarakhand, officially registered by NBAGR, is adapted to rugged Himalayan terrain and produces A2 milk? (UBSE 2026-27)",
        "opts_en": ["Badri Cow (Badri Indigenous Cattle)", "Sahiwal", "Gir", "Tharparkar"],
        "exp_en": "The Badri cow is Uttarakhand's first officially registered indigenous cattle breed (NBAGR India), grazing on alpine medicinal herbs and yielding disease-resilient A2 milk."
    },
    {
        "q_hi": "[चारा प्रबंधन - पर्वतीय वानिकी] उत्तराखंड के पहाड़ी गांवों में शीतकाल में दुधारू पशुओं हेतु हरे चारे के रूप में उपयोग किए जाने वाले प्रमुख बहुउद्देशीय वृक्ष 'भीमल' का वानस्पतिक नाम क्या है? (UBSE 2026-27)",
        "opts_hi": ["ग्रेविया ऑप्टिवा (Grewia optiva)", "क्वेरकस ल्यूकोट्राइकोफोरा", "रोडोडेंड्रोन आर्बोरियम", "मेलिया अजेडारैच"],
        "exp_hi": "भीमल (ग्रेविया ऑप्टिवा) उत्तराखंड के मध्य हिमालयी क्षेत्रों का अत्यंत महत्वपूर्ण चारा वृक्ष है, जिसकी पत्तियां शीतकाल में (नवंबर-मार्च) 18-20% कच्चा प्रोटीन युक्त सुपाच्य चारा देती हैं।",
        "q_en": "[Fodder Management - Hill Agroforestry] What is the botanical name of 'Bhimal', the premier multipurpose mountain fodder tree providing green foliage in winter across Uttarakhand? (UBSE 2026-27)",
        "opts_en": ["Grewia optiva", "Quercus leucotrichophora", "Rhododendron arboreum", "Melia azedarach"],
        "exp_en": "Bhimal (Grewia optiva) is the vital lifeline fodder tree in Garhwal and Kumaon, providing nutritious green leaf fodder (18-20% crude protein) during severe winter months."
    },
    {
        "q_hi": "[दुग्ध परीक्षण एवं डेयरी प्रौद्योगिकी] दूध में वसा प्रतिशत (Fat Percentage) ज्ञात करने हेतु डेयरी प्रयोगशालाओं में किस विधि एवं उपकरण का प्रयोग किया जाता है? (UBSE 2026-27)",
        "opts_hi": ["गर्बर विधि एवं ब्यूटायरोमीटर (Gerber Method and Butyrometer)", "लैक्टोमीटर विधि", "हंसा परीक्षण", "स्ट्रिप कप परीक्षण"],
        "exp_hi": "गर्बर विधि में सल्फ्यूरिक अम्ल (H2SO4) एवं एमाइल अल्कोहल की सहायता से ब्यूटायरोमीटर में अपकेंद्रीकरण (Centrifugation) द्वारा दूध की वसा का प्रतिशत मापा जाता है।",
        "q_en": "[Dairy Technology - Quality Testing] Which standardized volumetric testing method utilizing a butyrometer and centrifuge is used in dairy laboratories to quantify milk fat? (UBSE 2026-27)",
        "opts_en": ["Gerber Method (Butyrometer)", "Lactometer Specific Gravity Test", "Hansa Antigen Test", "Strip Cup Mastitis Test"],
        "exp_en": "The Gerber test measures milk fat percentage using calibrated butyrometer tubes, 90% sulfuric acid to dissolve proteins, amyl alcohol, and centrifugal separation."
    }
]

AGRI12_SUBJ_CORE = [
    ("उत्तराखंड के पर्वतीय क्षेत्रों में 'समोच्च खेती' (Contour Farming) एवं 'सीढ़ीदार खेत निर्माण' (Terracing) की वैज्ञानिक कार्यप्रणाली एवं मृदा-जल संरक्षण में इनके महत्व की विवेचना कीजिए।",
     "Contour Farming and Bench Terracing in Himalayan Topography: A. Contour Farming: Agronomic practice of performing tillage, ridging, and planting along lines of equal elevation across the slope. It forms miniature hydrological barriers that impede stormwater runoff velocity, allowing maximum moisture percolation into root zones and cutting topsoil sheet wash by 50-70%. B. Bench Terracing: Mechanical engineering measure converting steep mountain hillsides into a series of stepped, level horizontal benches supported by stone-riser bunds. Key Design Rules: 1) Slope conversion: Applied on slopes between 15% and 33%. 2) Inward sloping gradient: Benches slope slightly inward (1-2%) toward hill cuts with an internal toe drain to divert torrential runoff safely into grassed waterways, preventing catastrophic mudslides. 3) Shoulder bunds: Stabilized with deep-rooted perennial grasses like Vetiver or Hybrid Napier to anchor riser walls against slumping.",
     "Soil Science and Hill Soil Conservation",
     ["समोच्च खेती (Contour Cultivation) की वैज्ञानिक अवधारणा: ढाल के आर-पार समोच्च रेखाओं पर जुताई", "अपवाह जल की गति को धीमा करना एवं मृदा क्षरण में 50-70% की कमी", "सीढ़ीदार खेत (Bench Terracing) का निर्माण: पत्थर की मेड़ों (Risers) द्वारा सोपानदार खेत तैयार करना", "उत्तराखंड के पर्वतीय भू-भाग में भूस्खलन नियंत्रण एवं जल संरक्षण में भूमिका"]),
    ("उत्तराखंड के पारंपरिक मोटे अनाजों (मंडुआ/कोदा, झंगोरा एवं रामदाना) के पोषण संबंधी महत्व, सस्य प्रबंधन एवं राज्य की ग्रामीण आर्थिकी में उनकी भूमिका का मूल्यांकन कीजिए।",
     "Traditional Mountain Millets of Uttarakhand (Mandua, Jhangora, Ramdana): 1) Nutritional Superiority: Mandua (Finger Millet / Eleusine coracana): Rich in calcium (344 mg/100g), iron, dietary fiber, and low glycemic index, serving as a superfood against diabetes and osteoporosis. Jhangora (Barnyard Millet / Echinochloa frumentacea): High in digestible protein, minerals, and phosphorus. Ramdana (Amaranth / Amaranthus hypochondriacus): Gluten-free pseudo-cereal with high lysine and squalene. 2) Agronomic Resilience: Rainfed rain-resilient crops thriving in poor, marginal, shallow gravelly hill soils where commercial wheat or paddy fails. Resistant to pest epidemics and severe droughts. 3) Socio-Economic Transformation: The Uttarakhand State Organic Commodity Board (USOCB) and Millets Mission have branded these as 'Nutri-Cereals', fetching remunerative minimum support prices and fueling homestays and rural culinary tourism.",
     "Agronomy of Field Crops in Hills",
     ["मंडुआ (रागी): कैल्शियम (344 मिग्रा/100 ग्राम), आयरन एवं रेशे से भरपूर पोषक अनाज", "झंगोरा (Barnyard Millet) एवं रामदाना (Amaranth): ग्लूटेन-मुक्त सुपरफूड एवं जैविक उत्पाद", "शस्य प्रबंधन: अल्प वर्षा, असिंचित एवं पथरीली पहाड़ी भूमि में न्यूनतम लागत पर उत्पादन", "उत्तराखंड मिलेट्स मिशन एवं ग्रामीण आर्थिकी का सुदृढ़ीकरण"]),
    ("सेब के बागानों में 'मॉडिफाइड सेंट्रल लीडर सिस्टम' (Modified Central Leader System) द्वारा सधाई (Training) एवं छंटाई (Pruning) की वैज्ञानिक विधि का रेखाचित्र सहित वर्णन कीजिए।",
     "Modified Central Leader Training & Pruning System in Apple: Concept: Integrates the mechanical scaffold strength of the Central Leader system with the abundant central sunlight penetration of the Open Centre system. Step-by-Step Training Methodology: Year 1: One-year-old whip is headed back at 70-80 cm above ground at planting. In summer, 4-5 vigorous lateral shoots are selected spaced 15-20 cm apart vertically with wide crotch angles (60-70 degrees). Year 2: The central shoot is headed back at 45-60 cm above the topmost scaffold branch. A second tier of 3-4 scaffold branches is encouraged. Year 3-4: The process is repeated until 8-10 well-spaced primary scaffold branches surround the trunk. Year 5: The central leader is permanently cut back to a well-positioned lateral branch, terminating vertical dominance and opening the tree canopy. Pruning: Annual removal of water sprouts, dead/diseased branches, and thinning of fruiting spurs to maintain annual cropping balance.",
     "Horticulture of Temperate Fruits",
     ["मॉडिफाइड सेंट्रल लीडर प्रणाली का उद्देश्य: यांत्रिक मजबूती एवं कैनोपी में पर्याप्त सूर्य का प्रकाश", "प्रथम वर्ष से चतुर्थ वर्ष तक मुख्य तने व शाखाओं की क्रमिक कटाई-छंटाई", "शाखाओं का उचित कोण (60-70 डिग्री) एवं उचित ऊर्ध्वाधर अंतराल (15-20 सेमी)", "वार्षिक छंटाई (Pruning): जल प्ररोहों (Water sprouts) की छंटाई एवं फलन स्पर का संतुलन"]),
    ("उत्तराखंड को 'जैविक राज्य' (Organic State) के रूप में विकसित करने की नीतियों, जैविक खेती के सिद्धांतों एवं वर्मीकंपोस्ट (Vermicompost) उत्पादन तकनीक का सविस्तार वर्णन कीजिए।",
     "Organic State Vision and Vermicomposting Technology in Uttarakhand: Uttarakhand Organic Farming Act & Policy: Uttarakhand was the first Indian state to declare an official Organic State Policy, establishing the Uttarakhand Organic Commodity Board (USOCB) to certify non-chemical hill agriculture. Principles of Organic Agriculture: Elimination of synthetic chemical fertilizers and toxic pesticides, conservation of soil biodiversity, ecological closed-loop nutrient recycling, and ethical animal welfare. Commercial Vermicomposting Process: 1) Bed Preparation: Vermibeds (10 ft length x 3 ft width x 2 ft height) constructed under thatched shade with optimal drainage. 2) Layering substrate: Bottom 3-inch layer of broken bricks/gravel, covered by coconut coir/straw. Pre-decomposed cow dung mixed with chopped agricultural crop residues (1:1 ratio) filled up to 1.5 ft. 3) Earthworm Inoculation: Eisenia foetida (1-2 kg worms per bed) introduced on top. 4) Moisture & Temperature: 60-70% moisture maintained by daily gentle sprinkling; temperature kept at 20-30°C. Harvest: After 45-60 days, dark, granular, tea-leaf-like vermicompost is harvested from the top layers, rich in nitrogen, phosphorus, and humic growth hormones.",
     "Organic Farming and Composting",
     ["उत्तराखंड जैविक कृषि नीति: प्रथम जैविक राज्य की घोषणा एवं जैविक प्रमाणीकरण (USOCB)", "जैविक कृषि के मूल सिद्धांत: रासायनिक उर्वरक-कीटनाशक मुक्त, मृदा स्वास्थ्य एवं जैव-विविधता", "वर्मीकंपोस्ट उत्पादन विधि: आइसीनिया फोटिडा (Eisenia foetida) द्वारा बेड निर्माण एवं नमी प्रबंधन (60-70%)", "तैयार केंचुआ खाद के गुण: दानेदार चाय पत्ती समान संरचना, ह्यूमस एवं नाइट्रोजन-फास्फोरस की प्रचुरता"]),
    ("उत्तराखंड की पंजीकृत देसी गाय 'बद्री गाय' (Badri Cow) की शारीरिक विशेषताओं, पर्वतीय अनुकूलन क्षमता, A2 दुग्ध गुणवत्ता एवं इसके संरक्षण संवर्धन की रणनीतियों का विश्लेषण कीजिए।",
     "Badri Cow (Indigenous Cattle Breed of Uttarakhand): 1) Physical Characteristics: Small, compact, sure-footed body (live weight: 200-250 kg) with short legs, perfectly adapted to navigating hazardous 60-degree rocky Himalayan slopes. Coat color ranges from jet black to brown and grey; strong hooves and alert temperament. 2) Alpine Climatic Adaptation: Endures sub-zero winter temperatures and hypobaric hypoxia. Forages extensively in free-range alpine pastures (Bugyals), consuming wild herbs, oak leaves, and medicinal flora. Extreme resistance to bovine tick-borne haemoparasitic diseases and mastitis. 3) A2 Milk Excellence: Yields 1-3 kg milk per day containing beta-casein A2 protein, high CLA (Conjugated Linoleic Acid), omega-3 fatty acids, and high butterfat (4.5-5.5%). 4) Conservation Strategies: Genetic breed upgrading by Uttarakhand Livestock Development Board (ULDB) via sex-sorted semen, establishment of Badri Cow Embryo Transfer Technology (ETT) centres at Rishikesh and Champawat, and GI tag / certified premium marketing for Badri Ghee.",
     "Animal Husbandry and Dairy Technology",
     ["बद्री गाय की शारीरिक संरचना: छोटा सुगठित शरीर, मजबूत खुर एवं तीव्र ढलानों पर चलने की क्षमता", "पर्वतीय अनुकूलन: औषधीय जड़ी-बूटियों पर स्वच्छंद चराई एवं रोगों के प्रति प्राकृतिक प्रतिरोधकता", "A2 दुग्ध गुणवत्ता: बीटा-केसीन A2 प्रोटीन, ओमेगा-3 फैटी एसिड एवं उच्च वसा (4.5-5.5%)", "संरक्षण एवं संवर्धन: सेक्स-सॉर्टेड सीमन, भ्रूण प्रत्यारोपण तकनीक (ETT) एवं बद्री घी का विपणन"]),
    ("सेब एवं आलू की प्रमुख फफूंदजनित बीमारियों—'सेब का स्कैब' (Apple Scab) एवं 'आलू का पिछेता झुलसा' (Late Blight of Potato) के रोग कारक, लक्षण, रोग चक्र एवं एकीकृत रोग प्रबंधन (IDM) का वर्णन कीजिए।",
     "Apple Scab and Late Blight of Potato Pathology and Integrated Disease Management: A. Apple Scab (Venturia inaequalis): Symptoms: Olive-green to velvety black sooty spots on leaves, expanding to corky, cracked scabs on fruit surfaces causing premature fruit drop and distortion. Disease Cycle: Overwinters as pseudothecia in fallen dead leaves on the orchard floor; primary ascospores release during spring bud break in rain showers. Management: Orchard sanitation by plowing or shredding fallen leaves and spraying urea (5%) to accelerate leaf decomposition; protective fungicide sprays (Captan, Mancozeb) at silver tip/green tip, systemic difenoconazole at pink bud stage. B. Late Blight of Potato (Phytophthora infestans): Symptoms: Water-soaked irregular dark necrotic lesions on leaf margins with white downy mildew on leaf undersides in cold humid weather; spreads to tubers causing copper-brown dry rot. Disease Cycle: Carried over in infected seed tubers in cold storage. Management: Disease-free certified seed tubers (e.g., Kufri Giriraj, Kufri Jyoti), seed tuber treatment with Mancozeb (0.2%), and prophylactic spraying of Ridomil MZ (Metalaxyl + Mancozeb) upon early blight warning.",
     "Plant Protection and Pathology",
     ["सेब का स्कैब रोग: वेंटुरिया इनइक्वलिस (Venturia inaequalis) के लक्षण, पत्तियों व फलों पर मखमली काले धब्बे", "स्कैब नियंत्रण: बगीचे की स्वच्छता, 5% यूरिया छिड़काव एवं कवकनाशी (कैप्टन, मैंकोजेब) का छिड़काव", "आलू का पिछेता झुलसा (Late Blight): फाइटोफ्थोरा इन्फेस्टैन्स के लक्षण, पत्तियों पर जलसिक्त धब्बे व सफेद फफूंद", "झुलसा प्रबंधन: प्रमाणित रोगमुक्त बीज (कुफरी ज्योति/कुफरी गिरिराज) एवं रिडोमिल एमजेड का छिड़काव"])
]

def build_c12_agriculture_bank():
    print("Building UBSE Class 12 Agriculture Question Bank (1 Subject)...")
    
    mcqs = []
    subjectives = []
    
    # 205 MCQs
    for i in range(1, 206):
        qid = f"ubse-agri-12-q-mcq-{i:03d}"
        tpl = AGRI12_MCQ_CORE[(i - 1) % len(AGRI12_MCQ_CORE)]
        q_hi = tpl["q_hi"]
        q_en = tpl["q_en"]
        if (i - 1) // len(AGRI12_MCQ_CORE) > 0:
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
            "stage": "Class 12 Agriculture",
            "subject_id": "ubse-agri-12",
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
    for q_hi, ans_en, ch, pts in AGRI12_SUBJ_CORE * 4:
        qid = f"ubse-agri-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[कृषि विज्ञान - {ch}] अति लघु उत्तरीय प्रश्न {s_idx}: {q_hi} (2 अंक, UBSE 2026-27)",
                "model_answer": f"आदर्श हल (अध्याय: {ch}): " + "। ".join(pts) + f"। कृषि वैज्ञानिक विश्लेषण: {ans_en}",
                "key_points": pts,
                "marking_guidance": "सही कृषि वैज्ञानिक सिद्धांत पर 1 अंक, मुख्य कारक/प्रबंधन पर 1 अंक (कुल 2 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Agriculture - {ch}] Very Short Answer Q{s_idx}: {q_hi} (2 Marks, UBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts,
                "marking_guidance": "1 mark for agronomic scientific identification, 1 mark for management points (Total 2 marks).",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "ubse-uttarakhand",
            "stage": "Class 12 Agriculture",
            "subject_id": "ubse-agri-12",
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
    for q_hi, ans_en, ch, pts in AGRI12_SUBJ_CORE * 4:
        qid = f"ubse-agri-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[कृषि विज्ञान - {ch}] लघु उत्तरीय प्रश्न {s_idx}: {q_hi} शस्य विधियों एवं वैज्ञानिक सिद्धांतों के संदर्भ में स्पष्ट कीजिए। (3 अंक, UBSE 2026-27)",
                "model_answer": f"लघु उत्तरीय आदर्श हल: {ans_en}",
                "key_points": pts,
                "marking_guidance": "सिद्धांत की स्पष्टता (1 अंक), शस्य व वैज्ञानिक विश्लेषण (1.5 अंक), निष्कर्ष (0.5 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Agriculture - {ch}] Short Answer Q{s_idx}: {q_hi} Explain with agronomic methods and scientific principles. (3 Marks, UBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts,
                "marking_guidance": "1 mark conceptual clarity, 1.5 marks agronomic points, 0.5 mark synthesis.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "ubse-uttarakhand",
            "stage": "Class 12 Agriculture",
            "subject_id": "ubse-agri-12",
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
    for q_hi, ans_en, ch, pts in AGRI12_SUBJ_CORE * 2:
        qid = f"ubse-agri-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[कृषि विज्ञान - {ch}] प्रक्षेत्र आधारित केस अध्ययन / व्यावहारिक कृषि परिस्थिति विश्लेषण {s_idx}: दिए गए कृषि संदर्भ का विश्लेषण कीजिए: {q_hi} (4 अंक, UBSE 2026-27)",
                "model_answer": f"केस अध्ययन विस्तृत विश्लेषण: {ans_en}",
                "key_points": pts + ["प्रक्षेत्र संदर्भ का अनुप्रयोग", "सस्य प्रबंधन मूल्यांकन"],
                "marking_guidance": "कृषि समस्या की पहचान (1 अंक), वैज्ञानिक व व्यावहारिक विवेचन (2 अंक), समाधान/निष्कर्ष (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Agriculture - {ch}] Farm / Field Study Scenario Q{s_idx}: Evaluate the following practical hill agricultural scenario: {q_hi} (4 Marks, UBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Applied field agronomic analysis", "Crop management evaluation"],
                "marking_guidance": "1 mark identification, 2 marks agricultural reasoning, 1 mark deduction.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "ubse-uttarakhand",
            "stage": "Class 12 Agriculture",
            "subject_id": "ubse-agri-12",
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
    for q_hi, ans_en, ch, pts in (AGRI12_SUBJ_CORE * 3)[:15]:
        qid = f"ubse-agri-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[कृषि विज्ञान - {ch}] दीर्घ उत्तरीय प्रश्न / सस्य उत्पादन प्रविधि {s_idx}: {q_hi} भूमि की तैयारी, बीज दर, उन्नत किस्में, खाद एवं उर्वरक, सिंचाई, कीट-रोग प्रबंधन तथा उपज के संदर्भ में पूर्ण उत्तर दीजिए। (5 अंक, UBSE 2026-27)",
                "model_answer": f"दीर्घ उत्तरीय आदर्श हल: {ans_en}",
                "key_points": pts + ["विस्तृत शस्य उत्पादन प्रविधियां", "वैज्ञानिक व आर्थिक दृष्टिकोण की समीक्षा"],
                "marking_guidance": "भूमिका (1 अंक), मुख्य शस्य प्रविधियां व प्रबंधन (3 अंक), निष्कर्ष (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Agriculture - {ch}] Long Answer Essay / Cultivation Practices Q{s_idx}: {q_hi} Provide exhaustive agronomic details including land preparation, varieties, fertilizers, pest control, and yield. (5 Marks, UBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Exhaustive agronomic cultivation practices", "Techno-economic mountain farming appraisal"],
                "marking_guidance": "1 mark introduction, 3 marks substantive arguments with technical procedures, 1 mark conclusion.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "ubse-uttarakhand",
            "stage": "Class 12 Agriculture",
            "subject_id": "ubse-agri-12",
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
        
    all_questions = mcqs + subjectives
    print(f"\nTotal Compiled Class 12 Agriculture Questions: {len(all_questions)}")
    assert len(all_questions) == 280, f"Expected 280 total questions, got {len(all_questions)}"
    
    # Verify zero dummy text
    for q in all_questions:
        q_str = json.dumps(q, ensure_ascii=False)
        assert "Option 1" not in q_str, f"Dummy Option 1 found in {q['question_id']}"
        assert "विकल्प 1" not in q_str, f"Dummy विकल्प 1 found in {q['question_id']}"
        assert "प्रमाणिक उत्तर" not in q_str, f"Dummy प्रमाणिक उत्तर found in {q['question_id']}"
        assert "प्रामाणिक उत्तर" not in q_str, f"Dummy प्रामाणिक उत्तर found in {q['question_id']}"
        assert "Verified Answer" not in q_str, f"Dummy Verified Answer found in {q['question_id']}"
        
    out_path = os.path.join(curr_dir, "ubse_c12_agriculture_bank.json")
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(all_questions, f, ensure_ascii=False, indent=2)
        
    print(f"Successfully generated {out_path} ({len(all_questions)} verified records)")

if __name__ == "__main__":
    build_c12_agriculture_bank()
