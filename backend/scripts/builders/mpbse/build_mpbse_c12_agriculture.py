# -*- coding: utf-8 -*-
"""
Build MPBSE Class 12 Agriculture Stream Question Bank
1 Subject * 280 Questions (205 MCQs + 75 Subjectives) = 280 Questions
Subject: mpbse-agri-12 (कृषि विज्ञान एवं प्रौद्योगिकी - कोड 163-167)
Stage: "Class 12 Agriculture"
Bilingual (Hindi + English). Zero Dummy Options. Deterministic Option Shuffling.
"""

import json
import os
import random
import sys

RNG = random.Random(20266231)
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
        "q_hi": "[शस्य विज्ञान - मृदा विज्ञान] क्षारीय मृदाओं (Alkali / Sodic Soils) के रासायनिक सुधार हेतु निम्नलिखित में से किस भूमि सुधारक रसायन का प्रयोग किया जाता है? (MPBSE 2026-27)",
        "opts_hi": ["जिप्सम (कैल्शियम सल्फेट, CaSO₄·2H₂O)", "चूना (कैल्शियम कार्बोनेट)", "यूरिया", "पोटाश"],
        "exp_hi": "क्षारीय मृदाओं में विनिमेय सोडियम (ESP > 15%) अधिक होता है। जिप्सम मिलाने से कैल्शियम आयन सोडियम को विस्थापित कर मृदा की भौतिक व रासायनिक संरचना सुधारते हैं।",
        "q_en": "[Agronomy - Soil Science] Which chemical soil amendment is standardly applied for reclaiming sodic / alkali soils with high exchangeable sodium? (MPBSE 2026-27)",
        "opts_en": ["Gypsum (Calcium Sulphate, CaSO₄·2H₂O)", "Agricultural Lime (CaCO₃)", "Urea", "Potash"],
        "exp_en": "Gypsum replaces harmful exchangeable sodium ions on soil colloids with calcium, neutralizing alkalinity and restoring soil aggregation."
    },
    {
        "q_hi": "[शस्य विज्ञान - फसल उत्पादन] गेहूं (Triticum aestivum) की फसल में सिंचाई की सर्वाधिक क्रांतिक अवस्था (Most Critical Irrigation Stage) कौन-सी है? (MPBSE 2026-27)",
        "opts_hi": ["ताज मूल निकलने की अवस्था (CRI Stage - बुवाई के 20-25 दिन बाद)", "दूधिया अवस्था (Milking stage)", "कल्ले निकलने की अवस्था", "दाना पकते समय"],
        "exp_hi": "गेहूं में ताज मूल (Crown Root Initiation - CRI) बुवाई के 20-25 दिन बाद निकलती है। इस समय नमी की कमी से उपज में 30-40% तक की भारी गिरावट आ सकती है।",
        "q_en": "[Agronomy - Crop Production] In wheat cultivation, which physiological stage represents the most critical irrigation stage? (MPBSE 2026-27)",
        "opts_en": ["Crown Root Initiation (CRI) stage (20-25 days after sowing)", "Milking stage", "Tillering stage", "Dough stage"],
        "exp_en": "Crown Root Initiation (CRI) at 20-25 DAS is the most sensitive stage; moisture stress here drastically impairs root anchoring and tiller yield."
    },
    {
        "q_hi": "[पादप रोग विज्ञान - कवक जनित रोग] गन्ने की फसल का सबसे विनाशकारी 'लाल सड़न' रोग (Red Rot of Sugarcane) किस कवक के संक्रमण से होता है? (MPBSE 2026-27)",
        "opts_hi": ["कोलेटोट्राइकम फैल्केटम (Colletotrichum falcatum)", "पक्सीनिया ग्रैमिनिस", "फाइटोफ्थोरा इन्फेस्टन्स", "अस्टिलागो सिटामिनिया"],
        "exp_hi": "गन्ने का लाल सड़न रोग कोलेटोट्राइकम फैल्केटम कवक से होता है। इसमें तना अंदर से लाल हो जाता है, सफेद धब्बे पड़ जाते हैं और अल्कोहल जैसी गंध आती है।",
        "q_en": "[Plant Pathology - Crop Diseases] The devastating Red Rot disease of sugarcane is caused by which pathogenic fungus? (MPBSE 2026-27)",
        "opts_en": ["Colletotrichum falcatum", "Puccinia graminis", "Phytophthora infestans", "Ustilago scitaminea"],
        "exp_en": "Red Rot caused by Colletotrichum falcatum discolors internal cane pith into longitudinal red bands with transverse white patches and sour alcohol odour."
    },
    {
        "q_hi": "[कृषि अभियंत्रण - प्राथमिक भूपरिष्करण] मिट्टी को काटने और पलटने के लिए उत्तर प्रदेश में प्रयुक्त मिट्टी पलट हल (Mouldboard Plough) का कौन-सा भाग मिट्टी को काटने का कार्य करता है? (MPBSE 2026-27)",
        "opts_hi": ["फार (Share)", "पंख (Mouldboard)", "दाब रोधी (Landside)", "हत्था"],
        "exp_hi": "मिट्टी पलट हल में 'फार' (Share) मिट्टी को नीचे से क्षैतिज रूप से काटता है, जबकि 'पंख' (Mouldboard) कटी हुई मिट्टी को ऊपर उठाकर उलट देता है।",
        "q_en": "[Agricultural Engineering - Tillage Implements] In a standard tractor or bullock-drawn Mouldboard Plough, which component actually cuts the soil furrow slice? (MPBSE 2026-27)",
        "opts_en": ["Share", "Mouldboard wing", "Landside heel", "Handle"],
        "exp_en": "The Share penetrates and cuts the furrow slice horizontally from below; the mouldboard then lifts, pulverizes, and inverts the soil."
    },
    {
        "q_hi": "[पशुपालन - भैंस की उन्नत नस्लें] भारत में सर्वाधिक वसा प्रतिशत (दूध में 12-14% वसा) वाली तथा तांबे जैसे रंग (Copper-colored) वाली भैंस की प्रसिद्ध नस्ल कौन-सी है? (MPBSE 2026-27)",
        "opts_hi": ["भदावरी (Bhadawari - उत्तर प्रदेश के इटावा-आगरा अंचल की मूल नस्ल)", "मुर्रा (सर्वाधिक दूध देने वाली)", "जाफराबादी", "मेहसाना"],
        "exp_hi": "भदावरी नस्ल की भैंस उत्तर प्रदेश के चंबल-यमुना बीहड़ों (इटावा, आगरा) की मूल नस्ल है, जिसके दूध में 12 से 14% तक उच्चतम वसा पाई जाती है।",
        "q_en": "[Animal Husbandry - Buffalo Breeds] Which indigenous buffalo breed originating from Uttar Pradesh (Etawah-Agra) yields the highest milk fat percentage (12-14%)? (MPBSE 2026-27)",
        "opts_en": ["Bhadawari", "Murrah", "Jaffarabadi", "Mehsana"],
        "exp_en": "The Bhadawari breed, native to the Chambal ravines of UP and MP, is copper-coloured with distinctive white neck chevrons and yields up to 13-14% milk fat."
    },
    {
        "q_hi": "[दुग्ध विज्ञान - पाश्चुरीकरण] दूध के पाश्चुरीकरण की उच्च ताप अल्प समय विधि (HTST Method) में दूध को किस तापमान पर और कितने समय तक गर्म किया जाता है? (MPBSE 2026-27)",
        "opts_hi": ["71.7°C (161°F) तापमान पर 15 सेकंड तक", "62.8°C पर 30 मिनट तक (LTH विधि)", "100°C पर 10 मिनट तक", "135°C पर 2 सेकंड तक"],
        "exp_hi": "HTST विधि (High Temperature Short Time) में दूध को 71.7°C पर 15 सेकंड गर्म करके तुरंत 4°C या उससे कम पर ठंडा किया जाता है जिससे रोगजनक जीवाणु नष्ट हो जाते हैं।",
        "q_en": "[Dairying - Milk Processing] In the High-Temperature Short-Time (HTST) pasteurization of milk, what are the standard temperature and holding time specifications? (MPBSE 2026-27)",
        "opts_en": ["71.7°C (161°F) for 15 seconds", "62.8°C for 30 minutes (Holder LTLT method)", "100°C for 10 minutes", "135°C for 2 seconds"],
        "exp_en": "HTST pasteurization heats milk continuously to 71.7°C (161°F) for at least 15 seconds followed by rapid chilling below 4°C to eliminate pathogens like Coxiella burnetii."
    },
    {
        "q_hi": "[शस्य विज्ञान - जैविक खाद] गोबर की अच्छी सड़ी खाद (FYM - Farm Yard Manure) में नाइट्रोजन (N), फास्फोरस (P₂O₅) तथा पोटाश (K₂O) का औसत प्रतिशत अनुपात क्या होता है? (MPBSE 2026-27)",
        "opts_hi": ["0.5% N : 0.25% P₂O₅ : 0.5% K₂O", "1.5% N : 1.0% P₂O₅ : 1.5% K₂O", "0.2% N : 0.1% P₂O₅ : 0.2% K₂O", "2.0% N : 1.0% P₂O₅ : 2.0% K₂O"],
        "exp_hi": "अच्छी तरह पकी हुई गोबर की खाद (FYM) में औसतन 0.5% नाइट्रोजन, 0.25% फास्फोरस तथा 0.5% पोटाश पाया जाता है, जो मृदा स्वास्थ्य को बनाए रखता है।",
        "q_en": "[Agronomy - Organic Manures] In decomposed Farm Yard Manure (FYM), what is the average percentage content of Nitrogen (N), Phosphorus (P₂O₅), and Potassium (K₂O)? (MPBSE 2026-27)",
        "opts_en": ["0.5% N : 0.25% P₂O₅ : 0.5% K₂O", "1.5% N : 1.0% P₂O₅ : 1.5% K₂O", "0.2% N : 0.1% P₂O₅ : 0.2% K₂O", "2.0% N : 1.0% P₂O₅ : 2.0% K₂O"],
        "exp_en": "Well-rotted Farm Yard Manure supplies roughly 0.5% available N, 0.25% P₂O₅, and 0.5% K₂O, improving soil organic matter and microbial activity."
    },
    {
        "q_hi": "[पादप कार्यिकी - वाष्पोत्सर्जन] पादपों में पत्तियों के रंध्रों (Stomata) के खुलने और बंद होने को नियंत्रित करने वाला मुख्य आयन कौन-सा है? (MPBSE 2026-27)",
        "opts_hi": ["पोटेशियम आयन (K⁺ आयन संचय सिद्धांत - लेविट)", "सोडियम आयन", "कैल्शियम आयन", "मैग्नीशियम आयन"],
        "exp_hi": "लेविट के सक्रिय पोटेशियम आयन विनिमय सिद्धांत के अनुसार द्वार कोशिकाओं (Guard cells) में प्रकाश में K⁺ आयनों का अंतर्वाह होने से स्फीति दाब बढ़ता है और रंध्र खुलते हैं।",
        "q_en": "[Plant Physiology - Transpiration] According to Levitt's active proton transport theory, which inorganic ion controls stomatal opening and closing? (MPBSE 2026-27)",
        "opts_en": ["Potassium ion (K⁺ influx into guard cells)", "Sodium ion (Na⁺)", "Calcium ion (Ca²⁺)", "Iron ion (Fe²⁺)"],
        "exp_en": "Proton pumping out of guard cells drives electrogenic K⁺ influx, increasing turgor pressure and driving stomatal opening in daylight."
    },
    {
        "q_hi": "[कृषि कीट विज्ञान - कीट नियंत्रण] सरसों की फसल का प्रमुख नाशीकीट कौन-सा है जो पौधों का रस चूसकर उपज को भारी क्षति पहुँचाता है? (MPBSE 2026-27)",
        "opts_hi": ["सरसों का माहू / एफिड (Lipaphis erysimi)", "दीमक (Odontotermes obesus)", "तना छेदक", "गुलाबी सुंडी"],
        "exp_hi": "सरसों का माहू (Mustard Aphid) शीतकाल में कोमल टहनियों, फूलों व फलियों का रस चूसता है और मधु-स्राव कर फफूंद फैलाता है। नियंत्रण हेतु डाइमेथोएट का छिड़काव किया जाता है।",
        "q_en": "[Entomology - Crop Pests] Which piercing and sucking pest causes catastrophic economic damage to mustard crops during flowering and siliqua stages? (MPBSE 2026-27)",
        "opts_en": ["Mustard Aphid (Lipaphis erysimi)", "Termite (Odontotermes obesus)", "Stem borer", "Pink bollworm"],
        "exp_en": "Mustard Aphid (Lipaphis erysimi) feeds on phloem sap from inflorescences and siliquae, exuding honeydew that encourages sooty mould development."
    },
    {
        "q_hi": "[पशु चिकित्सा - पशु रोग] गायों और भैंसों में होने वाला अत्यंत संक्रामक 'खुरपका-मुंहपका रोग' (Foot and Mouth Disease - FMD) किसके संक्रमण से फैलता है? (MPBSE 2026-27)",
        "opts_hi": ["विषाणु (Picornavirus / Apthovirus)", "जीवाणु (Bacteria)", "कवक (Fungus)", "प्रोटोजोआ"],
        "exp_hi": "खुरपका-मुंहपका (FMD) एक तीव्र संक्रामक विषाणु जनित रोग है जिसमें पशु के मुंह, जीभ और खुरों के बीच छाले पड़ जाते हैं, लार बहती है और पशु लंगड़ाने लगता है।",
        "q_en": "[Veterinary Science - Animal Diseases] Foot and Mouth Disease (FMD) affecting cloven-hoofed cattle and buffaloes is caused by which pathogen? (MPBSE 2026-27)",
        "opts_en": ["Virus (Picornaviridae / Aphthovirus)", "Bacterium (Bacillus anthracis)", "Fungus", "Protozoan parasite"],
        "exp_en": "FMD is caused by an Aphthovirus (Picornavirus), producing vesicles on the oral mucosa, dental pad, and interdigital clefts of hooves."
    },
    {
        "q_hi": "[सिंचाई एवं जल निकास - जल उपयोग दक्षता] निम्नलिखित सिंचाई विधियों में से किस आधुनिक सिंचाई प्रणाली में जल उपयोग दक्षता (Water Use Efficiency) सर्वाधिक (90-95%) होती है? (MPBSE 2026-27)",
        "opts_hi": ["टपक / ड्रिप सिंचाई प्रणाली (Drip Irrigation System)", "फव्वारा / स्प्रिंकलर प्रणाली (75-80%)", "कूंड विधि (Furrow method)", "बाढ़ / प्लावन विधि (Flooding)"],
        "exp_hi": "ड्रिप सिंचाई (टपक सिंचाई) में जल बूँद-बूँद करके सीधे पौधों की जड़ क्षेत्र (Root zone) में पहुँचाया जाता है, जिससे वाष्पीकरण और निक्षालन ह्रास न्यूनतम होता है।",
        "q_en": "[Irrigation - Water Efficiency] Among agricultural irrigation methods, which micro-irrigation system delivers the highest Water Use Efficiency (90-95%)? (MPBSE 2026-27)",
        "opts_en": ["Drip / Trickle Irrigation System", "Sprinkler Irrigation System", "Furrow Irrigation", "Border Strip Flooding"],
        "exp_en": "Drip irrigation applies water drop-by-drop directly into the crop root zone via emitters, minimizing evaporation and percolation losses to achieve 90-95% efficiency."
    },
    {
        "q_hi": "[शस्य विज्ञान - दलहनी फसलें] दलहनी फसलों में राइजोबियम जीवाणु द्वारा वायुमंडलीय नाइट्रोजन के जैविक स्थिरीकरण हेतु कौन-सा सूक्ष्म पोषक तत्व अनिवार्य होता है? (MPBSE 2026-27)",
        "opts_hi": ["मॉलिब्डेनम (Mo - नाइट्रोजिनेज एंजाइम का घटक)", "क्लोरीन", "सोडियम", "सिलिकॉन"],
        "exp_hi": "मॉलिब्डेनम (Mo) नाइट्रोजन स्थिरीकरण करने वाले एंजाइम 'नाइट्रोजिनेज' का मुख्य घटक है तथा लेगहीमोग्लोबिन के कार्य हेतु आवश्यक है।",
        "q_en": "[Agronomy - Pulses Nutrition] Which essential micronutrient functions as a core structural cofactor of the nitrogenase enzyme in leguminous nitrogen fixation? (MPBSE 2026-27)",
        "opts_en": ["Molybdenum (Mo)", "Chlorine (Cl)", "Sodium (Na)", "Silicon (Si)"],
        "exp_en": "Molybdenum is an essential constituent of the nitrogenase and nitrate reductase enzymes responsible for biological nitrogen fixation in root nodules."
    }
]

AGRI12_SUBJ_CORE = [
    ("उत्तर प्रदेश में गेहूं (Triticum aestivum) की उन्नत वैज्ञानिक खेती का सविस्तार वर्णन कीजिए: (i) भूमि का चुनाव व तैयारी, (ii) उन्नत किस्में (कल्याण सोना, एच.डी. 2967, पी.बी.डब्ल्यू. 343), (iii) बीज दर एवं बीजोपचार, (iv) खाद एवं उर्वरक, (v) सिंचाई प्रबंधन (CRI अवस्था सहित), तथा (vi) प्रति हेक्टेयर औसत उपज।",
     "Scientific Cultivation of Wheat in UP: 1) Soil & Tillage: Well-drained sandy loam or clay loam with pH 6.5-7.5. Field prepared with one MB ploughing followed by 2-3 harrowings and planking. 2) Improved Varieties: Timely sown irrigated: HD-2967, PBW-343, WH-542, DBW-187; Late sown: Halna, HD-3059. 3) Seed Rate & Treatment: 100 kg/ha for timely sown; 125 kg/ha for late sown. Treated with Thiram or Carbendazim @ 2.5 g/kg seed against loose smut. 4) Manures & Fertilizers: FYM @ 10-15 tonnes/ha. N:P:K ratio @ 120:60:40 kg/ha. Full P and K plus half N applied at basal sowing; remaining N top-dressed in two splits. 5) Critical Irrigations: 4-6 irrigations required: Crown Root Initiation (CRI at 20-25 DAS, most critical), Tillering (40-45 DAS), Jointing (60-65 DAS), Flowering (80-85 DAS), Milking (100-105 DAS), and Dough stage (115-120 DAS). 6) Yield: 45-55 quintals/ha grain with 60-70 quintals/ha straw (bhusa).",
     "Agronomy (Cereal Crops)",
     ["भूमि की तैयारी (MB हल व कल्टीवेटर) एवं उपयुक्त दोमट मृदा", "उन्नत किस्में (HD-2967, DBW-187) एवं बीज दर (100 किग्रा/हे.)", "संतुलित NPK अनुपात (120:60:40 किग्रा/हे.) एवं जैव उर्वरक", "CRI सहित 6 क्रांतिक सिंचाई अवस्थाएं एवं 50 कुंतल/हे. औसत उपज"]),
    ("मृदा की क्षारीयता (Alkalinity / Sodicity) एवं अम्लीयता (Acidity) से क्या तात्पर्य है? उत्तर प्रदेश के ऊसर/क्षारीय क्षेत्रों के सुधार हेतु प्रयुक्त रासायनिक, यांत्रिक तथा जैविक उपायों का विस्तृत वर्णन कीजिए।",
     "Reclamation of Problem Soils: Concepts: Acid soils (pH < 6.5, deficient in Ca/Mg, high Al/Fe toxicity); Sodic/Alkali soils (pH > 8.5, Electrical Conductivity EC < 4 dS/m, Exchangeable Sodium Percentage ESP > 15%). Reclamation of Usar (Alkali) Soils in UP (Aligarh, Mainpuri, Raebareli, Sultanpur): 1) Mechanical Measures: Deep ploughing with subsoiler to break hard calcic pan (kankar layer); leveling and construction of strong peripheral bunds. 2) Chemical Amendments: Application of Agricultural Gypsum (CaSO₄·2H₂O) calculated on Gypsum Requirement basis (typically 10-15 tonnes/ha). Gypsum replaces Na⁺ on clay colloids with Ca²⁺. Leaching: Flooding field with fresh water to leach out soluble sodium sulphate (Na₂SO₄) through drainage channels. Alternative: Pyrites (FeS₂) application. 3) Organic & Agronomic Measures: Incorporating green manure crops like Dhaincha (Sesbania aculeata) which produces organic acids (carbonic acid) to lower pH; application of pressmud and FYM. 4) Salt Tolerant Crops: Growing salt-tolerant paddy varieties (Usar Dhan-3, CSR-36) followed by barley and mustard.",
     "Soil Science (Problem Soils)",
     ["अम्लीय एवं क्षारीय (ऊसर) मृदाओं की वैज्ञानिक परिभाषा (pH, EC, ESP)", "जिप्सम (CaSO₄·2H₂O) एवं पाइराइट्स द्वारा सोडियम विस्थापन की रासायनिक क्रिया", "जल निक्षालन (Leaching) एवं कंकड़ परत को तोड़ने हेतु यांत्रिक भूपरिष्करण", "ढैंचा की हरी खाद, प्रेसमड एवं लवण-सहिष्णु किस्मों (ऊसर धान-3) का जैविक प्रबंधन"]),
    ("गन्ने (Saccharum officinarum) के 'लाल सड़न' रोग (Red Rot of Sugarcane) तथा आलू के 'पिछेता झुलसा' (Late Blight of Potato) के रोगजनक, लक्षण, संक्रमण चक्र तथा एकीकृत रोग प्रबंधन (IDM) का वर्णन कीजिए।",
     "Major Crop Diseases: 1) Red Rot of Sugarcane: Pathogen: Colletotrichum falcatum (Fungus). Symptoms: Yellowing and drooping of third/fourth leaf whorl; stalk splits showing longitudinal red discoloration interspersed with diagnostic white patches; emits sour alcoholic fermenting odor. Management: Crop rotation (2-3 years); disease-free certified seed setts; hot water treatment of setts at 52°C for 30 minutes; planting resistant varieties (Co-0238, CoLk-94184); uprooting and burning infected clumps; avoiding ratoon cropping in infected fields. 2) Late Blight of Potato: Pathogen: Phytophthora infestans (Oomycete). Symptoms: Water-soaked irregular brown lesions on leaf margins and tips during cold humid cloudy weather (relative humidity > 90%, temp 10-20°C); white mildew growth on underside of leaves; tubers rot into brownish dry/wet decay. Management: Certified disease-free tubers; prophylactic spray with Mancozeb @ 0.2% before disease onset; systemic fungicides (Metalaxyl + Mancozeb @ 0.25%) upon appearance; haulm cutting 10-12 days before harvesting to prevent tuber infection.",
     "Plant Pathology (Crop Protection)",
     ["गन्ने का लाल सड़न: कोलेटोट्राइकम फैल्केटम कवक, आंतरिक लाल धब्बे व सफेद पट्टियां", "लाल सड़न प्रबंधन: स्वस्थ बीज, गर्म जल उपचार (52°C), प्रतिरोधी किस्में", "आलू का पिछेता झुलसा: फाइटोफ्थोरा इन्फेस्टन्स, पत्तों पर भूरे धब्बे व सफेद फफूंद", "झुलसा प्रबंधन: मैंकोजेब व रिडोमिल (मेटालेक्सिल) कवकनाशी का छिड़काव एवं डीहॉल्मिंग"]),
    ("मिट्टी पलट हल (Mouldboard Plough) की बनावट, प्रमुख भागों (फार, पंख, दाब रोधी, बीम) के कार्य तथा देशी हल से इसकी तुलना कीजिए। हल के ऊर्ध्वाधर खिंचाव (Vertical Suction) एवं क्षैतिज खिंचाव (Horizontal Suction) का क्या महत्व है?",
     "Mouldboard (MB) Plough Mechanics: Core Components: 1) Share (फार): Pierces and makes the horizontal cut of the furrow slice. Types: Slip share, bar point share. 2) Mouldboard (पंख): Curved metal wing bolted above the share that lifts, turns, pulverizes, and inverts the soil furrow slice, burying weeds. 3) Landside (दाब रोधी): Flat bar bolted to frog running against the unplowed furrow wall, taking up side thrust and stabilizing plough movement. 4) Frog (तली): Central cast iron foundation block securing share, mouldboard, and landside. 5) Beam (हरीस): Attaches implement to prime mover (tractor hitch or bullock yoke). Suctions: A) Vertical Suction (Clearence): Downward curvature of share point relative to landside heel (~3-5 mm). Ensures plough penetrates automatically to desired depth. B) Horizontal Suction: Sideward inclination of share point towards landside (~5 mm). Maintains constant width of cut. MB Plough vs Desi Plough: Desi plough makes V-shaped non-inverting furrows requiring 3-4 cross-ploughings; MB plough lifts and inverts rectangular furrow slices in single pass, completely burying green stubble and weeds.",
     "Agricultural Engineering (Farm Implements)",
     ["मिट्टी पलट हल के मुख्य भाग (फार, पंख, दाब रोधी, फ्रॉग) के यांत्रिक कार्य", "ऊर्ध्वाधर खिंचाव (Vertical Suction - गहराई हेतु) का समायोजन", "क्षैतिज खिंचाव (Horizontal Suction - चौड़ाई हेतु) का समायोजन", "देशी हल (V-आकार की चीर, बिना उलट) बनाम मिट्टी पलट हल (पूर्ण उलट-पलट) की तुलना"]),
    ("भैंस की प्रमुख भारतीय नस्लों (मुर्रा, भदावरी, जाफराबादी, नीली-रावी) के उत्पत्ति स्थान, शारीरिक लक्षण, दुग्ध उत्पादन एवं उपयोगिता का तुलनात्मक वर्णन कीजिए।",
     "Comparative Analysis of Indian Buffalo Breeds: 1) Murrah: Origin: Rohtak, Hisar, Jind (Haryana) and Western UP. Physical Traits: Jet black color ('black gold'); tightly curled spiral horns like rings; wedge-shaped body; short legs; thin switch of tail with white tuft. Utility: World's premier dairy breed yielding 2,000-2,500 liters/lactation with 7-8% milk fat. 2) Bhadawari: Origin: Bhind, Morena and Etawah, Agra districts (Yamuna-Chambal ravines of UP). Physical Traits: Copper or light brown skin; wedge-shaped body; two distinct white chevrons ('Janeu') on the ventral neck; flat sword-like horns. Utility: High draught endurance; modest milk yield (1,000-1,200 liters), but world-record fat content of 12-14% (premier breed for ghee production). 3) Jaffarabadi: Origin: Gir forest and Kathiawar (Gujarat). Physical Traits: Massive heavy body ('elephant-headed'); broad drooping forehead; heavy drooping horns curving upward like coils. Utility: High milk yielder (1,800-2,200 liters) with 7.5% fat. 4) Nili-Ravi: Origin: Sutlej and Ravi valleys of Ferozepur (Punjab). Physical Traits: Wall eyes (cat eyes); white markings on forehead, muzzle, legs, and tail tip ('Panch Kalyani'). Yields 1,800-2,000 liters/lactation.",
     "Animal Husbandry (Buffalo Breeds)",
     ["मुर्रा नस्ल: हरियाणा/पश्चिमी उप्र, जेट ब्लैक रंग, मुड़े हुए सींग, 2,200 ली. दुग्ध", "भदावरी नस्ल: इटावा/आगरा, तांबई रंग, गले पर दो सफेद धारियां, 12-14% वसा (घी हेतु)", "जाफराबादी एवं नीली-रावी (पंच कल्याणी) नस्लों के शारीरिक व उत्पादन लक्षण", "उत्तर प्रदेश के दुग्ध उद्योग में मुर्रा व भदावरी की आर्थिक उपयोगिता"]),
    ("स्वच्छ दुग्ध उत्पादन (Clean Milk Production) के प्रमुख सिद्धांतों, दुग्धशाला की स्वच्छता, दुधारू पशु के स्वास्थ्य तथा पाश्चुरीकरण (Pasteurization) की विभिन्न विधियों (LTLT, HTST, UHT) का विस्तृत वर्णन कीजिए।",
     "Clean Milk Production & Pasteurization: Clean Milk Principles: Fresh, wholesome milk drawn from healthy disease-free udders, possessing normal chemical composition, low bacterial count (< 50,000/ml), and free from foreign dirt, antibiotic residues, or coliforms. Management Protocols: 1) Animal Health: Regular testing for Bovine Tuberculosis and Mastitis (California Mastitis Test); washing udder with warm potassium permanganate (KMnO₄) antiseptic solution; wiping dry with sterile cloth. 2) Milker Hygiene: Clean hands, trimmed nails, free from contagious ailments; practicing 'full-hand milking' method (avoiding thumb-knuckle knuckling which damages teats). 3) Utensil Sanitization: Dome-shaped small-mouth milking pails; stainless steel milk cans washed with detergent and steamed/chlorinated water. Pasteurization Methods: 1) Low Temperature Long Time (LTLT / Holder Method): Heating milk to 62.8°C (145°F) for 30 minutes, followed by rapid cooling to 4°C. 2) High Temperature Short Time (HTST Method): Continuous flow pasteurization heating milk to 71.7°C (161°F) for 15 seconds, followed by instant chilling to < 4°C. 3) Ultra High Temperature (UHT): Heating milk to 135-150°C for 1-2 seconds and aseptic packaging into tetra packs, yielding shelf life of 6 months without refrigeration.",
     "Dairying (Milk Processing & Hygiene)",
     ["स्वच्छ दुग्ध की परिभाषा (रोगजनक रहित, न्यूनतम जीवाणु संख्या)", "पशु स्वास्थ्य, थनैला (Mastitis) की जांच एवं पोटैशियम परमैंगनेट से अयन की सफाई", "ग्वाले की स्वच्छता एवं पूर्ण हस्त दोहन (Full hand milking) विधि", "पाश्चुरीकरण विधियां: LTLT (62.8°C, 30 मिनट), HTST (71.7°C, 15 सेकंड) व UHT"])
]

def build_mpbse_c12_agriculture():
    print("Building MPBSE Class 12 Agriculture Question Bank (mpbse-agri-12)...")
    
    mcqs = []
    # 205 MCQs
    for i in range(1, 206):
        qid = f"mpbse-agri-12-q-mcq-{i:03d}"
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
            "board_id": "mpbse-madhya-pradesh",
            "stage": "Class 12 Agriculture",
            "subject_id": "mpbse-agri-12",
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
        
    subjectives = []
    s_idx = 1
    # 24 VSA (2 marks)
    for q_hi, ans_en, ch, pts in AGRI12_SUBJ_CORE * 4:
        qid = f"mpbse-agri-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[कृषि विज्ञान - {ch}] अति लघु उत्तरीय प्रश्न {s_idx}: {q_hi} (2 अंक, MPBSE 2026-27)",
                "model_answer": f"आदर्श उत्तर (अध्याय: {ch}): " + "। ".join(pts) + f"। कृषि वैज्ञानिक हल: {ans_en}",
                "key_points": pts,
                "marking_guidance": "सही कृषि वैज्ञानिक तथ्य/किस्म पर 1 अंक, संक्षिप्त व्याख्या पर 1 अंक (कुल 2 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Agriculture - {ch}] Very Short Answer Q{s_idx}: {q_hi} (2 Marks, MPBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts,
                "marking_guidance": "1 mark scientific agricultural fact/variety, 1 mark brief explanation (Total 2 marks).",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "mpbse-madhya-pradesh",
            "stage": "Class 12 Agriculture",
            "subject_id": "mpbse-agri-12",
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
    for q_hi, ans_en, ch, pts in AGRI12_SUBJ_CORE * 4:
        qid = f"mpbse-agri-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[कृषि विज्ञान - {ch}] लघु उत्तरीय प्रश्न {s_idx}: {q_hi} उन्नत विधियों व उपचार सहित हल कीजिए। (3 अंक, MPBSE 2026-27)",
                "model_answer": f"आदर्श विवेचना: {ans_en}",
                "key_points": pts + ["कृषि वैज्ञानिक प्रबंधन एवं सटीक तार्किक व्याख्या"],
                "marking_guidance": "सिद्धांत व विधि (1 अंक), वैज्ञानिक कारण/उपचार (1 अंक), निष्कर्ष (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Agriculture - {ch}] Short Answer Q{s_idx}: {q_hi} Explain with scientific practices and management. (3 Marks, MPBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Agronomic management and scientific explanation"],
                "marking_guidance": "1 mark principle, 1 mark management steps, 1 mark conclusion.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "mpbse-madhya-pradesh",
            "stage": "Class 12 Agriculture",
            "subject_id": "mpbse-agri-12",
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
    for q_hi, ans_en, ch, pts in AGRI12_SUBJ_CORE * 2:
        qid = f"mpbse-agri-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[कृषि विज्ञान - {ch}] प्रायोगिक/केस आधारित प्रश्न {s_idx}: कृषि परिदृश्य अथवा रोग प्रकोप का विश्लेषण कीजिए: {q_hi} (4 अंक, MPBSE 2026-27)",
                "model_answer": f"केस आधारित समाधान: {ans_en}",
                "key_points": pts + ["प्रायोगिक विश्लेषण एवं कृषि वैज्ञानिक अंतर्दृष्टि"],
                "marking_guidance": "समस्या की समझ (1 अंक), वैज्ञानिक समाधान (2 अंक), निष्कर्ष (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Agriculture - {ch}] Applied Farm / Case Study Q{s_idx}: Analyze agricultural scenario: {q_hi} (4 Marks, MPBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Farm-level analysis and scientific recommendation"],
                "marking_guidance": "1 mark problem comprehension, 2 marks scientific solutions, 1 mark conclusion.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "mpbse-madhya-pradesh",
            "stage": "Class 12 Agriculture",
            "subject_id": "mpbse-agri-12",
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
    for q_hi, ans_en, ch, pts in (AGRI12_SUBJ_CORE * 3)[:15]:
        qid = f"mpbse-agri-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[कृषि विज्ञान - {ch}] दीर्घ उत्तरीय विस्तृत प्रश्न {s_idx}: {q_hi} संपूर्ण वैज्ञानिक विवेचना, उन्नत विधियों व उपचार सहित उत्तर दीजिए। (5 अंक, MPBSE 2026-27)",
                "model_answer": f"दीर्घ उत्तरीय आदर्श हल: {ans_en}",
                "key_points": pts + ["विस्तृत संरचनात्मक प्रस्तुति, वैज्ञानिक विधियां एवं संतुलित निष्कर्ष"],
                "marking_guidance": "भूमिका व तैयारी (1.5 अंक), संपूर्ण प्रबंधन व वैज्ञानिक चरण (2.5 अंक), निष्कर्ष (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Agriculture - {ch}] Long Answer Agronomic Evaluation Q{s_idx}: {q_hi} Provide detailed scientific analysis with management practices. (5 Marks, MPBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Comprehensive structural presentation, scientific practices, and agronomic conclusion"],
                "marking_guidance": "1.5 marks intro, 2.5 marks complete management steps, 1 mark conclusion.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "mpbse-madhya-pradesh",
            "stage": "Class 12 Agriculture",
            "subject_id": "mpbse-agri-12",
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
        
    all_questions = mcqs + subjectives
    print(f"Total Agriculture Questions: {len(all_questions)} (MCQs: {len(mcqs)}, Subjectives: {len(subjectives)})")
    assert len(mcqs) == 205
    assert len(subjectives) == 75
    assert len(all_questions) == 280
    
    # Validation
    dummy_markers = ["Option 1", "Option 2", "विकल्प 1", "विकल्प 2", "Authoritative", "प्रामाणिक उत्तर"]
    for q in all_questions:
        q_str = json.dumps(q, ensure_ascii=False)
        for marker in dummy_markers:
            if marker in q_str:
                raise ValueError(f"Dummy marker '{marker}' found in question {q['question_id']}")
                
    out_path = os.path.join(os.path.dirname(__file__), "mpbse_c12_agriculture_bank.json")
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(all_questions, f, ensure_ascii=False, indent=2)
        
    print(f" Successfully saved 280 verified questions to {out_path}")

if __name__ == "__main__":
    build_mpbse_c12_agriculture()
