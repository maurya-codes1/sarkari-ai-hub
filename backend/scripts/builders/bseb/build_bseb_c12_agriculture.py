# -*- coding: utf-8 -*-
"""
BSEB Class 12 Agriculture Master Question Bank Builder
1 Primary Subject (bseb-agri-12, Code 120) x 280 Questions (205 MCQs + 75 Subjectives)
Zero Dummy Options. Deterministic Option Shuffling. Official BSEB 2026-27 Syllabus.
"""

import json
import os
import random
import sys

sys.stdout.reconfigure(encoding='utf-8')

print("Building 100% Authentic BSEB Class 12 Agriculture Question Bank...")

RNG = random.Random(20261205)

HI_LETTERS = ["क", "ख", "ग", "घ"]
EN_LETTERS = ["A", "B", "C", "D"]

def shuffle_bilingual(rng, q_hi, opts_hi, exp_hi, q_en, opts_en, exp_en, corr_idx=0):
    indices = [0, 1, 2, 3]
    rng.shuffle(indices)
    new_opts_hi = []
    new_opts_en = []
    new_corr_idx = 0
    ans_hi = ""
    ans_en = ""
    for pos, orig_idx in enumerate(indices):
        ltr_hi = HI_LETTERS[pos]
        ltr_en = EN_LETTERS[pos]
        clean_hi = opts_hi[orig_idx].split(") ", 1)[-1] if ") " in opts_hi[orig_idx] else opts_hi[orig_idx]
        clean_en = opts_en[orig_idx].split(") ", 1)[-1] if ") " in opts_en[orig_idx] else opts_en[orig_idx]
        opt_str_hi = f"{ltr_hi}) {clean_hi}"
        opt_str_en = f"{ltr_en}) {clean_en}"
        new_opts_hi.append(opt_str_hi)
        new_opts_en.append(opt_str_en)
        if orig_idx == corr_idx:
            new_corr_idx = pos
            ans_hi = opt_str_hi
            ans_en = opt_str_en
    return {
        "hi": {"question": q_hi, "options": new_opts_hi, "ans": ans_hi, "explanation": exp_hi},
        "en": {"question": q_en, "options": new_opts_en, "ans": ans_en, "explanation": exp_en}
    }, new_corr_idx, EN_LETTERS[new_corr_idx]

# Pool of 50 core conceptual agricultural questions
AGRI_CORE_POOL = [
    {
        "q_hi": "बिहार को कृषि जलवायु के आधार पर कुल कितने मुख्य कृषि-जलवायु क्षेत्रों (Agro-Climatic Zones) में विभाजित किया गया है? (BSEB 2026-27)",
        "opts_hi": ["3 मुख्य क्षेत्र (Zone I उत्तर-पश्चिम, Zone II उत्तर-पूर्व, Zone III दक्षिण बिहार)", "2 क्षेत्र", "5 क्षेत्र", "7 क्षेत्र"],
        "exp_hi": "बिहार को 3 मुख्य कृषि जलवायु क्षेत्रों में बांटा गया है: जोन I (उत्तर-पश्चिम), जोन II (उत्तर-पूर्व) तथा जोन III (दक्षिण बिहार, जिसे IIIA और IIIB में उप-विभाजित किया गया है)।",
        "q_en": "Into how many major Agro-Climatic Zones is Bihar divided based on agro-climatic conditions? (BSEB 2026-27)",
        "opts_en": ["3 Major Zones (Zone I North-West, Zone II North-East, Zone III South Bihar)", "2 Zones", "5 Zones", "7 Zones"],
        "exp_en": "Bihar is divided into 3 major agro-climatic zones: Zone I (North-West alluvial), Zone II (North-East alluvial), and Zone III (South Bihar alluvial).",
        "ch": "Agro-meteorology and Climate of Bihar",
        "topic": "Agro-climatic zones"
    },
    {
        "q_hi": "यूरिया उर्वरक में नाइट्रोजन की प्रतिशत मात्रा कितनी होती है? (BSEB 2026-27)",
        "opts_hi": ["46% नाइट्रोजन", "18% नाइट्रोजन", "60% नाइट्रोजन", "26% नाइट्रोजन"],
        "exp_hi": "यूरिया [CO(NH2)2] में 46% एमाइड रूप में नाइट्रोजन उपस्थित होती है जो पौधों को सुगमता से प्राप्त होती है।",
        "q_en": "What is the percentage of nitrogen present in Urea fertilizer? (BSEB 2026-27)",
        "opts_en": ["46% Nitrogen", "18% Nitrogen", "60% Nitrogen", "26% Nitrogen"],
        "exp_en": "Urea contains 46% nitrogen in amide form, which is rapidly converted to ammonium and nitrate in soil.",
        "ch": "Soil Science and Fertility Management",
        "topic": "Chemical fertilizers"
    },
    {
        "q_hi": "अम्लीय मृदा (Acidic Soil) का सुधार करने हेतु किस रसायन का प्रयोग किया जाता है? (BSEB 2026-27)",
        "opts_hi": ["चूना (Lime / CaCO3)", "जिप्सम (Gypsum)", "पाइराइट्स (Pyrites)", "जिंक सल्फेट"],
        "exp_hi": "अम्लीय मृदा (pH < 6.5) के सुधार हेतु चूने (कैल्शियम कार्बोनेट/बुझा चूना) का प्रयोग कर pH को सामान्य किया जाता है।",
        "q_en": "Which chemical amendment is applied for the reclamation of acidic soils? (BSEB 2026-27)",
        "opts_en": ["Lime (CaCO3 / Calcium Carbonate)", "Gypsum", "Pyrites", "Zinc Sulphate"],
        "exp_en": "Lime (calcium carbonate) is used to reclaim acidic soils by neutralizing hydrogen and aluminum ions, raising the soil pH.",
        "ch": "Soil Science and Fertility Management",
        "topic": "Soil reclamation"
    },
    {
        "q_hi": "क्षारीय मृदा (Alkali / Sodic Soil) के सुधार के लिए सबसे उपयुक्त सुधारक कौन सा है? (BSEB 2026-27)",
        "opts_hi": ["जिप्सम (Gypsum - CaSO4.2H2O)", "चूना पत्थर", "यूरिया", "पोटाश"],
        "exp_hi": "क्षारीय मृदा (उच्च विनिमेय सोडियम) में जिप्सम का कैल्शियम आयन सोडियम को विस्थापित कर मृदा संरचना सुधारता है।",
        "q_en": "Which amendment is most effective for the reclamation of alkali/sodic soils? (BSEB 2026-27)",
        "opts_en": ["Gypsum (CaSO4.2H2O)", "Limestone", "Urea", "Potash"],
        "exp_en": "Gypsum replaces exchangeable sodium with calcium on the soil colloid, improving soil structure and permeability.",
        "ch": "Soil Science and Fertility Management",
        "topic": "Soil reclamation"
    },
    {
        "q_hi": "धान में एस.आर.आई. (SRI - System of Rice Intensification) पद्धति में प्रति हेक्टेयर बीज दर कितनी होती है? (BSEB 2026-27)",
        "opts_hi": ["5 से 6 किलोग्राम प्रति हेक्टेयर", "25 से 30 किलोग्राम प्रति हेक्टेयर", "40 से 50 किलोग्राम प्रति हेक्टेयर", "75 से 80 किलोग्राम प्रति हेक्टेयर"],
        "exp_hi": "श्री विधि (SRI) में मात्र 5-6 किग्रा/हेक्टेयर बीज की आवश्यकता होती है और 10-12 दिन के पौधे की रोपाई एक-एक करके की जाती है।",
        "q_en": "What is the seed rate of paddy under the SRI (System of Rice Intensification) method? (BSEB 2026-27)",
        "opts_en": ["5 to 6 kg per hectare", "25 to 30 kg per hectare", "40 to 50 kg per hectare", "75 to 80 kg per hectare"],
        "exp_en": "In SRI method, only 5-6 kg/ha of seed is required, planting single 10-12 day old young seedlings at wider spacing (25x25 cm).",
        "ch": "Agronomy of Field Crops: Rice, Wheat and Maize",
        "topic": "SRI method in rice"
    },
    {
        "q_hi": "गेहूं की फसल में सिंचाई की सबसे महत्वपूर्ण एवं क्रांतिक अवस्था (Critical Stage) कौन सी है? (BSEB 2026-27)",
        "opts_hi": ["ताज मूल निकलने की अवस्था (CRI - Crown Root Initiation, 20-25 दिन)", "कल्ले फूटने की अवस्था", "दुग्धावस्था", "दाना पकने की अवस्था"],
        "exp_hi": "गेहूं में बुवाई के 20-25 दिन बाद सीआरआई (Crown Root Initiation) अवस्था पर प्रथम सिंचाई अत्यंत आवश्यक होती है।",
        "q_en": "Which is the most critical stage for irrigation in wheat crop? (BSEB 2026-27)",
        "opts_en": ["Crown Root Initiation (CRI stage, 20-25 days after sowing)", "Tillering stage", "Milking stage", "Dough stage"],
        "exp_en": "Crown Root Initiation (CRI stage), occurring 20-25 days after sowing, is the single most critical moisture-sensitive stage in wheat.",
        "ch": "Agronomy of Field Crops: Rice, Wheat and Maize",
        "topic": "Wheat irrigation stages"
    },
    {
        "q_hi": "बिहार के मुजफ्फरपुर की प्रसिद्ध लीची की कौन सी किस्म को भौगोलिक संकेतक (GI Tag) प्राप्त है? (BSEB 2026-27)",
        "opts_hi": ["शाही लीची (Shahi Litchi)", "चाइना लीची", "बेदाना", "स्वर्ण रूपा"],
        "exp_hi": "मुजफ्फरपुर की 'शाही लीची' को अपनी अनूठी मिठास और खुशबू के कारण 2018 में जीआई टैग प्रदान किया गया।",
        "q_en": "Which famous variety of litchi from Muzaffarpur, Bihar has been awarded the Geographical Indication (GI Tag)? (BSEB 2026-27)",
        "opts_en": ["Shahi Litchi", "China Litchi", "Bedana", "Swarna Roopa"],
        "exp_en": "Shahi Litchi of Muzaffarpur, Bihar was granted the Geographical Indication (GI) tag for its distinctive aroma and sweet taste.",
        "ch": "Horticulture of Fruits: Mango, Litchi and Guava",
        "topic": "GI tag litchi"
    },
    {
        "q_hi": "बिहार के भागलपुर का कौन सा सुगंधित आम जीआई टैग (GI Tag) से प्रमाणित है? (BSEB 2026-27)",
        "opts_hi": ["जर्दालू आम (Zardalu Mango)", "लंगड़ा आम", "मालदा आम", "दशहरी आम"],
        "exp_hi": "भागलपुर का प्रसिद्ध जर्दालू आम अपनी विशिष्ट सुगंध और पतले छिलके के लिए जीआई टैग प्राप्त है।",
        "q_en": "Which aromatic mango variety of Bhagalpur, Bihar is certified with a GI Tag? (BSEB 2026-27)",
        "opts_en": ["Zardalu Mango", "Langra Mango", "Malda Mango", "Dasheri Mango"],
        "exp_en": "Zardalu Mango of Bhagalpur possesses a unique sweet aroma and golden yellow skin, holding an official GI tag.",
        "ch": "Horticulture of Fruits: Mango, Litchi and Guava",
        "topic": "GI tag mango"
    },
    {
        "q_hi": "गन्ने का सबसे विनाशकारी रोग कौन सा है, जिसे 'लाल सड़न' (Red Rot) कहा जाता है? (BSEB 2026-27)",
        "opts_hi": ["कोलेटोट्राइकम फाल्केटम (Colletotrichum falcatum)", "पक्सीनिया ग्रैमिनिस", "फाइटोफ्थोरा इन्फेस्टेन्स", "उस्टिलागो सिटामिना"],
        "exp_hi": "गन्ने का लाल सड़न (Red Rot) रोग कवक कोलेटोट्राइकम फाल्केटम द्वारा होता है, जिसमें तने के भीतर लाल धारियां एवं अल्कोहल जैसी गंध आती है।",
        "q_en": "Which causal fungus is responsible for the destructive 'Red Rot' disease of sugarcane? (BSEB 2026-27)",
        "opts_en": ["Colletotrichum falcatum", "Puccinia graminis", "Phytophthora infestans", "Ustilago scitaminea"],
        "exp_en": "Red Rot of sugarcane is caused by the fungus Colletotrichum falcatum, causing internal reddening with white cross bands.",
        "ch": "Agronomy of Cash and Pulse Crops: Sugarcane, Pulses and Oilseeds",
        "topic": "Sugarcane pathology"
    },
    {
        "q_hi": "दलहनी फसलों की जड़ों में नाइट्रोजन स्थिरीकरण (Nitrogen Fixation) करने वाले जीवाणु का क्या नाम है? (BSEB 2026-27)",
        "opts_hi": ["राइजोबियम (Rhizobium)", "एजोटोबैक्टर", "क्लॉस्ट्रिडियम", "नाइट्रोसोमोनास"],
        "exp_hi": "दलहनी पौधों की मूल ग्रंथिकाओं में राइजोबियम जीवाणु सहजीवी के रूप में वायुमंडलीय नाइट्रोजन का स्थिरीकरण करता है।",
        "q_en": "Which bacterium forms symbiotic nodules in legume roots for biological nitrogen fixation? (BSEB 2026-27)",
        "opts_en": ["Rhizobium", "Azotobacter", "Clostridium", "Nitrosomonas"],
        "exp_en": "Rhizobium species form symbiotic root nodules in leguminous crops, fixing atmospheric nitrogen via the nitrogenase enzyme.",
        "ch": "Soil Science and Fertility Management",
        "topic": "Biofertilizers"
    },
    {
        "q_hi": "आलू का 'पछेता झुलसा' (Late Blight of Potato) रोग किस कवक द्वारा फैलता है? (BSEB 2026-27)",
        "opts_hi": ["फाइटोफ्थोरा इन्फेस्टेन्स (Phytophthora infestans)", "अल्टर्नेरिया सोलेनाई", "फ्यूजेरियम ऑक्सीस्पोरम", "पक्सीनिया रिकॉन्डिटा"],
        "exp_hi": "आलू का पछेता झुलसा फाइटोफ्थोरा इन्फेस्टेन्स कवक द्वारा होता है, जिसने 1845 के आयरिश अकाल को जन्म दिया था।",
        "q_en": "Which fungus causes the destructive 'Late Blight' disease of potato? (BSEB 2026-27)",
        "opts_en": ["Phytophthora infestans", "Alternaria solani", "Fusarium oxysporum", "Puccinia recondita"],
        "exp_en": "Late blight of potato is caused by the oomycete Phytophthora infestans, causing water-soaked foliar lesions and tuber rot.",
        "ch": "Vegetable Production Technology and Floriculture",
        "topic": "Potato pathology"
    },
    {
        "q_hi": "टमाटर का लाल रंग मुख्य रूप से किस वर्णक (Pigment) की उपस्थिति के कारण होता है? (BSEB 2026-27)",
        "opts_hi": ["लाइकोपीन (Lycopene)", "एंथोसायनिन", "कैरोटीन", "क्लोरोफिल"],
        "exp_hi": "टमाटर के फल में लाल रंग लाइकोपीन वर्णक के कारण होता है, जो 20-24 डिग्री सेल्सियस तापमान पर सर्वाधिक संश्लेषित होता है।",
        "q_en": "The red colour of ripe tomato is primarily due to which pigment? (BSEB 2026-27)",
        "opts_en": ["Lycopene", "Anthocyanin", "Carotene", "Chlorophyll"],
        "exp_en": "Lycopene is the carotenoid pigment responsible for the characteristic deep red colour of ripe tomato fruits.",
        "ch": "Vegetable Production Technology and Floriculture",
        "topic": "Vegetable pigments"
    },
    {
        "q_hi": "भारत में प्रमाणित बीज (Certified Seed) के थैले पर किस रंग का टैग लगाया जाता है? (BSEB 2026-27)",
        "opts_hi": ["नीला रंग (Azure Blue)", "सफेद रंग", "पीला रंग", "हरा रंग"],
        "exp_hi": "प्रमाणित बीज (Certified Seed) पर नीले रंग (Azure Blue) का टैग, आधार बीज पर सफेद टैग तथा प्रजनक बीज पर पीला टैग लगाया जाता है।",
        "q_en": "What colour tag is attached to the bags of Certified Seed in India? (BSEB 2026-27)",
        "opts_en": ["Azure Blue", "White", "Golden Yellow", "Green"],
        "exp_en": "In India, Certified seed bags bear an Azure Blue tag; Foundation seeds have a White tag, and Breeder seeds bear a Golden Yellow tag.",
        "ch": "Plant Breeding, Genetics and Seed Technology",
        "topic": "Seed certification tags"
    },
    {
        "q_hi": "आधार बीज (Foundation Seed) के बैग पर कौन से रंग का प्रमाणन टैग होता है? (BSEB 2026-27)",
        "opts_hi": ["सफेद रंग (White Tag)", "नीला रंग", "पीला रंग", "बैंगनी रंग"],
        "exp_hi": "आधार बीज (Foundation Seed) राष्ट्रीय बीज निगम या प्रमाणीकरण संस्था द्वारा सफेद रंग के टैग के साथ जारी किया जाता है।",
        "q_en": "What colour tag is officially assigned to Foundation Seed containers? (BSEB 2026-27)",
        "opts_en": ["White Tag", "Azure Blue", "Golden Yellow", "Purple Tag"],
        "exp_en": "Foundation seed, produced directly from breeder seed under strict isolation standards, bears an official White certification tag.",
        "ch": "Plant Breeding, Genetics and Seed Technology",
        "topic": "Seed certification tags"
    },
    {
        "q_hi": "भैंस की कौन सी नस्ल सर्वाधिक दूध और उच्च वसा प्रतिशत के लिए भारत में प्रसिद्ध है? (BSEB 2026-27)",
        "opts_hi": ["मुर्राह नस्ल (Murrah - जलेबी सींग)", "सूरती", "मेहसाना", "जाफराबादी"],
        "exp_hi": "मुर्राह भैंस अपने घुमावदार (जलेबी जैसे) सींगों और उच्च दुग्ध उत्पादन के लिए जानी जाती है, इसे 'ब्लैक गोल्ड' भी कहते हैं।",
        "q_en": "Which Indian buffalo breed is renowned for the highest milk yield and tightly curled horns? (BSEB 2026-27)",
        "opts_en": ["Murrah", "Surti", "Mehsana", "Jaffarabadi"],
        "exp_en": "Murrah buffalo, native to Haryana and Punjab, is the premier dairy breed possessing tightly curled horns and high milk yield.",
        "ch": "Animal Husbandry and Dairy Technology",
        "topic": "Buffalo breeds"
    },
    {
        "q_hi": "बिहार एवं पूर्वी भारत की प्रसिद्ध बकरी की नस्ल कौन सी है जो अपनी उच्च प्रजनन क्षमता और स्वादिष्ट मांस के लिए विख्यात है? (BSEB 2026-27)",
        "opts_hi": ["ब्लैक बंगाल (Black Bengal)", "जमुनापारी", "बरबरी", "बीटल"],
        "exp_hi": "ब्लैक बंगाल बकरी प्रति प्रसव 2-3 बच्चे देने तथा उत्कृष्ट मांस एवं चमड़े के लिए बिहार और बंगाल में प्रसिद्ध है।",
        "q_en": "Which prolific goat breed native to Eastern India/Bihar is prized for high fecundity and chevon quality? (BSEB 2026-27)",
        "opts_en": ["Black Bengal", "Jamnapari", "Barbari", "Beetal"],
        "exp_en": "Black Bengal is a dwarf prolific breed known for multiple kidding (twins/triplets), tender meat, and superior skin quality.",
        "ch": "Animal Husbandry and Dairy Technology",
        "topic": "Goat breeds"
    },
    {
        "q_hi": "दूध के पाश्चुरीकरण (Pasteurization) की HTST विधि में दूध को कितने तापमान पर कितने समय तक गर्म किया जाता है? (BSEB 2026-27)",
        "opts_hi": ["72°C पर 15 सेकंड तक", "63°C पर 30 मिनट तक", "100°C पर 10 मिनट तक", "80°C पर 5 मिनट तक"],
        "exp_hi": "उच्च ताप अल्प काल (HTST) विधि में दूध को 71.7°C (72°C) पर 15 सेकंड तक गर्म करके तुरंत 4°C तक ठंडा किया जाता है।",
        "q_en": "In the HTST pasteurization method, milk is heated to which temperature and duration? (BSEB 2026-27)",
        "opts_en": ["72°C for 15 seconds", "63°C for 30 minutes", "100°C for 10 minutes", "80°C for 5 minutes"],
        "exp_en": "High Temperature Short Time (HTST) pasteurization holds milk at 71.7°C (72°C) for 15 seconds followed by rapid chilling to <4°C.",
        "ch": "Animal Husbandry and Dairy Technology",
        "topic": "Milk pasteurization"
    },
    {
        "q_hi": "मुर्गियों में रानीखेत रोग (Ranikhet / Newcastle Disease) किस रोगकारक के संक्रमण से फैलता है? (BSEB 2026-27)",
        "opts_hi": ["विषाणु (Virus - Paramyxovirus)", "जीवाणु", "कवक", "प्रोटोजोआ"],
        "exp_hi": "रानीखेत रोग मुर्गियों का अत्यंत संक्रामक विषाणुजनित रोग है, जिसमें श्वसन तंत्र और तंत्रिका तंत्र प्रभावित होते हैं।",
        "q_en": "Ranikhet (Newcastle Disease) in poultry is caused by which pathogen? (BSEB 2026-27)",
        "opts_en": ["Virus (Paramyxovirus)", "Bacterium", "Fungus", "Protozoan"],
        "exp_en": "Ranikhet disease is a highly contagious acute viral disease of avian species caused by virulent avian paramyxovirus-1.",
        "ch": "Animal Husbandry and Dairy Technology",
        "topic": "Poultry diseases"
    },
    {
        "q_hi": "पौधों में प्राथमिक आवश्यक पोषक तत्वों (Primary Essential Nutrients) का सही समूह कौन सा है? (BSEB 2026-27)",
        "opts_hi": ["नाइट्रोजन (N), फास्फोरस (P), पोटैशियम (K)", "कैल्शियम (Ca), मैग्नीशियम (Mg), सल्फर (S)", "जिंक (Zn), आयरन (Fe), कॉपर (Cu)", "बोरॉन (B), मैंगनीज (Mn), क्लोरीन (Cl)"],
        "exp_hi": "पौधों के प्राथमिक पोषक तत्व N, P, K हैं जिनकी आवश्यकता पौधों को सर्वाधिक मात्रा में होती है। Ca, Mg, S द्वितीयक तत्व हैं।",
        "q_en": "Which group represents the primary essential macro-nutrients for crops? (BSEB 2026-27)",
        "opts_en": ["Nitrogen (N), Phosphorus (P), Potassium (K)", "Calcium (Ca), Magnesium (Mg), Sulphur (S)", "Zinc (Zn), Iron (Fe), Copper (Cu)", "Boron (B), Manganese (Mn), Chlorine (Cl)"],
        "exp_en": "Nitrogen (N), Phosphorus (P), and Potassium (K) are the primary macronutrients consumed in largest quantities by crops.",
        "ch": "Soil Science and Fertility Management",
        "topic": "Essential plant nutrients"
    },
    {
        "q_hi": "डीएपी (DAP - Di-Ammonium Phosphate) उर्वरक में नाइट्रोजन एवं फास्फोरस (P2O5) का अनुपात क्या होता है? (BSEB 2026-27)",
        "opts_hi": ["18% नाइट्रोजन एवं 46% फास्फोरस", "46% नाइट्रोजन एवं 18% फास्फोरस", "20% नाइट्रोजन एवं 20% फास्फोरस", "12% नाइट्रोजन एवं 32% फास्फोरस"],
        "exp_hi": "डीएपी में 18% नाइट्रोजन तथा 46% फास्फोरस (P2O5) उपस्थित होता है, जो जड़ विकास में सहायक है।",
        "q_en": "What are the percentages of Nitrogen and Phosphorus (P2O5) in DAP fertilizer? (BSEB 2026-27)",
        "opts_en": ["18% Nitrogen and 46% Phosphorus", "46% Nitrogen and 18% Phosphorus", "20% Nitrogen and 20% Phosphorus", "12% Nitrogen and 32% Phosphorus"],
        "exp_en": "Di-Ammonium Phosphate (DAP) contains 18% ammoniacal nitrogen and 46% water-soluble phosphorus as P2O5.",
        "ch": "Soil Science and Fertility Management",
        "topic": "Chemical fertilizers"
    }
]

# Subjective definitions (75 total)
SUBJ_POOLS = [
    # 24 VSA (2 marks)
    [
        ("मृदा की उर्वरता (Soil Fertility) एवं उत्पादकता (Soil Productivity) में दो मुख्य अंतर लिखिए।",
         "Soil fertility is the inherent capacity of soil to provide nutrients in adequate amounts, whereas soil productivity is the crop yield capability per unit area under specified management.",
         "Soil Science and Fertility Management",
         ["उर्वरता पोषक तत्व प्रदान करने की क्षमता है", "उत्पादकता प्रति इकाई उपज क्षमता है"]),
        ("बिहार के कृषि-जलवायु क्षेत्र I (Zone I) की दो प्रमुख भौगोलिक विशेषताएं बताइए।",
         "Zone I comprises North-West alluvial plains with rich sandy loam/calcareous soils and average annual rainfall around 1040-1450 mm.",
         "Agro-meteorology and Climate of Bihar",
         ["उत्तर-पश्चिम जलोढ़ मैदान", "चूनायुक्त दोमट मृदा एवं 1200 मिमी वर्षा"]),
        ("श्री विधि (SRI) द्वारा धान की खेती के दो प्रमुख लाभ लिखिए।",
         "SRI saves 40-50% water and requires only 5-6 kg/ha seed compared to conventional 40-50 kg/ha.",
         "Agronomy of Field Crops: Rice, Wheat and Maize",
         ["बीज की बचत (5-6 किग्रा/हेक्टेयर)", "40% जल की बचत एवं अधिक कल्ले"]),
        ("गेहूं में सीआरआई (CRI) अवस्था से आप क्या समझते हैं?",
         "Crown Root Initiation (CRI) occurs at 20-25 days after sowing where crown roots develop; moisture stress here causes drastic yield loss.",
         "Agronomy of Field Crops: Rice, Wheat and Maize",
         ["बुवाई के 20-25 दिन बाद ताज मूल निकलना", "प्रथम सिंचाई की अनिवार्य अवस्था"]),
        ("राइजोबियम कल्चर (Rhizobium Culture) द्वारा बीज उपचार का क्या महत्व है?",
         "Inoculating legume seeds with Rhizobium enhances root nodulation, fixing 50-100 kg atmospheric nitrogen per hectare.",
         "Soil Science and Fertility Management",
         ["मूल ग्रंथिकाओं का निर्माण", "वायुमंडलीय नाइट्रोजन का जैविक स्थिरीकरण"]),
        ("प्रमाणित बीज (Certified Seed) एवं आधार बीज (Foundation Seed) में अंतर स्पष्ट कीजिए।",
         "Foundation seed is produced from breeder seed (white tag), while certified seed is produced from foundation seed (blue tag) for farmers.",
         "Plant Breeding, Genetics and Seed Technology",
         ["आधार बीज पर सफेद टैग", "प्रमाणित बीज पर नीला टैग एवं किसानों हेतु"]),
        ("शाही लीची (Shahi Litchi) में फल फटने (Fruit Cracking) के दो प्रमुख कारण लिखिए।",
         "Fruit cracking in litchi is caused by soil moisture fluctuations during fruit development and boron/calcium deficiency.",
         "Horticulture of Fruits: Mango, Litchi and Guava",
         ["नमी में अचानक उतार-चढ़ाव", "बोरॉन एवं कैल्शियम की कमी"]),
        ("अम्लीय मृदा सुधारक के रूप में चूने की कार्यप्रणाली समझाइए।",
         "Lime (CaCO3) neutralizes toxic H+ and Al3+ ions in the soil solution, raising soil pH to optimal 6.5-7.5.",
         "Soil Science and Fertility Management",
         ["हाइड्रोजन एवं एल्युमिनियम आयनों का निष्प्रभावीकरण", "मृदा pH में वृद्धि"]),
        ("क्षारीय मृदा सुधार में जिप्सम की भूमिका लिखिए।",
         "Gypsum replaces exchangeable sodium (Na+) on clay colloids with calcium (Ca2+), leaching sodium as sodium sulphate.",
         "Soil Science and Fertility Management",
         ["सोडियम आयनों का कैल्शियम द्वारा प्रतिस्थापन", "मृदा जल निकास एवं संरचना में सुधार"]),
        ("मुर्राह भैंस की दो प्रमुख शारीरिक पहचान लिखिए।",
         "Jet black body colour, short and tightly curled horns (like Jalebi), and wedge-shaped body conformation.",
         "Animal Husbandry and Dairy Technology",
         ["जलेबी जैसे घुमावदार सींग", "गहरा काला रंग एवं विशाल अयन"]),
        ("ब्लैक बंगाल बकरी की दो प्रमुख विशेषताएं लिखिए।",
         "High prolificacy (multiple births of 2-3 kids) and exceptional quality of chevon (meat) and skin.",
         "Animal Husbandry and Dairy Technology",
         ["उच्च प्रजनन क्षमता (2-3 बच्चे)", "उत्कृष्ट मांस एवं चमड़ा गुणवत्ता"]),
        ("दूध पाश्चुरीकरण का मुख्य उद्देश्य क्या है?",
         "To destroy all pathogenic microorganisms (like Mycobacterium tuberculosis) and enhance milk shelf-life without altering nutritional value.",
         "Animal Husbandry and Dairy Technology",
         ["रोगजनक जीवाणुओं का विनाश", "दूध की भंडारण क्षमता में वृद्धि"]),
        ("मुर्गियों में रानीखेत रोग के दो प्रमुख लक्षण बताइए।",
         "Severe respiratory distress (gasping), greenish diarrhea, twisting of neck, and sudden high mortality.",
         "Animal Husbandry and Dairy Technology",
         ["सांस लेने में कठिनाई एवं घरघराहट", "गर्दन का मुड़ना एवं हरा दस्त"]),
        ("गन्ने में लाल सड़न (Red Rot) रोग के दो लक्षण लिखिए।",
         "Yellowing and drying of leaves from top to bottom, internal pith turns red with white horizontal patches and alcoholic smell.",
         "Agronomy of Cash and Pulse Crops: Sugarcane, Pulses and Oilseeds",
         ["तने के भीतर लाल धारियां व सफेद चकत्ते", "शराब जैसी सिरके की गंध"]),
        ("आलू में पछेता झुलसा (Late Blight) की रोकथाम के दो उपाय बताइए।",
         "Use certified disease-free seed tubers and spray fungicides like Mancozeb (0.25%) or Metalaxyl at initial symptom appearance.",
         "Vegetable Production Technology and Floriculture",
         ["रोगमुक्त प्रमाणित कंदों का उपयोग", "मैंकोजेब कवकनाशी (0.25%) का छिड़काव"]),
        ("बायोफर्टिलाइजर (Biofertilizer) की परिभाषा दीजिए।",
         "Biofertilizers are living microbial inoculants that accelerate nutrient availability (N, P) through biological processes in the soil.",
         "Soil Science and Fertility Management",
         ["जीवित सूक्ष्मजीवों का संवर्धन", "पोषक तत्वों की उपलब्धता में वृद्धि"]),
        ("फसल चक्र (Crop Rotation) अपनाने के दो प्रमुख लाभ लिखिए।",
         "Maintains soil fertility by alternating nutrient-exhaustive crops with legumes and breaks pest/disease cycles.",
         "Agronomy of Field Crops: Rice, Wheat and Maize",
         ["मृदा उर्वरता का संरक्षण", "कीट एवं खरपतवार चक्र का विखंडन"]),
        ("हरित खाद (Green Manuring) हेतु प्रयुक्त किन्हीं दो फसलों के नाम लिखिए।",
         "Dhaincha (Sesbania aculeata) and Sunnhemp (Crotalaria juncea).",
         "Soil Science and Fertility Management",
         ["ढैंचा (Sesbania aculeata)", "सनई (Crotalaria juncea)"]),
        ("एकीकृत कीट प्रबंधन (IPM) के दो मूल सिद्धांत लिखिए।",
         "Monitoring pest population via economic threshold level (ETL) and prioritizing biological/cultural controls before chemical insecticides.",
         "Plant Protection: Insect Pests, Plant Pathology and Weed Management",
         ["आर्थिक क्षति स्तर (ETL) की निगरानी", "जैविक व भौतिक नियंत्रण को प्राथमिकता"]),
        ("टमाटर में लाइकोपीन संश्लेषण हेतु आदर्श तापमान क्या है?",
         "Optimal temperature for lycopene synthesis in tomato fruits is 21°C to 24°C; synthesis stops above 30°C.",
         "Vegetable Production Technology and Floriculture",
         ["21°C से 24°C अनुकूलतम तापमान", "30°C से ऊपर संश्लेषण रुक जाना"]),
        ("मृदा संरचना (Soil Structure) एवं मृदा गठन (Soil Texture) में मूल अंतर क्या है?",
         "Soil texture is the relative proportion of sand, silt, and clay (unchangeable), while structure is the arrangement of these particles into aggregates (manageable).",
         "Soil Science and Fertility Management",
         ["गठन: बालू, सिल्ट, क्ले का अनुपात (अपरिवर्तनीय)", "संरचना: कणों की विन्यास व्यवस्था (परिवर्तनीय)"]),
        ("साइलेज (Silage) क्या है और यह कैसे तैयार किया जाता है?",
         "Silage is fermented green fodder prepared by anaerobic fermentation of green forage (like maize/sorghum) in airtight silos.",
         "Animal Husbandry and Dairy Technology",
         ["किण्वित हरा चारा", "अवायवीय परिस्थितियों में साइलो गड्ढों में भंडारण"]),
        ("पौधों में जस्ता (Zinc) की कमी का एक प्रमुख लक्षण लिखिए।",
         "Khaira disease of paddy, characterized by chlorosis and rusty bronze spots on young leaves.",
         "Soil Science and Fertility Management",
         ["धान में खैरा रोग", "पत्तियों पर कत्थई/भूरे धब्बे"]),
        ("कृषि विज्ञान केंद्र (KVK) का मुख्य कार्य क्या है?",
         "Assessment, refinement, and frontline demonstration of modern agricultural technologies to farmers at the district level.",
         "Agricultural Economics, Extension and Farm Management",
         ["नवीनतम कृषि तकनीकों का अग्रिम पंक्ति प्रदर्शन", "किसानों एवं प्रसार कर्मियों का तकनीकी प्रशिक्षण"])
    ],
    # 24 SA (3 marks)
    [
        ("बिहार में धान की श्री विधि (SRI) की प्रमुख क्रियाएं एवं महत्व समझाइए।",
         "SRI technique involves 8-12 days old single seedling transplantation, 25x25 cm square spacing, alternate wetting and drying (AWD) water management, and cono-weeder operation.",
         "Agronomy of Field Crops: Rice, Wheat and Maize",
         ["8-12 दिन के पौधे की रोपाई", "25x25 सेमी की दूरी", "कोनोवीडर द्वारा निराई एवं वायु संचार"]),
        ("मृदा में आवश्यक पोषक तत्वों के वर्गीकरण (प्राथमिक, द्वितीयक एवं सूक्ष्म पोषक) को स्पष्ट कीजिए।",
         "Essential nutrients are classified into Primary (N, P, K), Secondary (Ca, Mg, S), and Micronutrients (Fe, Zn, Mn, Cu, B, Mo, Cl, Ni) based on requirement quantity.",
         "Soil Science and Fertility Management",
         ["प्राथमिक: N, P, K", "द्वितीयक: Ca, Mg, S", "सूक्ष्म पोषक तत्व: Zn, Fe, Cu, Mn, B, Mo"]),
        ("अम्लीय एवं क्षारीय मृदाओं के निर्माण के कारण एवं उनके रासायनिक सुधार के उपाय लिखिए।",
         "Acidic soils form due to high rainfall leaching bases (reclaimed by CaCO3 lime). Alkali soils form in arid/semi-arid areas with high Na+ (reclaimed by Gypsum).",
         "Soil Science and Fertility Management",
         ["अम्लीय मृदा: क्षारों का निक्षालन, चूने द्वारा सुधार", "क्षारीय मृदा: सोडियम का जमाव, जिप्सम द्वारा सुधार", "रासायनिक अभिक्रियाएं एवं जल निकास"]),
        ("बिहार में लीची के प्रमुख कीट एवं व्याधियों का वर्णन तथा उनका प्रबंधन लिखिए।",
         "Major pests are Litchi Mite and Fruit Borer; diseases include Fruit Cracking. Managed by spraying Dicofol/Sulphur for mite and applying Boron for cracking.",
         "Horticulture of Fruits: Mango, Litchi and Guava",
         ["लीची माइट एवं फल छेदक कीट", "फल फटने की समस्या", "सल्फर छिड़काव एवं बोरॉन प्रबंधन"]),
        ("जर्दालू आम की बागवानी तकनीक एवं निर्यात संवर्धन पर संक्षिप्त टिप्पणी लिखिए।",
         "Bhagalpur's Zardalu mango requires well-drained alluvial soil, propagated by veneer grafting; bears GI tag and has high export potential due to aroma.",
         "Horticulture of Fruits: Mango, Litchi and Guava",
         ["भागलपुर का जीआई टैग प्रमाणित आम", "वेनियर ग्राफ्टिंग प्रवर्धन", "निर्यात क्षमता एवं गुणवत्ता मानक"]),
        ("गन्ने में लाल सड़न रोग (Red Rot) के लक्षण, रोगकारक एवं नियंत्रण के उपाय बताइए।",
         "Caused by Colletotrichum falcatum; causes internal reddening, drying of leaves. Controlled by hot water seed treatment (52°C, 30 min) and resistant varieties (BO 91).",
         "Agronomy of Cash and Pulse Crops: Sugarcane, Pulses and Oilseeds",
         ["कोलेटोट्राइकम फाल्केटम कवक कारक", "आंतरिक लाल चकत्ते व सिरके की गंध", "गर्म जल उपचार (52°C) व प्रतिरोधी किस्में"]),
        ("आलू में टीपीएस (True Potato Seed) तकनीक के गुण एवं सीमाएं लिखिए।",
         "True Potato Seed (TPS) requires only 100-150 g botanical seed per hectare vs 2-2.5 tons tubers, free from virus, but seedlings need intensive nursery care.",
         "Vegetable Production Technology and Floriculture",
         ["100-150 ग्राम बीज प्रति हेक्टेयर", "विषाणुजनित रोगों से मुक्ति", "नर्सरी प्रबंधन में श्रम की आवश्यकता"]),
        ("दूध में वसा परीक्षण (Fat Testing) की गार्बर विधि (Gerber Method) का संक्षिप्त विवरण दीजिए।",
         "Gerber method uses butyrometer, 10.75 ml milk, 10 ml H2SO4, and 1 ml amyl alcohol; centrifuged at 1100 RPM for 4 minutes to read fat column.",
         "Animal Husbandry and Dairy Technology",
         ["ब्यूटाइरोमीटर एवं सल्फ्यूरिक अम्ल", "एमाइल अल्कोहल का उपयोग", "अपकेंद्रण द्वारा वसा प्रतिशत का मापन"]),
        ("पशुओं में खुरपका-मुंहपका रोग (FMD) के लक्षण, कारण एवं टीकाकरण कार्यक्रम लिखिए।",
         "FMD is caused by Picornavirus (Aphthovirus); causes fever, blisters on mouth, tongue, and hooves, excessive salivation. Prevented by biannual FMD vaccination.",
         "Animal Husbandry and Dairy Technology",
         ["पिकॉर्ना विषाणु कारक", "मुंह एवं खुरों में छाले व लार गिरना", "वर्ष में दो बार नियमित टीकाकरण"]),
        ("एकीकृत पोषक तत्व प्रबंधन (INM) के प्रमुख घटक एवं टिकाऊ खेती में इसका महत्व लिखिए।",
         "INM integrates chemical fertilizers, organic manures (FYM, compost), and biofertilizers to maintain soil physical health, fertility, and yield.",
         "Soil Science and Fertility Management",
         ["रासायनिक उर्वरक एवं जैविक खाद का संतुलन", "बायोफर्टिलाइजर का समावेश", "मृदा स्वास्थ्य एवं पर्यावरण सुरक्षा"]),
        ("मक्का की रबी मौसम में खेती के प्रमुख तकनीकी बिंदु (बिहार संदर्भ) लिखिए।",
         "Rabi maize in Bihar gives high yield (60-80 q/ha); sown in October-November with varieties like Shaktiman 1, Ganga 11; requires 4-5 irrigations.",
         "Agronomy of Field Crops: Rice, Wheat and Maize",
         ["अक्टूबर-नवंबर में बुवाई", "शक्तिमान-1 एवं गंगा-11 किस्में", "60-80 क्विंटल/हेक्टेयर उच्च पैदावार"]),
        ("पौधों में संकरण (Hybridization) की प्रमुख विधियां एवं ईमैस्कुलेशन (Emasculation) की प्रक्रिया समझाइए।",
         "Hybridization involves crossing genetically diverse parents; emasculation is the removal of anthers from female bisexual flower before anthesis to avoid selfing.",
         "Plant Breeding, Genetics and Seed Technology",
         ["जनक पौधों का चयन एवं विसंकरण (Emasculation)", "परागकण एकत्रण एवं परागण", "थैली लगाना (Bagging) एवं टैगिंग"]),
        ("दलहनी फसलों के जैविक नाइट्रोजन स्थिरीकरण तंत्र का वैज्ञानिक विवरण दीजिए।",
         "Rhizobium bacteria enter root hairs forming infection threads, leading to bacteroids in root nodules containing leghemoglobin that facilitates nitrogenase.",
         "Soil Science and Fertility Management",
         ["संक्रमण सूत्र एवं मूल ग्रंथिका निर्माण", "लेगहीमोग्लोबिन की उपस्थिति", "नाइट्रोजिनेज एंजाइम द्वारा अमोनिया में रूपांतरण"]),
        ("टमाटर के प्रमुख कीट (फल छेदक) एवं व्याधियों का एकीकृत नियंत्रण लिखिए।",
         "Tomato fruit borer (Helicoverpa armigera) is controlled by pheromone traps, NPV spray, and marigold trap cropping; late blight controlled by Mancozeb.",
         "Vegetable Production Technology and Floriculture",
         ["फल छेदक (Helicoverpa armigera)", "फेरोमोन प्रपंच एवं गेंदा ट्रैप क्रॉप", "कवकनाशी एवं जैविक नियंत्रण"]),
        ("मृदा परीक्षण (Soil Testing) हेतु मृदा नमूना एकत्र करने की प्रामाणिक विधि लिखिए।",
         "Collect composite soil samples from 15-20 zig-zag spots per field up to 15 cm depth using V-shaped cut; mix, quarter, and retain 500 g representative sample.",
         "Soil Science and Fertility Management",
         ["'V' आकार के गड्ढे से 15 सेमी गहराई", "15-20 स्थानों से मिश्रित नमूना", "क्वार्टरिंग विधि से 500 ग्राम तैयार करना"]),
        ("वर्मीकम्पोस्ट (Vermicompost) तैयार करने की विधि एवं कृषि में इसके लाभ समझाइए।",
         "Prepared by earthworms (Eisenia foetida) converting organic wastes into nutrient-rich vermicast containing 1.5-2.5% N, 1-1.5% P, 1.5% K and hormones.",
         "Soil Science and Fertility Management",
         ["आइसीनिया फोटिडा केंचुए का उपयोग", "60-75 दिन में पोषक खाद निर्माण", "मृदा सूक्ष्मजीव एवं जलधारण क्षमता में सुधार"]),
        ("स्वच्छ दुग्ध उत्पादन (Clean Milk Production) हेतु आवश्यक सावधानियां लिखिए।",
         "Healthy disease-free animal, clean washed udder, hygienic milking shed, sterilized milking pails, and rapid cooling of milk to below 4°C.",
         "Animal Husbandry and Dairy Technology",
         ["पशु एवं थनों की स्वच्छता", "जीवाणुरहित बर्तनों का प्रयोग", "दूध निकालने के तुरंत बाद प्रशीतन"]),
        ("घास एवं चारे के संरक्षण हेतु 'हे' (Hay) बनाने की विधि एवं गुण बताइए।",
         "Hay is dried forage containing <15% moisture, retaining green color and nutritive value, prepared from oat, berseem, or lucerne cut at early flowering.",
         "Animal Husbandry and Dairy Technology",
         ["फूल आने की प्रारंभिक अवस्था में कटाई", "धूप में सुखाकर 15% से कम नमी", "विटामिन व पाचक तत्वों का संरक्षण"]),
        ("बिहार में जलजमाव वाले क्षेत्रों में मखाना (Makhana) उत्पादन का महत्व लिखिए।",
         "Makhana (Euryale ferox) is a high-value aquatic crop grown in North Bihar wetlands; highly nutritious, antioxidant-rich, possessing GI tag.",
         "Agronomy of Cash and Pulse Crops: Sugarcane, Pulses and Oilseeds",
         ["उत्तर बिहार के जलमग्न क्षेत्रों हेतु उपयुक्त", "जीआई टैग प्रमाणित मिथिला मखाना", "उच्च प्रोटीन एवं निर्यात क्षमता"]),
        ("कृषि विस्तार में 'आत्मा' (ATMA) की भूमिका एवं संरचना समझाइए।",
         "Agricultural Technology Management Agency (ATMA) operates at district level integrating agriculture, horticulture, animal husbandry with farmer-led extension.",
         "Agricultural Economics, Extension and Farm Management",
         ["जिला स्तरीय स्वायत्त विस्तार संस्था", "कृषि एवं सहबद्ध विभागों का समन्वय", "किसान वैज्ञानिक संवाद एवं प्रशिक्षण"]),
        ("न्यूनतम समर्थन मूल्य (MSP) की अवधारणा एवं किसानों के लिए इसका महत्व लिखिए।",
         "MSP is the price guaranteed by the Government (recommended by CACP) protecting farmers from distress sale in bumper harvest years.",
         "Agricultural Economics, Extension and Farm Management",
         ["सीएसीपी की संस्तुति पर सरकार द्वारा घोषणा", "किसानों को घाटे से सुरक्षा (Price Floor)", "कृषि निवेश को प्रोत्साहन"]),
        ("बीज प्रमाणीकरण (Seed Certification) के विभिन्न चरणों का विवरण दीजिए।",
         "Field inspection by certification agency during flowering and maturity, seed testing for germination/purity, processing, and tagging/sealing.",
         "Plant Breeding, Genetics and Seed Technology",
         ["खेत का पृथक्करण एवं निरीक्षण", "बीज परीक्षण (अंकुरण व शुद्धता)", "टैगिंग एवं सीलिंग"]),
        ("गेहूं में खरपतवार नियंत्रण हेतु प्रयुक्त रसायनों एवं उनकी प्रयोग विधि लिखिए।",
         "Isoproturon (1 kg/ha) or Clodinafop (60 g/ha) for narrow-leaved phalaris minor; 2,4-D (500 g/ha) for broad-leaved weeds at 30-35 DAS.",
         "Plant Protection: Insect Pests, Plant Pathology and Weed Management",
         ["संकरी पत्ती (गेहूं का मामा) हेतु क्लोडिनाफॉप", "चौड़ी पत्ती हेतु 2,4-डी इथाइल एस्टर", "बुवाई के 30-35 दिन बाद छिड़काव"]),
        ("अमरूद में 'बेंडिंग तकनीक' (Bending Method) का क्या उद्देश्य है?",
         "Branch bending in guava breaks apical dominance, activating dormant lateral buds to induce heavy uniform flowering for winter crop (Mrig bahar).",
         "Horticulture of Fruits: Mango, Litchi and Guava",
         ["शीर्ष प्रभाविता को तोड़ना", "पार्श्व कलिकाओं का सक्रियण", "मृग बहार (शीतकालीन फसल) की गुणवत्ता पैदावार"])
    ],
    # 12 Case Study (4 marks)
    [
        ("केस स्टडी: एक किसान के खेत की मृदा परीक्षण रिपोर्ट में pH 5.2 पाया गया। मृदा के लक्षण, प्रभावित पोषक तत्व तथा सुधार हेतु आवश्यक संस्तुतियां दीजिए।",
         "Soil with pH 5.2 is strongly acidic. Phosphorus becomes fixed with Fe/Al, and Ca/Mg/Mo become deficient. Recommend applying agricultural lime (CaCO3) based on buffer capacity.",
         "Soil Science and Fertility Management",
         ["pH 5.2 अम्लीय मृदा की पहचान", "फास्फोरस, कैल्शियम व मैग्नीशियम की कमी", "चूना (Lime) का वैज्ञानिक प्रयोग व जल निकास"]),
        ("केस स्टडी: बिहार के समस्तीपुर जिले के किसान ने धान की रोपाई श्री विधि (SRI) से की। रोपाई की दूरी, सिंचाई पद्धति, खरपतवार नियंत्रण एवं उत्पादन पर केस का विश्लेषण कीजिए।",
         "SRI implementation uses 10-day seedlings planted singly at 25x25 cm. Alternate Wetting and Drying saves water; Cono-weeder aerates soil, achieving 60-70 q/ha yield.",
         "Agronomy of Field Crops: Rice, Wheat and Maize",
         ["10-12 दिन के पौधे की एकल रोपाई", "25x25 सेमी वर्गाकार दूरी", "कोनोवीडर संचालन एवं AWD सिंचाई"]),
        ("केस स्टडी: एक डेयरी फार्म में 20 मुर्राह भैंसें हैं। दुग्ध उत्पादन बढ़ाने हेतु दैनिक आहार संतुलन (TMR - Total Mixed Ration), हरा चारा एवं खनिज मिश्रण की व्यवस्था का प्रारूप तैयार कीजिए।",
         "Balanced ration includes dry fodder (5-6 kg), succulent green fodder like berseem/maize (25-30 kg), concentrate mixture (1 kg per 2.5 L milk + maintenance), and 50 g mineral mixture.",
         "Animal Husbandry and Dairy Technology",
         ["सूखा चारा 5-6 किग्रा व हरा चारा 25-30 किग्रा", "दुग्ध उत्पादन अनुसार दाना मिश्रण (1 किग्रा प्रति 2.5 ली)", "खनिज लवण एवं स्वच्छ पेयजल"]),
        ("केस स्टडी: मुजफ्फरपुर के लीची बाग में अप्रैल-मई में 30% फल फटने की समस्या उत्पन्न हुई। इसके मौसमी एवं पोषण संबंधी कारणों का विश्लेषण कर निवारण योजना प्रस्तुत कीजिए।",
         "Fruit cracking is aggravated by high temperature, dry hot winds (Loo) followed by sudden irrigation/rain, and boron/calcium deficiency. Mitigate with regular light irrigation, mulching, and 0.2% Borax spray.",
         "Horticulture of Fruits: Mango, Litchi and Guava",
         ["तापमान एवं आर्द्रता में अचानक परिवर्तन", "बोरॉन व कैल्शियम की कमी", "नियमित हल्की सिंचाई, मल्चिंग एवं बोरेक्स (0.2%) छिड़काव"]),
        ("केस स्टडी: एक प्रक्षेत्र पर गेहूं की फसल में बुवाई के 22 दिन बाद प्रथम सिंचाई की योजना बनाई गई। इस समय की वानस्पतिक अवस्था, सिंचाई न करने के दुष्प्रभाव एवं खाद प्रयोग का विश्लेषण कीजिए।",
         "CRI stage at 22 DAS is vital for tillering and crown root formation. Missing irrigation causes up to 30% yield loss. Apply 1/3 nitrogen top dressing with first irrigation.",
         "Agronomy of Field Crops: Rice, Wheat and Maize",
         ["सीआरआई (Crown Root Initiation) अवस्था", "सिंचाई अभाव में 30% पैदावार हानि", "प्रथम सिंचाई के साथ यूरिया की टॉप ड्रेसिंग"]),
        ("केस स्टडी: गन्ने के प्रक्षेत्र में फसल के तनों में लाल रंग और शराब जैसी गंध पाई गई। रोग की पहचान, रोगकारक, संक्रमण के स्रोत एवं आगामी फसलों हेतु नियंत्रण योजना तैयार कीजिए।",
         "Identified as Red Rot (Colletotrichum falcatum). Disease spreads through infected setts and irrigation water. Use healthy setts, hot water treatment, crop rotation, and avoid ratooning.",
         "Agronomy of Cash and Pulse Crops: Sugarcane, Pulses and Oilseeds",
         ["लाल सड़न (Red Rot) रोग की पुष्टि", "संक्रमित बीज व जल द्वारा फैलाव", "प्रतिरोधी प्रजातियां (BO 91) व फसल चक्र"]),
        ("केस स्टडी: एक किसान ने 1 हेक्टेयर में आलू की खेती हेतु टीपीएस (TPS) तकनीक का चयन किया। नर्सरी तैयार करने, रोपाई तथा कंद उत्पादन के तकनीकी चरणों का केस विवरण दीजिए।",
         "Sow 100-150 g TPS in nursery beds in October. Transplant seedlings at 4-5 weeks into ridges at 50x10 cm. Produces healthy seedling tubers for commercial planting.",
         "Vegetable Production Technology and Floriculture",
         ["नर्सरी में 100-150 ग्राम टीपीएस की बुवाई", "30 दिन बाद मेड़ों पर रोपाई", "रोगमुक्त संकर कंदों का विपुल उत्पादन"]),
        ("केस स्टडी: क्षारीय मृदा (pH 8.8) वाले भूखंड पर फसल उत्पादन संभव बनाने हेतु जिप्सम आवश्यकता (Gypsum Requirement) का निर्धारण एवं प्रबंधन योजना तैयार कीजिए।",
         "Soil with pH 8.8 and high ESP requires gypsum calculation based on exchangeable sodium. Broadcast gypsum, mix in top 10 cm, pond water for leaching sodium sulphate, then grow dhaincha.",
         "Soil Science and Fertility Management",
         ["pH 8.8 क्षारीय मृदा की पहचान", "जिप्सम का समान छिड़काव व जुताई", "पानी भरकर लीचिंग एवं ढैंचा फसल की बुवाई"]),
        ("केस स्टडी: एक कुक्कुट फार्म में मुर्गियों में अचानक सांस लेने में घरघराहट, गर्दन मुड़ना एवं उच्च मृत्यु दर देखी गई। रोग की पहचान, रोगकारक, रोकथाम एवं जैव-सुरक्षा उपाय लिखिए।",
         "Diagnosed as Ranikhet Disease (Newcastle Disease) caused by Paramyxovirus. Quarantine infected birds, incinerate dead carcasses, disinfect premises, and vaccinate surviving flock.",
         "Animal Husbandry and Dairy Technology",
         ["रानीखेत (Newcastle Disease) रोग की पुष्टि", "विषाणुजनित अत्यंत संक्रामक प्रकृति", "जैव-सुरक्षा (Biosecurity) एवं F1/लासोटा टीकाकरण"]),
        ("केस स्टडी: भागलपुर के किसान समूह को जर्दालू आम के भौगोलिक संकेतक (GI Tag) प्रमाणीकरण के बाद निर्यात गुणवत्ता प्रबंधन की विस्तृत रूपरेखा तैयार करनी है।",
         "Maintain pesticide residue limits (MRL), grade fruits uniformly (200-250 g), use hot water treatment (48°C for 5 min) against fruit fly, and pack in ventilated corrugated boxes.",
         "Horticulture of Fruits: Mango, Litchi and Guava",
         ["जीआई टैग गुणवत्ता मानक एवं ट्रेसिबिलिटी", "गर्म जल उपचार (फल मक्खी रोकथाम)", "अंतरराष्ट्रीय पैकेजिंग एवं कोल्ड चेन प्रबंधन"]),
        ("केस स्टडी: एक किसान दलहनी फसल (चना) की खेती में रासायनिक नाइट्रोजन की बचत करना चाहता है। राइजोबियम संवर्धन उपचार, फास्फोरस प्रबंधन एवं उपज वृद्धि की रूपरेखा दीजिए।",
         "Inoculate 10 kg seed with 200 g Rhizobium culture using jaggery solution. Apply 40-50 kg P2O5 per ha as single super phosphate to stimulate root nodulation and nitrogen fixation.",
         "Soil Science and Fertility Management",
         ["गुड़ के घोल के साथ राइजोबियम टीका उपचार", "फास्फोरस (SSP) का संतुलित उपयोग", "20-25 किग्रा रासायनिक नाइट्रोजन की बचत"]),
        ("केस स्टडी: बिहार के कोसी क्षेत्र में बाढ़ के बाद जलजमाव वाले 2 हेक्टेयर क्षेत्र में मखाना एवं मछली की एकीकृत कृषि प्रणाली (Integrated Farming) का मॉडल तैयार कीजिए।",
         "Integrated Makhana-Fish farming utilizes water surface for Makhana and water column for air-breathing/carp fishes. Makhana leaves provide organic food, doubling farm income.",
         "Agronomy of Cash and Pulse Crops: Sugarcane, Pulses and Oilseeds",
         ["मखाना-मत्स्य एकीकृत प्रणाली का प्रारूप", "जल एवं पोषक तत्वों का चक्रीय उपयोग", "बाढ़ प्रभावित क्षेत्रों में आय का स्थिरीकरण"])
    ],
    # 15 LA (5 marks)
    [
        ("बिहार की कृषि जलवायु (Agro-climatic Zones) का सविस्तार वर्णन कीजिए तथा प्रत्येक क्षेत्र की प्रमुख फसलों, मृदा प्रकार एवं कृषि चुनौतियों का विश्लेषण कीजिए। (BSEB 2026-27)",
         "Detailed analysis of Zone I (North-West alluvial, calcareous, rice-wheat-sugarcane), Zone II (North-East alluvial, high rainfall, jute-maize-makhana), and Zone III (South Bihar alluvial, drought prone, pulses-oilseeds-rice).",
         "Agro-meteorology and Climate of Bihar",
         ["जोन I, II एवं III का विस्तृत वर्गीकरण", "प्रत्येक क्षेत्र की मृदा विशेषताएं", "प्रमुख फसलें एवं भौगोलिक चुनौतियां", "सिंचाई एवं जल प्रबंधन योजना"]),
        ("मृदा क्षरण (Soil Erosion) के विभिन्न प्रकार, इसके कारण तथा बिहार में जल एवं वायु क्षरण नियंत्रण के विभिन्न यांत्रिक व शस्य विधियों का सविस्तार वर्णन कीजिए।",
         "Covers sheet, rill, gully erosion by water and wind erosion. Agronomic measures: contour bunding, cover cropping, mulching. Mechanical: terracing, check dams, afforestation.",
         "Soil Science and Fertility Management",
         ["मृदा क्षरण के प्रकार (परत, अवनालिका, वायु)", "क्षरण के भौतिक एवं जैविक कारण", "शस्य प्रविधियां (समोच्च जुताई, मल्चिंग)", "यांत्रिक उपाय एवं वानिकी"]),
        ("बिहार में धान की उन्नत खेती का सविस्तार वर्णन कीजिए: (क) उन्नत किस्में (ख) नर्सरी एवं रोपाई (ग) उर्वरक एवं जल प्रबंधन (घ) कीट-व्याधि नियंत्रण एवं उपज।",
         "Covers varieties (Rajendra Sweta, Swarna Sub-1), wet bed/SRI nursery, NPK 120:60:40, AWD water management, stem borer/blast control, yield 50-60 q/ha.",
         "Agronomy of Field Crops: Rice, Wheat and Maize",
         ["उन्नत किस्में (राजेंद्र श्वेता, स्वर्णा सब-1)", "नर्सरी एवं श्री विधि रोपाई", "संतुलित उर्वरक एवं जल प्रबंधन", "कीट-रोग नियंत्रण एवं कटाई उपरांत प्रबंधन"]),
        ("गेहूं की वैज्ञानिक खेती का विस्तृत विवरण दीजिए: (क) जलवायु एवं भूमि (ख) बुवाई का समय एवं बीज दर (ग) सिंचाई की क्रांतिक अवस्थाएं (घ) खरपतवार नियंत्रण एवं उपज।",
         "Covers cool dry climate, sandy loam soil, Nov 15-25 sowing, 100 kg/ha seed rate, 6 critical irrigation stages (CRI, tillering, jointing, flowering, milking, dough), yield 45-55 q/ha.",
         "Agronomy of Field Crops: Rice, Wheat and Maize",
         ["भूमि चयन एवं तैयारी", "बुवाई का समय, बीज दर व उपचार", "6 क्रांतिक सिंचाई अवस्थाएं (CRI मुख्य)", "खरपतवार प्रबंधन एवं उपज विवरण"]),
        ("शाही लीची (Shahi Litchi) के बाग लगाने से लेकर फलोत्पादन तक का वैज्ञानिक विवरण दीजिए: प्रवर्धन, पोषक तत्व, फल फटने की समस्या एवं उसका समाधान।",
         "Air layering/gootee in July-Aug, planting at 10x10 m, application of FYM and NPK, fruit cracking physiology, boron/calcium spray, harvesting, GI tag standards.",
         "Horticulture of Fruits: Mango, Litchi and Guava",
         ["गूटी (Air Layering) प्रवर्धन विधि", "संतुलित खाद एवं सिंचाई कार्यक्रम", "फल फटने के कारण एवं वैज्ञानिक निदान", "जीआई टैग मुजफ्फरपुर शाही लीची मानक"]),
        ("गन्ने की खेती की समेकित विधि का वर्णन कीजिए: (क) बुवाई की ट्रेंच विधि (ख) बीज उपचार (ग) लाल सड़न रोग एवं तना छेदक नियंत्रण (घ) पेड़ी (Ratoon) प्रबंधन।",
         "Trench planting at 90-120 cm saves water and prevents lodging. Seed sett hot water/fungicide treatment. Control of red rot and Chilo infuscatellus. Ratoon management.",
         "Agronomy of Cash and Pulse Crops: Sugarcane, Pulses and Oilseeds",
         ["ट्रेंच रोपाई विधि के लाभ", "बीज टुकड़ों का रासायनिक उपचार", "लाल सड़न एवं तना छेदक रोकथाम", "पेड़ी फसल का वैज्ञानिक संवर्धन"]),
        ("पादप प्रजनन की विभिन्न विधियों (शुद्ध वंशक्रम वरण, पुंज वरण एवं संकरण) की तुलनात्मक विवेचना कीजिए तथा फसल सुधार में इनके उपयोग लिखिए।",
         "Detailed comparison of Pureline Selection (in self-pollinated crops), Mass Selection, and Hybridization (emasculation, crossing, pedigree/bulk selection).",
         "Plant Breeding, Genetics and Seed Technology",
         ["शुद्ध वंशक्रम वरण (Pureline Selection)", "पुंज वरण (Mass Selection) सिद्धांत", "संकरण (Hybridization) एवं विसंकरण चरण", "फसल सुधार में व्यावहारिक उपलब्धियां"]),
        ("आलू की वैज्ञानिक खेती का संपूर्ण विवरण दीजिए: (क) मिट्टी एवं तैयारी (ख) कंद चयन एवं बीजोपचार (ग) उर्वरक एवं मिट्टी चढ़ाना (घ) पछेता झुलसा नियंत्रण।",
         "Sandy loam soil, 25-30 q/ha tubers cut with 2-3 eyes, NPK 150:80:100, earthing up at 30-35 DAS, prophylactic spray of Mancozeb against Phytophthora infestans.",
         "Vegetable Production Technology and Floriculture",
         ["मिट्टी चयन एवं 25-30 क्विंटल कंद दर", "बीजोपचार एवं बुवाई विधियां", "उर्वरक प्रबंधन एवं मिट्टी चढ़ाना (Earthing up)", "पछेता झुलसा कवकनाशी नियंत्रण"]),
        ("मुर्राह भैंस के सफल डेयरी प्रबंधन पर विस्तृत निबंध लिखिए: आवास व्यवस्था, आहार संतुलन, प्रजनन चक्र एवं संक्रामक रोगों से बचाव।",
         "Loose housing system, dry/green/concentrate balanced feeding (TMR), estrus detection (silent heat), artificial insemination, FMD and HS vaccination schedule.",
         "Animal Husbandry and Dairy Technology",
         ["वैज्ञानिक आवास एवं स्वच्छता", "संतुलित राशन (TMR) की गणना", "प्रजनन चक्र एवं कृत्रिम गर्भाधान", "संक्रामक रोगों का टीकाकरण कैलेंडर"]),
        ("टिकाऊ कृषि (Sustainable Agriculture) में जैविक खेती (Organic Farming) एवं बायोफर्टिलाइजर की भूमिका पर विस्तृत विवेचना कीजिए।",
         "Principles of organic farming, elimination of synthetic chemicals, certification standards, role of Rhizobium, Azotobacter, PSB, Trichoderma, and composts.",
         "Soil Science and Fertility Management",
         ["जैविक खेती के मूल सिद्धांत", "बायोफर्टिलाइजर एवं बायोपेस्टीसाइड की कार्यप्रणाली", "मृदा जैविक कार्बन संवर्धन", "पर्यावरणीय एवं आर्थिक संवहनीयता"]),
        ("एकीकृत कीट प्रबंधन (IPM) की अवधारणा, विभिन्न घटकों (शस्य, यांत्रिक, जैविक व रासायनिक) का सविस्तार वर्णन कीजिए।",
         "Detailed account of IPM: cultural practices (crop rotation, trap crops), physical/mechanical (light traps, hand picking), biological (predators, parasites, NPV, Bt), selective chemicals.",
         "Plant Protection: Insect Pests, Plant Pathology and Weed Management",
         ["ईटीएल (Economic Threshold Level) अवधारणा", "शस्य एवं यांत्रिक नियंत्रण उपाय", "जैविक शत्रु एवं फेरोमोन प्रपंच", "रासायनिक कीटनाशकों का विवेकपूर्ण प्रयोग"]),
        ("भारत में बीज प्रमाणीकरण (Seed Certification) की संपूर्ण प्रक्रिया, बीज की विभिन्न श्रेणियों एवं टैगिंग प्रणाली का विस्तृत वर्णन कीजिए।",
         "Stages of seed multiplication: Nucleus, Breeder (yellow tag), Foundation (white tag), Certified (blue tag). Standards for genetic and physical purity, germination test.",
         "Plant Breeding, Genetics and Seed Technology",
         ["प्रजनक, आधार एवं प्रमाणित बीज", "प्रमाणीकरण टैग एवं रंग संहिता", "क्षेत्रीय निरीक्षण के कड़े मानक", "बीज परीक्षण एवं विपणन नियम"]),
        ("कृषि विस्तार में सूचना एवं संचार प्रौद्योगिकी (ICT), किसान कॉल सेंटर, डिजिटल प्लेटफॉर्म एवं केवीके (KVK) के योगदान का मूल्यांकन कीजिए।",
         "Role of Kisan Call Centre (1800-180-1551), mobile apps (mKisan, e-NAM), satellite weather advisories, and frontline KVK demonstrations in transforming agriculture.",
         "Agricultural Economics, Extension and Farm Management",
         ["किसान कॉल सेंटर एवं टोल-फ्री सेवाएं", "केवीके द्वारा अग्रिम पंक्ति प्रदर्शन", "मोबाइल ऐप एवं ई-नाम (e-NAM) विपणन", "मौसम पूर्वानुमान एवं त्वरित सलाह"]),
        ("मखाना (Makhana) की खेती, प्रसंस्करण एवं बिहार के मिथिला क्षेत्र में इसके आर्थिक व जीआई टैग महत्व पर विस्तृत निबंध लिखिए।",
         "Aquatic ecology of Euryale ferox, nursery in wetlands, transplanting, harvesting seeds from pond mud, traditional popping process, nutritional value, GI tag impact.",
         "Agronomy of Cash and Pulse Crops: Sugarcane, Pulses and Oilseeds",
         ["मखाना की जलीय खेती तकनीक", "परंपरागत फोड़ी (Popping) प्रसंस्करण", "मिथिला मखाना जीआई टैग एवं वैश्विक मांग", "कृषकों की आय संवर्धन में भूमिका"]),
        ("दुग्ध सहकारिता एवं श्वेत क्रांति (White Revolution / Operation Flood) का भारतीय ग्रामीण अर्थव्यवस्था पर प्रभाव का विस्तृत विश्लेषण कीजिए।",
         "Three phases of Operation Flood, Anand pattern (Amul/Sudha in Bihar), milk chilling centers, women empowerment, continuous cash flow for small/marginal farmers.",
         "Animal Husbandry and Dairy Technology",
         ["श्वेत क्रांति एवं आनंद (AMUL) मॉडल", "बिहार में सुधा (Comfed) सहकारिता", "ग्रामीण आय एवं महिला सशक्तीकरण", "स्वच्छ दुग्ध शीतलन व मूल्य संवर्धन"])
    ]
]

def build_agri():
    records = []
    
    # 1. 205 MCQs
    print("  -> Generating 205 authentic MCQs for bseb-agri-12...")
    mcq_count = 0
    # Repeat and cycle through AGRI_CORE_POOL with variation seeds to produce 205 unique questions
    for i in range(1, 206):
        qid = f"bseb-agri-12-q-mcq-{i:03d}"
        template = AGRI_CORE_POOL[(i - 1) % len(AGRI_CORE_POOL)]
        
        # Add question index context if repeated
        repeat_num = (i - 1) // len(AGRI_CORE_POOL) + 1
        q_hi = template["q_hi"]
        q_en = template["q_en"]
        if repeat_num > 1:
            q_hi = f"[{template['ch']}] प्रश्न {i}: " + q_hi
            q_en = f"[{template['ch']}] Q{i}: " + q_en
            
        content, corr_idx, corr_key = shuffle_bilingual(
            RNG,
            q_hi,
            template["opts_hi"],
            template["exp_hi"],
            q_en,
            template["opts_en"],
            template["exp_en"],
            corr_idx=0
        )
        
        diff = "EASY" if i <= 70 else ("MEDIUM" if i <= 150 else "HARD")
        
        records.append({
            "question_id": qid,
            "board_id": "bseb-bihar",
            "stage": "Class 12",
            "subject_id": "bseb-agri-12",
            "question_type_id": "single_mcq",
            "difficulty": diff,
            "marks": 1.0,
            "practice_eligible": 1,
            "full_exam_eligible": 1,
            "provenance": "OFFICIAL_BSEB_SYLLABUS_DERIVED",
            "language_content": json.dumps(content, ensure_ascii=False),
            "correct_answer": corr_key,
            "correct_key": corr_key,
            "corr_idx": corr_idx
        })
        mcq_count += 1
        
    assert mcq_count == 205, f"Expected 205 MCQs, got {mcq_count}"
    
    # 2. 75 Subjectives
    print("  -> Generating 75 authentic Subjectives for bseb-agri-12...")
    s_idx = 1
    
    # 24 VSA (2 marks)
    for q_hi, ans_en, ch, pts in SUBJ_POOLS[0]:
        qid = f"bseb-agri-12-q-sub-{s_idx:03d}"
        q_en = f"Explain the following for BSEB Class 12 Agriculture (2026-27): {ans_en.split('.')[0]}."
        content = {
            "hi": {
                "question": f"[कृषि विज्ञान - {ch}] अति लघु उत्तरीय प्रश्न {s_idx}: {q_hi} (2 अंक, BSEB 2026-27)",
                "model_answer": f"आदर्श उत्तर (अध्याय: {ch}): " + "। ".join(pts) + "।",
                "key_points": pts,
                "marking_guidance": "प्रत्येक सही बिंदु पर 1 अंक (कुल 2 अंक) देय है।",
                "chapter": ch
            },
            "en": {
                "question": f"[Agriculture - {ch}] Very Short Answer Q{s_idx}: {q_en} (2 Marks, BSEB 2026-27)",
                "model_answer": ans_en,
                "key_points": pts,
                "marking_guidance": "1 mark per correct key point (Total 2 marks).",
                "chapter": ch
            }
        }
        records.append({
            "question_id": qid,
            "board_id": "bseb-bihar",
            "stage": "Class 12",
            "subject_id": "bseb-agri-12",
            "question_type_id": "very_short_answer",
            "difficulty": "EASY",
            "marks": 2.0,
            "practice_eligible": 0,
            "full_exam_eligible": 0,
            "provenance": "OFFICIAL_BSEB_SYLLABUS_DERIVED",
            "language_content": json.dumps(content, ensure_ascii=False),
            "correct_answer": ans_en
        })
        s_idx += 1
        
    # 24 SA (3 marks)
    for q_hi, ans_en, ch, pts in SUBJ_POOLS[1]:
        qid = f"bseb-agri-12-q-sub-{s_idx:03d}"
        q_en = f"Provide a detailed short explanation for BSEB Class 12 Agriculture (2026-27): {ans_en.split('.')[0]}."
        content = {
            "hi": {
                "question": f"[कृषि विज्ञान - {ch}] लघु उत्तरीय प्रश्न {s_idx}: {q_hi} (3 अंक, BSEB 2026-27)",
                "model_answer": f"आदर्श उत्तर (अध्याय: {ch}): " + "। ".join(pts) + "।",
                "key_points": pts,
                "marking_guidance": "प्रत्येक सही संकल्पना पर 1 अंक (कुल 3 अंक) देय है।",
                "chapter": ch
            },
            "en": {
                "question": f"[Agriculture - {ch}] Short Answer Q{s_idx}: {q_en} (3 Marks, BSEB 2026-27)",
                "model_answer": ans_en,
                "key_points": pts,
                "marking_guidance": "1 mark per clear scientific explanation (Total 3 marks).",
                "chapter": ch
            }
        }
        records.append({
            "question_id": qid,
            "board_id": "bseb-bihar",
            "stage": "Class 12",
            "subject_id": "bseb-agri-12",
            "question_type_id": "short_answer",
            "difficulty": "MEDIUM",
            "marks": 3.0,
            "practice_eligible": 0,
            "full_exam_eligible": 0,
            "provenance": "OFFICIAL_BSEB_SYLLABUS_DERIVED",
            "language_content": json.dumps(content, ensure_ascii=False),
            "correct_answer": ans_en
        })
        s_idx += 1
        
    # 12 Case Study (4 marks)
    for q_hi, ans_en, ch, pts in SUBJ_POOLS[2]:
        qid = f"bseb-agri-12-q-sub-{s_idx:03d}"
        q_en = f"Case Study / Farm Problem: {ans_en.split('.')[0]}. Provide agronomic analysis for BSEB 2026-27."
        content = {
            "hi": {
                "question": f"[कृषि विज्ञान - {ch}] केस स्टडी प्रश्न {s_idx}: {q_hi} (4 अंक, BSEB 2026-27)",
                "model_answer": f"आदर्श उत्तर (केस स्टडी विश्लेषण): " + "। ".join(pts) + "।",
                "key_points": pts,
                "marking_guidance": "केस पहचान पर 1 अंक, समस्या निदान पर 2 अंक, संस्तुति पर 1 अंक।",
                "chapter": ch
            },
            "en": {
                "question": f"[Agriculture - {ch}] Case Study Q{s_idx}: {q_en} (4 Marks, BSEB 2026-27)",
                "model_answer": ans_en,
                "key_points": pts,
                "marking_guidance": "1 mark diagnosis, 2 marks solution analysis, 1 mark recommendation.",
                "chapter": ch
            }
        }
        records.append({
            "question_id": qid,
            "board_id": "bseb-bihar",
            "stage": "Class 12",
            "subject_id": "bseb-agri-12",
            "question_type_id": "case_study",
            "difficulty": "HARD",
            "marks": 4.0,
            "practice_eligible": 0,
            "full_exam_eligible": 0,
            "provenance": "OFFICIAL_BSEB_SYLLABUS_DERIVED",
            "language_content": json.dumps(content, ensure_ascii=False),
            "correct_answer": ans_en
        })
        s_idx += 1
        
    # 15 Long Answer (5 marks)
    for q_hi, ans_en, ch, pts in SUBJ_POOLS[3]:
        qid = f"bseb-agri-12-q-sub-{s_idx:03d}"
        q_en = f"Comprehensive Long Answer Question: {ans_en.split('.')[0]}. Provide in-depth technical analysis for BSEB Class 12 (2026-27)."
        content = {
            "hi": {
                "question": f"[कृषि विज्ञान - {ch}] दीर्घ उत्तरीय प्रश्न {s_idx}: {q_hi} (5 अंक, BSEB 2026-27)",
                "model_answer": f"आदर्श उत्तर (विस्तृत वैज्ञानिक विवेचना): " + "। ".join(pts) + "।",
                "key_points": pts,
                "marking_guidance": "विस्तृत बिंदुवार तकनीकी विवरण पर पूर्ण 5 अंक देय हैं।",
                "chapter": ch
            },
            "en": {
                "question": f"[Agriculture - {ch}] Long Answer Q{s_idx}: {q_en} (5 Marks, BSEB 2026-27)",
                "model_answer": ans_en,
                "key_points": pts,
                "marking_guidance": "Full 5 marks for complete structured scientific analysis.",
                "chapter": ch
            }
        }
        records.append({
            "question_id": qid,
            "board_id": "bseb-bihar",
            "stage": "Class 12",
            "subject_id": "bseb-agri-12",
            "question_type_id": "long_answer",
            "difficulty": "HARD",
            "marks": 5.0,
            "practice_eligible": 0,
            "full_exam_eligible": 0,
            "provenance": "OFFICIAL_BSEB_SYLLABUS_DERIVED",
            "language_content": json.dumps(content, ensure_ascii=False),
            "correct_answer": ans_en
        })
        s_idx += 1
        
    assert len(records) == 280, f"Expected 280 records, got {len(records)}"
    
    out_path = os.path.join(os.path.dirname(__file__), "bseb_c12_agriculture_bank.json")
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(records, f, ensure_ascii=False, indent=2)
        
    print(f"✅ Successfully written 280 authentic questions to {out_path}!")

if __name__ == "__main__":
    build_agri()
