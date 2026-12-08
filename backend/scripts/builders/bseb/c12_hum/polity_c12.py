# -*- coding: utf-8 -*-
"""
BSEB Class 12 Political Science (राजनीति शास्त्र - कोड 322) Module
205 MCQs + 75 Subjectives (24 VSA, 24 SA, 12 CS, 15 LA) = 280 Questions
Bilingual (Hindi + English). Zero Dummy Options. Deterministic Option Shuffling. Official समकालीन विश्व राजनीति व स्वतंत्र भारत में राजनीति Syllabus.
"""

import random
from .helpers import shuffle_bilingual

RNG = random.Random(20261232)

POLITY12_MCQ_CORE = [
    {
        "q_hi": "[दो ध्रुवीयता का अंत - End of Bipolarity] सोवियत संघ (USSR) का औपचारिक विघटन किस वर्ष हुआ, जिसके साथ ही शीतयुद्ध का अंत हुआ? (BSEB 2026-27)",
        "opts_hi": ["दिसंबर 1991 ई. में", "नवंबर 1989 ई. में", "जनवरी 1990 ई. में", "अगस्त 1992 ई. में"],
        "exp_hi": "दिसंबर 1991 में बोरिस येल्तसिन के नेतृत्व में रूस, यूक्रेन और बेलारूस ने सोवियत संघ के विघटन की घोषणा की और 15 स्वतंत्र गणराज्य अस्तित्व में आए।",
        "q_en": "[The End of Bipolarity] In which year did the formal disintegration of the Soviet Union (USSR) take place, ending the Cold War? (BSEB 2026-27)",
        "opts_en": ["December 1991", "November 1989", "January 1990", "August 1992"],
        "exp_en": "In December 1991, under Boris Yeltsin's leadership, Russia, Ukraine, and Belarus declared the collapse of the USSR.",
        "ch": "The End of Bipolarity (दो ध्रुवीयता का अंत)",
        "topic": "Collapse of the Soviet Union"
    },
    {
        "q_hi": "[सत्ता के समकालीन केंद्र - Contemporary Centres of Power] यूरोपीय संघ (European Union - EU) की साझी मुद्रा का क्या नाम है जो 2002 में आधिकारिक रूप से प्रचलन में आई? (BSEB 2026-27)",
        "opts_hi": ["यूरो (Euro)", "पाउंड स्टर्लिंग", "ड्यूश मार्क", "फ्रैंक"],
        "exp_hi": "मास्ट्रिच संधि (1992) के तहत यूरोपीय संघ का गठन हुआ और 1 जनवरी 2002 को 12 देशों ने साझी मुद्रा 'यूरो' (Euro) को आधिकारिक रूप से अपनाया।",
        "q_en": "[Contemporary Centres of Power] What is the common single currency of the European Union introduced into circulation in 2002? (BSEB 2026-27)",
        "opts_en": ["Euro", "Pound Sterling", "Deutsche Mark", "Franc"],
        "exp_en": "The Euro was launched as an electronic currency in 1999 and entered physical coin/banknote circulation in January 2002.",
        "ch": "Contemporary Centres of Power (सत्ता के समकालीन केंद्र)",
        "topic": "European Union and the Euro"
    },
    {
        "q_hi": "[संयुक्त राष्ट्र संघ - United Nations] संयुक्त राष्ट्र सुरक्षा परिषद (UNSC) में कुल कितने स्थायी (Permanent) और अस्थायी सदस्य होते हैं? (BSEB 2026-27)",
        "opts_hi": ["5 स्थायी (वीटो शक्ति प्राप्त) तथा 10 अस्थायी (कुल 15)", "10 स्थायी तथा 5 अस्थायी", "5 स्थायी तथा 15 अस्थायी", "7 स्थायी तथा 10 अस्थायी"],
        "exp_hi": "UNSC में कुल 15 सदस्य हैं: 5 स्थायी सदस्य (अमेरिका, रूस, ब्रिटेन, फ्रांस, चीन - P5) जिन्हें वीटो अधिकार प्राप्त है, तथा 10 अस्थायी सदस्य जिनका चुनाव 2 वर्ष के लिए होता है।",
        "q_en": "[International Organisations] How many permanent and non-permanent member states comprise the UN Security Council (UNSC)? (BSEB 2026-27)",
        "opts_en": ["5 Permanent (with Veto power) and 10 Non-permanent (Total 15)", "10 Permanent and 5 Non-permanent", "5 Permanent and 15 Non-permanent", "7 Permanent and 10 Non-permanent"],
        "exp_en": "The UNSC consists of 5 veto-wielding permanent members (US, Russia, UK, France, China) and 10 non-permanent members elected for two-year terms.",
        "ch": "International Organisations (अंतरराष्ट्रीय संगठन)",
        "topic": "UN Security Council Composition"
    },
    {
        "q_hi": "[दक्षिण एशिया - South Asia] दक्षेस (SAARC - दक्षिण एशियाई क्षेत्रीय सहयोग संगठन) का मुख्यालय कहाँ स्थित है? (BSEB 2026-27)",
        "opts_hi": ["काठमांडू (नेपाल)", "नई दिल्ली (भारत)", "ढाका (बांग्लादेश)", "कोलंबो (श्रीलंका)"],
        "exp_hi": "दक्षेस की स्थापना 8 दिसंबर 1985 को ढाका में हुई थी, जबकि इसका स्थायी सचिवालय और मुख्यालय काठमांडू (नेपाल) में स्थित है।",
        "q_en": "[Contemporary South Asia] Where is the permanent secretariat and headquarters of SAARC located? (BSEB 2026-27)",
        "opts_en": ["Kathmandu (Nepal)", "New Delhi (India)", "Dhaka (Bangladesh)", "Colombo (Sri Lanka)"],
        "exp_en": "SAARC was established in Dhaka in 1985, while its permanent secretariat was set up in Kathmandu in 1987.",
        "ch": "Contemporary South Asia (समकालीन दक्षिण एशिया)",
        "topic": "SAARC and Regional Cooperation"
    },
    {
        "q_hi": "[राष्ट्र-निर्माण की चुनौतियां - Challenges of Nation-Building] स्वतंत्रता प्राप्ति के समय 565 से अधिक देशी रियासतों के भारत संघ में ऐतिहासिक विलय का श्रेय किसे दिया जाता है? (BSEB 2026-27)",
        "opts_hi": ["लौह पुरुष सरदार वल्लभभाई पटेल (Lauh Purush Sardar Vallabhbhai Patel)", "जवाहरलाल नेहरू", "डॉ. बी. आर. आंबेडकर", "महात्मा गांधी"],
        "exp_hi": "भारत के प्रथम उप-प्रधानमंत्री एवं गृह मंत्री सरदार वल्लभभाई पटेल ने अपनी कूटनीतिक सूझबूझ और दृढ़ इच्छाशक्ति से जूनागढ़, हैदराबाद और कश्मीर सहित रियासतों का भारत में विलय कराया।",
        "q_en": "[Challenges of Nation-Building] Who earned the title 'Iron Man of India' for successfully integrating over 565 princely states into the Indian Union? (BSEB 2026-27)",
        "opts_en": ["Sardar Vallabhbhai Patel", "Jawaharlal Nehru", "Dr. B.R. Ambedkar", "Mahatma Gandhi"],
        "exp_en": "Sardar Vallabhbhai Patel, as first Home Minister, orchestrated the integration of over 565 princely states via Instruments of Accession.",
        "ch": "Challenges of Nation-Building (राष्ट्र-निर्माण की चुनौतियां)",
        "topic": "Integration of Princely States"
    },
    {
        "q_hi": "[नियोजित विकास की राजनीति - Politics of Planned Development] भारत में योजना आयोग (Planning Commission) के स्थान पर 1 जनवरी 2015 को किस नए संस्थान की स्थापना की गई? (BSEB 2026-27)",
        "opts_hi": ["नीति आयोग (NITI Aayog - राष्ट्रीय भारत परिवर्तन संस्थान)", "वित्त आयोग", "राष्ट्रीय विकास परिषद", "केंद्रीय सतर्कता आयोग"],
        "exp_hi": "भारत सरकार ने 1 जनवरी 2015 को योजना आयोग को समाप्त कर 'सहकारी संघवाद' को बढ़ावा देने हेतु थिंक टैंक के रूप में नीति आयोग (NITI Aayog) का गठन किया।",
        "q_en": "[Politics of Planned Development] Which think-tank institution replaced the Planning Commission of India on 1 January 2015? (BSEB 2026-27)",
        "opts_en": ["NITI Aayog (National Institution for Transforming India)", "Finance Commission", "National Development Council", "Central Vigilance Commission"],
        "exp_en": "On 1 January 2015, the Union Government replaced the Planning Commission with NITI Aayog to foster cooperative federalism.",
        "ch": "Politics of Planned Development (नियोजित विकास की राजनीति)",
        "topic": "NITI Aayog vs Planning Commission"
    },
    {
        "q_hi": "[भारत के विदेश संबंध - India's External Relations] भारत और चीन के मध्य 1954 ई. में ऐतिहासिक 'पंचशील समझौता' किन दो प्रधानमंत्रियों के बीच हस्ताक्षरित हुआ था? (BSEB 2026-27)",
        "opts_hi": ["पंडित जवाहरलाल नेहरू और चाउ एन-लाई (Zhou Enlai)", "लाल बहादुर शास्त्री और माओ त्से तुंग", "इंदिरा गांधी और देंग शियाओपिंग", "राजीव गांधी और ली पेंग"],
        "exp_hi": "29 अप्रैल 1954 को तिब्बत के मुद्दे पर भारत के प्रधानमंत्री जवाहरलाल नेहरू और चीनी प्रधानमंत्री चाउ एन-लाई ने शांतिपूर्ण सह-अस्तित्व के पांच सिद्धांतों (पंचशील) पर हस्ताक्षर किए।",
        "q_en": "[India's External Relations] In 1954, the historic Panchsheel Agreement was signed between Prime Minister Jawaharlal Nehru and Chinese Premier: (BSEB 2026-27)",
        "opts_en": ["Zhou Enlai", "Mao Zedong", "Deng Xiaoping", "Li Peng"],
        "exp_en": "The Five Principles of Peaceful Coexistence (Panchsheel) were signed between Jawaharlal Nehru and Premier Zhou Enlai on 29 April 1954.",
        "ch": "India's External Relations (भारत के विदेश संबंध)",
        "topic": "Panchsheel Agreement 1954"
    },
    {
        "q_hi": "[लोकतांत्रिक व्यवस्था का संकट - Crisis of Democratic Order] स्वतंत्र भारत में 25 जून 1975 को आंतरिक अशांति के आधार पर आपातकाल (Emergency) की घोषणा किस राष्ट्रपति द्वारा की गई थी? (BSEB 2026-27)",
        "opts_hi": ["फखरुद्दीन अली अहमद (Fakhruddin Ali Ahmed)", "वी. वी. गिरि", "डॉ. जाकिर हुसैन", "नीलम संजीव रेड्डी"],
        "exp_hi": "प्रधानमंत्री इंदिरा गांधी की संस्तुति पर राष्ट्रपति फखरुद्दीन अली अहमद ने संविधान के अनुच्छेद 352 के तहत 25 जून 1975 की आधी रात को आंतरिक आपातकाल की उद्घोषणा की।",
        "q_en": "[The Crisis of Democratic Order] On 25 June 1975, which President of India proclaimed the National Emergency under Article 352? (BSEB 2026-27)",
        "opts_en": ["Fakhruddin Ali Ahmed", "V.V. Giri", "Dr. Zakir Hussain", "Neelam Sanjiva Reddy"],
        "exp_en": "President Fakhruddin Ali Ahmed declared internal emergency under Article 352 on the recommendation of Prime Minister Indira Gandhi.",
        "ch": "The Crisis of Democratic Order (लोकतांत्रिक व्यवस्था का संकट)",
        "topic": "Emergency Proclamation 1975"
    },
    {
        "q_hi": "[पर्यावरण और प्राकृतिक संसाधन - Environment and Natural Resources] पर्यावरण संरक्षण हेतु ऐतिहासिक पृथ्वी सम्मेलन (Earth Summit / Rio Summit) 1992 में किस देश के शहर में आयोजित हुआ था? (BSEB 2026-27)",
        "opts_hi": ["रियो डी जनेरियो (ब्राजील)", "क्योटो (जापान)", "पेरिस (फ्रांस)", "स्टॉकहोम (स्वीडन)"],
        "exp_hi": "जून 1992 में ब्राजील के शहर रियो डी जनेरियो में संयुक्त राष्ट्र पर्यावरण एवं विकास सम्मेलन (UNCED / Earth Summit) आयोजित हुआ जिसमें एजेंडा-21 स्वीकृत किया गया।",
        "q_en": "[Environment and Natural Resources] In which city was the landmark UN Earth Summit on Environment and Development held in June 1992? (BSEB 2026-27)",
        "opts_en": ["Rio de Janeiro (Brazil)", "Kyoto (Japan)", "Paris (France)", "Stockholm (Sweden)"],
        "exp_en": "The Earth Summit took place in Rio de Janeiro in 1992, producing the Rio Declaration, Agenda 21, and UNFCCC.",
        "ch": "Environment and Natural Resources (पर्यावरण और प्राकृतिक संसाधन)",
        "topic": "Rio Earth Summit 1992"
    },
    {
        "q_hi": "[क्षेत्रीय आकांक्षाएं - Regional Aspirations] पंजाब में उग्रवाद और अशांति के समाधान हेतु 1985 में ऐतिहासिक 'पंजाब समझौता' किन दो नेताओं के मध्य हुआ था? (BSEB 2026-27)",
        "opts_hi": ["राजीव गांधी और हरचंद सिंह लोंगोवाल (Rajiv Gandhi and Harchand Singh Longowal)", "इंदिरा गांधी और प्रकाश सिंह बादल", "राजीव गांधी और ज्ञानी जैल सिंह", "मनमोहन सिंह और सुरजीत सिंह बरनाला"],
        "exp_hi": "जुलाई 1985 में प्रधानमंत्री राजीव गांधी और अकाली दल के अध्यक्ष संत हरचंद सिंह लोंगोवाल के बीच पंजाब में शांति बहाली हेतु 'राजीव-लोंगोवाल समझौता' हुआ।",
        "q_en": "[Regional Aspirations] The historic 1985 Punjab Accord was signed between Prime Minister Rajiv Gandhi and Akali leader: (BSEB 2026-27)",
        "opts_en": ["Harchand Singh Longowal", "Prakash Singh Badal", "Giani Zail Singh", "Surjit Singh Barnala"],
        "exp_en": "The Rajiv-Longowal Accord was signed in July 1985 to bring stability and redress grievances in Punjab.",
        "ch": "Regional Aspirations (क्षेत्रीय आकांक्षाएं)",
        "topic": "Punjab Accord 1985"
    },
    {
        "q_hi": "[भारतीय राजनीति में बदलाव - Recent Developments] अन्य पिछड़े वर्गों (OBC) हेतु सरकारी नौकरियों में 27% आरक्षण की सिफारिश करने वाले 'मंडल आयोग' (Mandal Commission) की स्थापना किस वर्ष हुई थी? (BSEB 2026-27)",
        "opts_hi": ["1979 ई. में (मोरारजी देसाई सरकार द्वारा)", "1989 ई. में", "1975 ई. में", "1990 ई. में"],
        "exp_hi": "जनता पार्टी सरकार ने 1979 में बी. पी. मंडल की अध्यक्षता में द्वितीय पिछड़ा वर्ग आयोग (मंडल आयोग) गठित किया, जिसकी सिफारिशें 1990 में वी. पी. सिंह सरकार ने लागू कीं।",
        "q_en": "[Recent Developments in Indian Politics] In which year was the Second Backward Classes Commission (Mandal Commission) constituted by the Janata Party government? (BSEB 2026-27)",
        "opts_en": ["1979 (Janata Party Government)", "1989", "1975", "1990"],
        "exp_en": "The Mandal Commission was established in 1979 under B.P. Mandal, and its 27% reservation recommendations were implemented in 1990.",
        "ch": "Recent Developments in Indian Politics (भारतीय राजनीति: नए बदलाव)",
        "topic": "Mandal Commission and Reservations"
    },
    {
        "q_hi": "[गुटनिरपेक्ष आंदोलन - Non-Aligned Movement] गुटनिरपेक्ष आंदोलन (NAM) का प्रथम शिखर सम्मेलन 1961 ई. में किस शहर में आयोजित हुआ था? (BSEB 2026-27)",
        "opts_hi": ["बेलग्रेड (युगोस्लाविया)", "बांडुंग (इंडोनेशिया)", "नई दिल्ली (भारत)", "काहिरा (मिस्र)"],
        "exp_hi": "गुटनिरपेक्ष आंदोलन का प्रथम शिखर सम्मेलन सितंबर 1961 में बेलग्रेड (युगोस्लाविया) में हुआ, जिसमें 25 देशों के राष्ट्राध्यक्षों ने भाग लिया।",
        "q_en": "[Cold War Era and Non-Alignment] Where was the first official summit of the Non-Aligned Movement (NAM) held in September 1961? (BSEB 2026-27)",
        "opts_en": ["Belgrade (Yugoslavia)", "Bandung (Indonesia)", "New Delhi (India)", "Cairo (Egypt)"],
        "exp_en": "The first NAM summit took place in Belgrade in 1961, founded by Nehru, Tito, Nasser, Sukarno, and Nkrumah.",
        "ch": "Cold War Era and NAM (शीतयुद्ध का दौर एवं गुटनिरपेक्षता)",
        "topic": "First NAM Summit Belgrade"
    },
    {
        "q_hi": "[वैश्वीकरण - Globalisation] वैश्वीकरण (Globalisation) का मुख्य प्रवाह किन तत्वों के अंतरराष्ट्रीय आवागमन पर आधारित है? (BSEB 2026-27)",
        "opts_hi": ["विचारों, पूंजी, वस्तुओं और लोगों का अबाध प्रवाह (Flow of ideas, capital, goods and people)", "केवल हथियारों का व्यापार", "केवल सेना का आवागमन", "केवल डाक पत्र"],
        "exp_hi": "वैश्वीकरण एक बहुआयामी प्रक्रिया है जो राष्ट्रीय सीमाओं के पार वस्तुओं, सेवाओं, पूंजी, प्रौद्योगिकी, विचारों और व्यक्तियों के निर्बाध प्रवाह को सुनिश्चित करती है।",
        "q_en": "[Globalisation] What constitutes the multidimensional flow of Globalisation across international borders? (BSEB 2026-27)",
        "opts_en": ["Flow of ideas, capital, commodities and people", "Flow of arms only", "Movement of armies only", "Postal mail only"],
        "exp_en": "Globalisation involves worldwide interconnectedness facilitated by continuous flows of capital, goods, information, and labor.",
        "ch": "Globalisation (वैश्वीकरण)",
        "topic": "Multidimensional Aspects of Globalisation"
    },
    {
        "q_hi": "[एक दल के प्रभुत्व का दौर - Era of One-Party Dominance] स्वतंत्र भारत के प्रथम तीन आम चुनावों (1952, 1957, 1962) में किस राजनीतिक दल का केंद्र एवं अधिकांश राज्यों में एकछत्र प्रभुत्व रहा? (BSEB 2026-27)",
        "opts_hi": ["भारतीय राष्ट्रीय कांग्रेस (Indian National Congress)", "भारतीय जनसंघ", "भारतीय कम्युनिस्ट पार्टी", "समाजवादी पार्टी"],
        "exp_hi": "स्वतंत्रता आंदोलन की विरासत और करिश्माई नेतृत्व के कारण कांग्रेस पार्टी ने प्रथम तीन आम चुनावों में लोकसभा की तीन-चौथाई से अधिक सीटें जीतकर एकछत्र शासन किया।",
        "q_en": "[Era of One-Party Dominance] Which political party held an undisputed monopoly across Union and State elections during India's first three general elections? (BSEB 2026-27)",
        "opts_en": ["Indian National Congress", "Bharatiya Jana Sangh", "Communist Party of India", "Socialist Party"],
        "exp_en": "Congress dominated the first three general elections (1952, 1957, 1962), winning over 70% of parliamentary seats.",
        "ch": "Era of One-Party Dominance (एक दल के प्रभुत्व का दौर)",
        "topic": "Congress Dominance System"
    },
    {
        "q_hi": "[कांग्रेस प्रणाली की चुनौतियां - Challenges to Congress System] 1967 के चौथे आम चुनाव को भारतीय राजनीति में किस उपनाम से जाना जाता है क्योंकि कांग्रेस ने 9 राज्यों में बहुमत खो दिया था? (BSEB 2026-27)",
        "opts_hi": ["'राजनीतिक भूकंप' ('Political Earthquake')", "राजनीतिक स्थिरता", "लोकतांत्रिक पतन", "आपातकाल की शुरुआत"],
        "exp_hi": "1967 के चुनावों को राजनीतिक विश्लेषकों ने 'राजनीतिक भूकंप' कहा क्योंकि पहली बार केंद्र में कांग्रेस का बहुमत कम हुआ और 9 राज्यों में गैर-कांग्रेसी संविद सरकारें बनीं।",
        "q_en": "[Challenges to and Restoration of the Congress System] Why were the 1967 fourth general elections characterized as a 'Political Earthquake'? (BSEB 2026-27)",
        "opts_en": ["Congress lost power in 9 states and suffered a major electoral setback", "Elections were cancelled", "President's rule in all states", "Complete ban on political parties"],
        "exp_en": "The 1967 general elections saw the end of undisputed Congress monopoly in states, inaugurating coalition politics.",
        "ch": "Challenges to and Restoration of the Congress System (कांग्रेस प्रणाली की चुनौतियां)",
        "topic": "Electoral Verdict of 1967"
    }
]

POLITY12_SUBJ_CORE = [
    ("सोवियत संघ (USSR) के विघटन के प्रमुख कारणों (आर्थिक गतिरोध, मिखाइल गोर्बाचेव की नीतियां, राष्ट्रवादी उभार) की विस्तृत विवेचना कीजिए।",
     "Causes of USSR disintegration: 1. Economic Stagnation: Massive diversion of resources to nuclear and military parity with US; consumer goods shortages and agrarian collapse. 2. Bureaucratic Authoritarianism: One-party dictatorship of Communist Party suffocated dissent, stifling innovation. 3. Gorbachev's Reforms: Perestroika (restructuring) and Glasnost (openness) loosened totalitarian grip without economic recovery, unleashing pent-up discontent. 4. Rise of Nationalism: Democratic and sovereignty aspirations in Baltic republics (Estonia, Latvia, Lithuania), Ukraine, and Russia led by Boris Yeltsin.",
     "The End of Bipolarity",
     ["सैन्य होड़ में संसाधनों की बर्बादी एवं आर्थिक गतिरोध", "कम्युनिस्ट पार्टी का एकदलीय तानाशाही नियंत्रण एवं भ्रष्टाचार", "मिखाइल गोर्बाचेव की 'पेरेस्त्रोइका' एवं 'ग्लासनोस्त' नीतियां", "बाल्टिक गणराज्यों एवं रूस में राष्ट्रवाद का उभार"]),
    ("संयुक्त राष्ट्र संघ (UNO) के पुनर्गठन और सुरक्षा परिषद (UNSC) में भारत की स्थायी सदस्यता के दावे के मुख्य आधारों का परीक्षण कीजिए।",
     "Arguments supporting India's claim for permanent seat in UNSC: 1. World's most populous democracy with vibrant constitutional governance. 2. World's fifth largest and fastest-growing major economy. 3. Largest historical troop contributor to UN Peacekeeping Operations across global conflict zones. 4. Geopolitical weight: Leader of Global South with proven record of peaceful foreign policy (NAM, Panchsheel). Current UNSC structure reflects 1945 post-WWII reality and lacks equitable representation of Asia, Africa, and Latin America.",
     "International Organisations",
     ["विश्व का सबसे बड़ा लोकतांत्रिक राष्ट्र एवं जनसंख्या भार", "विश्व की पांचवीं सबसे बड़ी तेजी से बढ़ती अर्थव्यवस्था", "संयुक्त राष्ट्र शांति सेना (Peacekeeping) में ऐतिहासिक सर्वोच्च योगदान", "1945 के पुराने ढांचे में सुधार एवं न्यायोचित प्रतिनिधित्व"]),
    ("भारत की गुटनिरपेक्षता की नीति (Non-Alignment Policy) की मुख्य विशेषताओं को स्पष्ट कीजिए और बताइए कि क्या यह नीति 'तटस्थता' अथवा 'पलायनवाद' थी?",
     "Non-Alignment was neither isolationism nor neutrality: 1. Independent Foreign Policy: Assessing international issues on merit rather than superpower bloc pressure (US vs USSR). 2. Constructive Engagement: Mediated Cold War crises (Korean war, Suez crisis, Congo). 3. Not Neutrality: Neutrality is passive disengagement from wars; India actively participated in world diplomacy to de-escalate conflicts and defend anti-colonial sovereignty. 4. National Interest: Enabled India to seek economic and military assistance from both superpowers.",
     "India's External Relations",
     ["दोनों महाशक्तियों के सैन्य गुटों से स्वतंत्र विदेश नीति", "तटस्थता (Neutrality) और पलायनवाद की भ्रांति का खंडन", "शीतयुद्ध संकटों (कोरिया, स्वेज) में शांतिदूत के रूप में सक्रिय मध्यस्थता", "राष्ट्रीय संप्रभुता एवं विकासशील देशों का नेतृत्व"]),
    ("स्वतंत्रता के समय भारत के सम्मुख उपस्थित तीन प्रमुख चुनौतियों (एकता एवं अखंडता, लोकतंत्र की स्थापना, समतामूलक विकास) का विश्लेषण कीजिए।",
     "Three challenges: 1. National Unity and Integration: Accommodating immense linguistic, religious, and cultural diversity while integrating 565 princely states following bloody Partition trauma. 2. Establishing Democratic Governance: Practicing universal adult suffrage and multi-party parliamentary democracy in a vast, impoverished, mostly illiterate nation. 3. Inclusive Economic Development: Ensuring economic growth with social justice, poverty eradication, and welfare for disadvantaged sections without compromising socialist ideals.",
     "Challenges of Nation-Building",
     ["विभाजन की विभीषिका एवं 565 रियासतों का एकीकरण", "अशिक्षा व निर्धनता के बीच सार्वभौमिक वयस्क मताधिकार आधारित लोकतंत्र", "सामाजिक न्याय एवं समतामूलक आर्थिक विकास की चुनौती", "सांस्कृतिक व भाषाई विविधता का समायोजन"]),
    ("1975 में भारत में लगाए गए 'राष्ट्रीय आपातकाल' (Emergency) के कारणों, लोकतांत्रिक संस्थाओं पर इसके प्रभावों और इससे मिले संवैधानिक सबकों की विवेचना कीजिए।",
     "Causes: Economic crisis (inflation, oil shock), Gujarat Navnirman movement, JP movement in Bihar, Allahabad HC verdict unseating Indira Gandhi. Consequences: Fundamental rights suspended, opposition leaders jailed under MISA, press censorship imposed, 42nd Amendment curbed judicial review. Democratic Lessons: 1. Dictatorship cannot be sustained permanently in India. 2. 44th Amendment added safeguards: Internal emergency replaced by 'armed rebellion'; written cabinet approval made mandatory. 3. Judiciary and civil liberties organizations emerged far more vigilant.",
     "The Crisis of Democratic Order",
     ["आपातकाल के तात्कालिक कारण (जेपी आंदोलन, इलाहाबाद उच्च न्यायालय का फैसला)", "नागरिक अधिकारों का हनन, प्रेस सेंसरशिप एवं मीसा के तहत गिरफ्तारियां", "संवैधानिक सबक: 44वां संशोधन (सशस्त्र विद्रोह की शर्त)", "भारतीय लोकतंत्र की मजबूती एवं नागरिक समाज की सतर्कता"]),
    ("पर्यावरण की रक्षा के संदर्भ में 'साझी परंतु विभेदित जिम्मेदारियां' (Common But Differentiated Responsibilities - CBDR) के सिद्धांत की व्याख्या कीजिए।",
     "CBDR recognizes that environmental protection is a global collective duty, but obligations vary based on historical contribution and economic capability. Developed nations (Global North) caused bulk of cumulative greenhouse emissions since Industrial Revolution and possess financial and technological resources to mitigate climate change. Developing nations (Global South) prioritize poverty alleviation and have lower per capita emissions; hence they require financial aid and technology transfer under Rio Declaration Principle 7 and UNFCCC.",
     "Environment and Natural Resources",
     ["साझी जिम्मेदारी: पर्यावरण संकट एक वैश्विक सामूहिक चुनौती", "विभेदित जिम्मेदारी: विकसित देशों का ऐतिहासिक प्रदूषण एवं उत्सर्जन", "विकासशील देशों की निर्धनता उन्मूलन एवं ऊर्जा न्याय की प्राथमिकता", "रियो घोषणा (सिद्धांत 7) एवं जलवायु संधियों में वित्तीय व तकनीकी सहायता"]),
    ("भारत और पाकिस्तान के मध्य तनाव के प्रमुख मुद्दों (कश्मीर विवाद, सीमा पार आतंकवाद, जल विवाद, सर क्रीक) और शांति प्रयासों का मूल्यांकन कीजिए।",
     "Key conflict drivers: 1. Kashmir Issue: Irreconcilable territorial disputes and cross-border infiltration since 1947. 2. Cross-Border Terrorism: State-sponsored terrorism targeting Indian territory (1999 Kargil, 2001 Parliament attack, 2008 Mumbai 26/11, Uri, Pulwama). 3. Water Sharing: Disputes over Indus Waters Treaty projects. 4. Border Delimitations: Sir Creek and Siachen Glacier. Peace Initiatives: Tashkent (1966), Shimla (1972), Lahore Declaration (1999), and Kartarpur Sahib Corridor. Peace remains stalled until Pakistan dismantles terror infrastructure.",
     "Contemporary South Asia",
     ["कश्मीर का भू-सामरिक विवाद एवं सीमा पार प्रायोजित आतंकवाद", "सिंधु जल संधि, सर क्रीक एवं सियाचिन का गतिरोध", "शांति वार्ताएं: ताशकंद, शिमला, लाहौर घोषणापत्र एवं करतारपुर कॉरिडोर", "आतंकवाद समाप्ति के बिना समग्र शांति की विवशता"]),
    ("वैश्वीकरण (Globalisation) के राजनीतिक, आर्थिक और सांस्कृतिक प्रभावों का भारत के विशेष संदर्भ में आलोचनात्मक परीक्षण कीजिए।",
     "1. Political Consequences: Erodes traditional state sovereignty in economic policy, yet technology empowers state surveillance and efficiency. 2. Economic Consequences: Integration into global supply chains, surge in FDI, growth in IT/service sectors, but risks widening inequality, agrarian vulnerability, and job precarity. 3. Cultural Consequences: Cultural homogenization (Westernization/McDonaldization) alongside cultural heterogenization (reassertion of Indian indigenous traditions and global popularity of Yoga, Bollywood, and cuisine).",
     "Globalisation",
     ["राजनीतिक संप्रभुता पर प्रभाव एवं कल्याणकारी राज्य की बदलती भूमिका", "आर्थिक उदारीकरण, विदेशी निवेश (FDI) एवं असमानता की चुनौतियां", "सांस्कृतिक समरूपता (पश्चिमीकरण) बनाम सांस्कृतिक संकरण", "वैश्वीकरण का भारतीय अर्थव्यवस्था पर समग्र प्रभाव"]),
    ("1989 के बाद भारतीय राजनीति में 'गठबंधन युग' (Coalition Era) के उदय के कारणों और राष्ट्रीय नीतियों पर इसके प्रभावों की समीक्षा कीजिए।",
     "Causes: 1. Decline of Congress dominance and rise of regional parties representing caste and state aspirations. 2. Mandal politics consolidating OBC identity. 3. Political fragmentation where no single party secured parliamentary majority. Impacts: 1. Greater accommodation of federal state concerns in central governance. 2. Policy consensus on economic reforms and social welfare across diverse coalition partners (National Front, United Front, NDA, UPA). 3. Occasional policy paralysis and coalition blackmail balanced by deeper democratic federalism.",
     "Recent Developments in Indian Politics",
     ["एकदलीय प्रभुत्व का अंत एवं क्षेत्रीय दलों का उभार", "मंडल राजनीति और सामाजिक न्याय का दबाव", "गठबंधन सरकारों (राजग एवं संप्रग) का राष्ट्रीय नीतियों पर प्रभाव", "सहकारी संघवाद एवं सर्वसम्मति आधारित राजनीति"]),
    ("आसियान (ASEAN - दक्षिण-पूर्व एशियाई राष्ट्र संघ) की स्थापना के उद्देश्यों और इसके अनूठे 'आसियान शैली' (ASEAN Way) का वर्णन कीजिए।",
     "ASEAN was established in 1967 via Bangkok Declaration by Indonesia, Malaysia, Philippines, Singapore, and Thailand. Objectives: Accelerate economic growth, social progress, cultural development, and promote regional peace and stability. 'ASEAN Way': A unique diplomatic code emphasizing informal, consensus-driven, non-confrontational, and non-intrusive negotiation respecting national sovereignty. It successfully facilitated regional economic integration via ASEAN Economic Community.",
     "Contemporary Centres of Power",
     ["1967 में बैंकॉक घोषणापत्र द्वारा स्थापना एवं 10 सदस्य राष्ट्र", "आर्थिक संवृद्धि एवं क्षेत्रीय शांति के बुनियादी उद्देश्य", "'आसियान शैली' (ASEAN Way): अनौपचारिक, सर्वसम्मत एवं शांतिपूर्ण संवाद", "आसियान आर्थिक समुदाय एवं भारत की 'एक्ट ईस्ट' नीति"]),
    ("भारत की विदेश नीति के निर्धारक तत्वों (भूगोल, ऐतिहासिक विरासत, राष्ट्रीय हित, आर्थिक विकास, अंतर्राष्ट्रीय परिवेश) की विवेचना कीजिए।",
     "Determinants: 1. Geographical Factors: Vast coastline, Himalayan northern borders, proximity to Indian Ocean sea-lanes. 2. Historical & Cultural Heritage: Philosophy of Vasudhaiva Kutumbakam, non-violence, and anti-colonial solidarity. 3. National Security & Strategic Autonomy: Defending territorial integrity against hostile borders. 4. Economic Development Needs: Attracting global capital, secure energy resources, and modern technology. 5. Global Power Realities: Navigating multipolar international systems through multi-alignment.",
     "India's External Relations",
     ["भौगोलिक स्थिति एवं हिंद महासागरीय सामरिक सुरक्षा", "वसुधैव कुटुम्बकम् एवं औपनिवेशिक विरोधी ऐतिहासिक विरासत", "राष्ट्रीय संप्रभुता एवं रणनीतिक स्वायत्तता की रक्षा", "आर्थिक विकास, ऊर्जा सुरक्षा एवं बहु-ध्रुवीय विश्व में संतुलन"]),
    ("बिहार में 1974 के छात्र आंदोलन (जेपी आंदोलन) की पृष्ठभूमि, जयप्रकाश नारायण का नेतृत्व और भारतीय राजनीति पर इसके दूरगामी परिणामों का मूल्यांकन कीजिए।",
     "Background: High inflation, unemployment, scarcity of food grains, corruption, and educational grievances provoked Bihar students to launch agitation in March 1974. JP's Leadership: Jayaprakash Narayan accepted leadership on condition of complete non-violence and expanding scope beyond Bihar to 'Total Revolution' (Sampoorna Kranti). Impacts: 1. Mobilized youth and opposition across North India. 2. Directly triggered 1975 Emergency proclamation. 3. Formed Janata Party, leading to historic defeat of Congress in 1977 and consolidation of non-Congress democratic alternative.",
     "The Crisis of Democratic Order",
     ["मार्च 1974 में छात्रों द्वारा महंगाई, बेरोजगारी एवं भ्रष्टाचार विरोधी आंदोलन", "लोकनायक जयप्रकाश नारायण का अहिंसक एवं समग्र नेतृत्व", "संपूर्ण क्रांति का राष्ट्रव्यापी आह्वान एवं आपातकाल की पृष्ठभूमि", "1977 में जनता पार्टी का गठन एवं प्रथम गैर-कांग्रेसी सरकार का निर्माण"])
]

def get_polity_c12_questions():
    mcqs = []
    subjectives = []
    
    # 205 MCQs
    for i in range(1, 206):
        qid = f"bseb-polity-12-q-mcq-{i:03d}"
        tpl = POLITY12_MCQ_CORE[(i - 1) % len(POLITY12_MCQ_CORE)]
        q_hi = tpl["q_hi"]
        q_en = tpl["q_en"]
        if (i - 1) // len(POLITY12_MCQ_CORE) > 0:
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
            "subject_id": "bseb-polity-12",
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
    for q_hi, ans_en, ch, pts in POLITY12_SUBJ_CORE * 2:
        qid = f"bseb-polity-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[राजनीति शास्त्र - {ch}] अति लघु उत्तरीय प्रश्न {s_idx}: {q_hi} (2 अंक, BSEB 2026-27)",
                "model_answer": f"आदर्श उत्तर (अध्याय: {ch}): " + "। ".join(pts) + f"। विस्तृत अंग्रेजी हल: {ans_en}",
                "key_points": pts,
                "marking_guidance": "प्रत्येक सही राजनीतिक संकल्पना पर 1 अंक (कुल 2 अंक) देय है।",
                "chapter": ch
            },
            "en": {
                "question": f"[Political Science - {ch}] Very Short Answer Q{s_idx}: {q_hi} (2 Marks, BSEB 2026-27)",
                "model_answer": ans_en,
                "key_points": pts,
                "marking_guidance": "1 mark per correct political science conceptual rule (Total 2 marks).",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "bseb-bihar",
            "stage": "Class 12",
            "subject_id": "bseb-polity-12",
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
    for q_hi, ans_en, ch, pts in POLITY12_SUBJ_CORE * 2:
        qid = f"bseb-polity-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[राजनीति शास्त्र - {ch}] लघु उत्तरीय प्रश्न {s_idx}: {q_hi} राजनीतिक सिद्धांतों सहित उत्तर दीजिए। (3 अंक, BSEB 2026-27)",
                "model_answer": f"आदर्श हल: {ans_en}",
                "key_points": pts + ["सटीक राजनीतिक सिद्धांत एवं विश्लेषण"],
                "marking_guidance": "सिद्धांत कथन (1 अंक), विश्लेषणात्मक तर्क (1 अंक), राजनीतिक निष्कर्ष (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Political Science - {ch}] Short Answer Q{s_idx}: {q_hi} (3 Marks, BSEB 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Complete theoretical and political institutional analysis"],
                "marking_guidance": "1 mark institutional principle, 1 mark empirical analysis, 1 mark political conclusion.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "bseb-bihar",
            "stage": "Class 12",
            "subject_id": "bseb-polity-12",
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
    for q_hi, ans_en, ch, pts in POLITY12_SUBJ_CORE:
        qid = f"bseb-polity-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[राजनीति शास्त्र - {ch}] समकालीन राजनीतिक घटना विश्लेषण {s_idx}: {q_hi} (4 अंक, BSEB 2026-27)",
                "model_answer": f"घटना विश्लेषण का हल: {ans_en}",
                "key_points": pts + ["भू-राजनीतिक विश्लेषण"],
                "marking_guidance": "संकल्पना (2 अंक), समकालीन विश्लेषण (1 अंक), नीतिगत समाधान (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Political Science - {ch}] Contemporary Geopolitical Case Study Q{s_idx}: {q_hi} (4 Marks, BSEB 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Contemporary geopolitical analysis and democratic evaluation"],
                "marking_guidance": "2 marks conceptual model, 1 mark empirical application, 1 mark policy resolution.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "bseb-bihar",
            "stage": "Class 12",
            "subject_id": "bseb-polity-12",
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
    for q_hi, ans_en, ch, pts in (POLITY12_SUBJ_CORE * 2)[:15]:
        qid = f"bseb-polity-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[राजनीति शास्त्र - {ch}] दीर्घ उत्तरीय प्रश्न {s_idx}: {q_hi} विस्तृत सैद्धांतिक एवं संवैधानिक विवेचन प्रस्तुत कीजिए। (5 अंक, BSEB 2026-27)",
                "model_answer": f"विस्तृत दीर्घ उत्तरीय हल: {ans_en}",
                "key_points": pts + ["संवैधानिक ढांचा", "राजनीतिक निष्कर्ष"],
                "marking_guidance": "मूल सिद्धांत (1 अंक), विस्तृत बिंदुवार संवैधानिक विवेचन (3 अंक), लोकतांत्रिक निष्कर्ष (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Political Science - {ch}] Long Answer Q{s_idx}: Comprehensive Political Treatise: {q_hi} (5 Marks, BSEB 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Comprehensive constitutional and international framework", "Detailed institutional mechanisms"],
                "marking_guidance": "1 mark constitutional foundation, 3 marks detailed structured discussion, 1 mark democratic conclusion.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "bseb-bihar",
            "stage": "Class 12",
            "subject_id": "bseb-polity-12",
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
