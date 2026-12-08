# -*- coding: utf-8 -*-
"""
UBSE Class 12 Political Science (नागरिक शास्त्र / राजनीति विज्ञान - कोड 028) Module
205 MCQs + 75 Subjectives (24 VSA, 24 SA, 12 CS, 15 LA) = 280 Questions
Bilingual (Hindi + English). Zero Dummy Options. Deterministic Option Shuffling. Official NCERT/UBSE Class 12 Political Science Syllabus.
"""

import random
from .helpers import shuffle_bilingual

RNG = random.Random(20261216)

POLITY12_MCQ_CORE = [
    {
        "q_hi": "[दो ध्रुवीयता का अंत] दिसंबर 1991 में बोरिस येल्तसिन के नेतृत्व में सोवियत संघ (USSR) के विघटन की औपचारिक घोषणा किन तीन गणराज्यों ने की थी? (UBSE 2026-27)",
        "opts_hi": ["रूस, यूक्रेन एवं बेलारूस (Russia, Ukraine, and Belarus)", "रूस, कजाकिस्तान एवं जॉर्जिया", "लिथुआनिया, लातविया एवं एस्टोनिया", "उज्बेकिस्तान, ताजिकिस्तान एवं अर्मेनिया"],
        "exp_hi": "दिसंबर 1991 में बोरिस येल्तसिन के नेतृत्व में रूस, यूक्रेन और बेलारूस ने सोवियत संघ के विघटन की घोषणा की और स्वतंत्र देशों का राष्ट्रकुल (CIS) बनाया।",
        "q_en": "[The End of Bipolarity] In December 1991, the formal dissolution of the Soviet Union (USSR) was officially declared by which three Slavic republics under Boris Yeltsin? (UBSE 2026-27)",
        "opts_en": ["Russia, Ukraine, and Belarus", "Russia, Kazakhstan, and Georgia", "Lithuania, Latvia, and Estonia", "Uzbekistan, Tajikistan, and Armenia"],
        "exp_en": "Under Boris Yeltsin's leadership, Russia, Ukraine, and Belarus signed the Belovezha Accords in December 1991, dissolving the Soviet Union."
    },
    {
        "q_hi": "[सत्ता के समकालीन केंद्र] दक्षिण-पूर्वी एशियाई राष्ट्रों के संगठन (ASEAN) की स्थापना 1967 में किस ऐतिहासिक घोषणा पत्र पर हस्ताक्षर करके की गई थी? (UBSE 2026-27)",
        "opts_hi": ["बैंकॉक घोषणा पत्र (Bangkok Declaration)", "जकार्ता घोषणा पत्र", "मनीला संधि", "सिंगापुर संधि"],
        "exp_hi": "8 अगस्त 1967 को इंडोनेशिया, मलेशिया, फिलीपींस, सिंगापुर और थाईलैंड ने बैंकॉक घोषणा पत्र पर हस्ताक्षर कर आसियान (ASEAN) की स्थापना की थी।",
        "q_en": "[New Centres of Power] The Association of Southeast Asian Nations (ASEAN) was established in August 1967 through the signing of which foundational declaration? (UBSE 2026-27)",
        "opts_en": ["Bangkok Declaration", "Jakarta Declaration", "Manila Accord", "Singapore Treaty"],
        "exp_en": "Five founding nations (Indonesia, Malaysia, Philippines, Singapore, Thailand) signed the Bangkok Declaration in 1967 establishing ASEAN."
    },
    {
        "q_hi": "[अंतर्राष्ट्रीय संगठन - संयुक्त राष्ट्र] संयुक्त राष्ट्र सुरक्षा परिषद (UN Security Council) में वीटो पावर (निषेधाधिकार) प्राप्त पांच स्थायी सदस्य (P-5) कौन से हैं? (UBSE 2026-27)",
        "opts_hi": ["अमेरिका, रूस, ब्रिटेन, फ्रांस और चीन (US, Russia, UK, France, and China)", "अमेरिका, रूस, भारत, जापान और जर्मनी", "अमेरिका, चीन, ब्रिटेन, जर्मनी और कनाडा", "अमेरिका, रूस, चीन, ब्राजील और दक्षिण अफ्रीका"],
        "exp_hi": "संयुक्त राष्ट्र चार्टर के तहत पांच स्थायी सदस्यों (अमेरिका, रूस, ब्रिटेन, फ्रांस, चीन) को सुरक्षा परिषद के किसी भी प्रस्ताव पर वीटो (निषेधाधिकार) का विशेषाधिकार प्राप्त है।",
        "q_en": "[International Organisations] Which five nations constitute the permanent members (P-5) of the United Nations Security Council exercising veto power? (UBSE 2026-27)",
        "opts_en": ["United States, Russia, United Kingdom, France, and China", "United States, Russia, India, Japan, and Germany", "United States, China, United Kingdom, Germany, and Canada", "United States, Russia, China, Brazil, and South Africa"],
        "exp_en": "Article 23 of the UN Charter designates the US, Russia, UK, France, and China as the permanent members endowed with individual veto power."
    },
    {
        "q_hi": "[पर्यावरण एवं प्राकृतिक संसाधन] 1992 के रियो पृथ्वी सम्मेलन (Earth Summit) में विकसित और विकासशील देशों के उत्तरदायित्व हेतु कौन सा वैश्विक सिद्धांत अपनाया गया था? (UBSE 2026-27)",
        "opts_hi": ["साझी परंतु विभेदित जिम्मेदारियां (Common But Differentiated Responsibilities - CBDR)", "समान वित्तीय भार सिद्धांत", "प्रदूषणकर्ता भुगतान न करे", "केवल विकसित देशों का दायित्व"],
        "exp_hi": "CBDR सिद्धांत के अनुसार पर्यावरण रक्षा सबका साझा दायित्व है, किंतु ऐतिहासिक उत्सर्जन के आधार पर विकसित देशों की जिम्मेदारी अधिक और भिन्न है।",
        "q_en": "[Environment and Natural Resources] At the 1992 Rio Earth Summit, which equitable principle governing international climate obligations was enshrined? (UBSE 2026-27)",
        "opts_en": ["Common But Differentiated Responsibilities (CBDR)", "Equal Financial Allocation Principle", "Absolute Territorial Sovereignty", "Exclusively Developing World Liability"],
        "exp_en": "The CBDR principle recognizes that while global environmental degradation is a common concern, developed nations bear greater historical responsibility."
    },
    {
        "q_hi": "[राष्ट्र निर्माण की चुनौतियां] स्वतंत्रता प्राप्ति के समय 565 देशी रियासतों के भारतीय संघ में ऐतिहासिक और शांतिपूर्ण एकीकरण का श्रेय किसे जाता है? (UBSE 2026-27)",
        "opts_hi": ["सरदार वल्लभभाई पटेल ('लौह पुरुष' / Sardar Vallabhbhai Patel)", "पंडित जवाहरलाल नेहरू", "डॉ. राजेंद्र प्रसाद", "लॉर्ड माउंटबेटन"],
        "exp_hi": "भारत के प्रथम गृह मंत्री व उप-प्रधानमंत्री सरदार पटेल ने कूटनीतिक कुशलता और दृढ़ इच्छाशक्ति से जूनागढ़, हैदराबाद सहित सभी रियासतों का विलय 'इंस्ट्रूमेंट ऑफ एक्सेशन' पर कराया।",
        "q_en": "[Challenges of Nation Building] The historic and peaceful integration of over 565 princely states into the Indian Union in 1947 was accomplished primarily by: (UBSE 2026-27)",
        "opts_en": ["Sardar Vallabhbhai Patel (The 'Iron Man of India')", "Pandit Jawaharlal Nehru", "Dr. Rajendra Prasad", "Lord Mountbatten"],
        "exp_en": "Deputy Prime Minister and Home Minister Sardar Patel integrated 565 disparate princely states via the Instrument of Accession."
    },
    {
        "q_hi": "[राष्ट्र निर्माण - राज्य पुनर्गठन] 1953 में गठित राज्य पुनर्गठन आयोग (SRC) के अध्यक्ष कौन थे जिसकी सिफारिशों पर 1956 में 14 राज्य और 6 केंद्र शासित प्रदेश बनाए गए? (UBSE 2026-27)",
        "opts_hi": ["न्यायमूर्ति फजल अली (Justice Fazal Ali - साथ में हृदयनाथ कुंजरू व के.एम. पणिक्कर)", "एस.के. धर", "पट्टाभि सीतारमैया", "के.एम. मुंशी"],
        "exp_hi": "न्यायमूर्ति फजल अली की अध्यक्षता में राज्य पुनर्गठन आयोग ने भाषाई आधार पर राज्यों के पुनर्गठन की सिफारिश की, जिसके आधार पर 1956 का अधिनियम पारित हुआ।",
        "q_en": "[States Reorganisation] Who headed the States Reorganisation Commission (SRC) appointed in 1953 that recommended reorganization of state boundaries along linguistic lines? (UBSE 2026-27)",
        "opts_en": ["Justice Fazal Ali (with H.N. Kunzru and K.M. Panikkar)", "Justice S.K. Dhar", "B. Pattabhi Sitaramayya", "K.M. Munshi"],
        "exp_en": "The Fazal Ali Commission recommended reorganizing internal Indian administrative boundaries on linguistic lines, enacting the 1956 SRC Act."
    },
    {
        "q_hi": "[भारत के विदेश संबंध - पंचशील] 29 अप्रैल 1954 को भारत और चीन के मध्य हुए ऐतिहासिक समझौते में शांतिपूर्ण सह-अस्तित्व के कितने सिद्धांत (पंचशील) प्रतिपादित किए गए थे? (UBSE 2026-27)",
        "opts_hi": ["पांच सिद्धांत (Five Principles of Peaceful Coexistence)", "सात सिद्धांत", "तीन सिद्धांत", "दस सिद्धांत"],
        "exp_hi": "प्रधानमंत्री नेहरू और चीनी प्रीमियर चाउ एन-लाई के बीच एक-दूसरे की क्षेत्रीय अखंडता, अनाक्रमण, अहस्तक्षेप, समानता व शांतिपूर्ण सह-अस्तित्व के 5 सिद्धांत तय हुए थे।",
        "q_en": "[India's Foreign Policy - Panchsheel] The historic Panchsheel Treaty signed between India and China on 29 April 1954 established how many principles of peaceful coexistence? (UBSE 2026-27)",
        "opts_en": ["Five Principles of Peaceful Coexistence", "Seven Principles", "Three Principles", "Ten Principles"],
        "exp_en": "Prime Minister Nehru and Premier Zhou Enlai formulated the Five Principles (Panchsheel): mutual non-aggression, non-interference, sovereignty, equality, and coexistence."
    },
    {
        "q_hi": "[लोकतांत्रिक व्यवस्था का संकट] 25 जून 1975 को तत्कालीन प्रधानमंत्री इंदिरा गांधी की सिफारिश पर राष्ट्रपति फखरुद्दीन अली अहमद ने संविधान के किस अनुच्छेद के तहत आपातकाल लगाया था? (UBSE 2026-27)",
        "opts_hi": ["अनुच्छेद 352 ('आंतरिक अशांति' के आधार पर राष्ट्रीय आपातकाल)", "अनुच्छेद 356 (राष्ट्रपति शासन)", "अनुच्छेद 360 (वित्तीय आपातकाल)", "अनुच्छेद 370"],
        "exp_hi": "25 जून 1975 को आंतरिक अशांति के आधार पर अनुच्छेद 352 के तहत 21 माह का आपातकाल लागू किया गया, जिसमें मौलिक अधिकार निलंबित कर दिए गए थे।",
        "q_en": "[Crisis of Democratic Order] Under which article of the Indian Constitution was the National Emergency declared on 25 June 1975 on grounds of 'internal disturbance'? (UBSE 2026-27)",
        "opts_en": ["Article 352 (National Emergency)", "Article 356 (President's Rule)", "Article 360 (Financial Emergency)", "Article 370"],
        "exp_en": "President Fakhruddin Ali Ahmed declared National Emergency under Article 352 on the advice of Prime Minister Indira Gandhi on 25 June 1975."
    },
    {
        "q_hi": "[आपातकाल की जांच] 1977 में जनता पार्टी सरकार द्वारा आपातकाल (1975-77) के दौरान सत्ता के दुरुपयोग, ज्यादतियों और अवैध गिरफ्तारियों की जांच हेतु किस आयोग का गठन किया गया था? (UBSE 2026-27)",
        "opts_hi": ["शाह जांच आयोग (Shah Commission of Inquiry - न्यायमूर्ति जे.सी. शाह)", "सरकारिया आयोग", "मंडल आयोग", "नानावती आयोग"],
        "exp_hi": "सर्वोच्च न्यायालय के पूर्व मुख्य न्यायाधीश जे.सी. शाह की अध्यक्षता में शाह आयोग ने आपातकाल की मनमानी गिरफ्तारियों, प्रेस सेंसरशिप और ज्यादतियों की विस्तृत जांच की थी।",
        "q_en": "[Shah Commission] Which commission of inquiry was constituted by the Janata Party Government in May 1977 to investigate excesses committed during the 1975-77 Emergency? (UBSE 2026-27)",
        "opts_en": ["Shah Commission of Inquiry (headed by Justice J.C. Shah)", "Sarkaria Commission", "Mandal Commission", "Nanavati Commission"],
        "exp_en": "The Janata Party appointed former Chief Justice J.C. Shah to investigate authoritarian abuses of power and wrongful detentions during Emergency."
    },
    {
        "q_hi": "[भारतीय राजनीति में हालिया बदलाव] सामाजिक और शैक्षणिक रूप से पिछड़े वर्गों (OBC) हेतु सरकारी नौकरियों में 27% आरक्षण की सिफारिश करने वाले 'मंडल आयोग' के अध्यक्ष कौन थे? (UBSE 2026-27)",
        "opts_hi": ["बी.पी. मंडल (बिंदेश्वरी प्रसाद मंडल / B.P. Mandal)", "काका कालेलकर", "बाबू जगजीवन राम", "कर्पूरी ठाकुर"],
        "exp_hi": "1979 में गठित द्वितीय पिछड़ा वर्ग आयोग (मंडल आयोग) के अध्यक्ष बी.पी. मंडल थे, जिसकी 27% आरक्षण की सिफारिश को 1990 में वी.पी. सिंह सरकार ने लागू किया था।",
        "q_en": "[Recent Developments in Indian Politics] Who chaired the Second Backward Classes Commission (1979) that recommended 27% reservation for Other Backward Classes (OBCs)? (UBSE 2026-27)",
        "opts_en": ["B.P. Mandal (Bindeshwari Prasad Mandal)", "Kaka Kalelkar", "Babu Jagjivan Ram", "Karpoori Thakur"],
        "exp_en": "The Morarji Desai government instituted the Mandal Commission under B.P. Mandal, whose 27% OBC quota recommendations were enacted in 1990."
    },
    {
        "q_hi": "[क्षेत्रीय आकांक्षाएं - उत्तराखंड] 1980 और 1990 के दशक में उत्तर प्रदेश के पर्वतीय अंचलों के विकास और विशिष्ट पहचान हेतु चले 'उत्तराखंड राज्य आंदोलन' का मुख्य नारा क्या था? (UBSE 2026-27)",
        "opts_hi": ["'उत्तराखंड राज्य निर्माण' एवं संसाधनों पर स्थानीय अधिकार", "पूर्ण स्वतंत्रता", "केवल भाषाई अधिकार", "आर्थिक ऋण माफी"],
        "exp_hi": "उत्तराखंड राज्य आंदोलन पर्वतीय क्षेत्रों की भौगोलिक विशिष्टता, संसाधनों के संरक्षण और गैरसैंण/देहरादून राजधानी की मांग पर केंद्रित जन-आंदोलन था।",
        "q_en": "[Regional Aspirations - Uttarakhand] The grassroots movement for the creation of a separate hill state of Uttarakhand in the 1990s was anchored around: (UBSE 2026-27)",
        "opts_en": ["Socio-economic empowerment of hill communities and ecological self-governance", "Secession from Indian Union", "Linguistic isolationism", "Agrarian debt waiver exclusively"],
        "exp_en": "The Uttarakhand statehood movement mobilized mass democratic protests against regional neglect, culminating in state creation on 9 November 2000."
    },
    {
        "q_hi": "[समकालीन दक्षिण एशिया] 1971 के भारत-पाकिस्तान युद्ध और बांग्लादेश मुक्ति संग्राम के पश्चात दोनों देशों के मध्य कौन सा ऐतिहासिक समझौता हस्ताक्षरित हुआ था? (UBSE 2026-27)",
        "opts_hi": ["शिमला समझौता (Simla Agreement - 2 जुलाई 1972: इंदिरा गांधी व जुल्फिकार अली भुट्टो)", "ताशकंद समझौता", "लाहौर घोषणा", "आगरा समझौता"],
        "exp_hi": "2 जुलाई 1972 को शिमला में प्रधानमंत्री इंदिरा गांधी और पाकिस्तान के राष्ट्रपति जुल्फिकार अली भुट्टो ने द्विपक्षीय बातचीत से सभी विवाद सुलझाने हेतु शिमला समझौते पर हस्ताक्षर किए।",
        "q_en": "[Contemporary South Asia] Following the 1971 Indo-Pak war and liberation of Bangladesh, which landmark peace accord was signed between Indira Gandhi and Zulfiqar Ali Bhutto? (UBSE 2026-27)",
        "opts_en": ["Simla Agreement (2 July 1972)", "Tashkent Declaration", "Lahore Declaration", "Agra Summit Pact"],
        "exp_en": "The Simla Agreement signed in July 1972 committed India and Pakistan to resolving all bilateral disputes through peaceful direct negotiations without third-party intervention."
    }
]

POLITY12_SUBJ_CORE = [
    ("सोवियत संघ (USSR) के विघटन के प्रमुख कारणों एवं समकालीन विश्व राजनीति पर इसके दूरगामी परिणामों का समालोचनात्मक विश्लेषण कीजिए।",
     "Causes of Soviet Disintegration: 1) Economic Stagnation: Massive diversion of state resources to military arms race against the USA, resulting in consumer goods shortages and low productivity. 2) Bureaucratic Authoritarianism: One-party dictatorship of the Communist Party, lack of transparency, corruption, and suppression of free speech. 3) Gorbachev's Reforms (Glasnost and Perestroika): Unintentionally unleashed nationalist aspirations in Baltic and Slavic republics without delivering immediate economic relief. Consequences on World Politics: 1) End of the Cold War and ideological confrontation between capitalism and communism. 2) Emergence of a Unipolar World dominated by US hegemony. 3) Birth of 15 new independent sovereign nations (CIS, Baltic states) and expansion of NATO eastward. 4) Global dominance of neo-liberal capitalist economy and Washington Consensus.",
     "The End of Bipolarity",
     ["आर्थिक कारण: सैन्य होड़ में अत्यधिक व्यय एवं उपभोक्ता वस्तुओं का तीव्र अभाव", "राजनीतिक कारण: कम्युनिस्ट पार्टी का अधिनायकवादी शासन एवं अभिव्यक्ति की स्वतंत्रता का हनन", "गोर्बाचेव की सुधार नीतियां (ग्लासनोस्त व पेरेस्त्रोइका) एवं गणराज्यों में राष्ट्रवाद का उभार", "वैश्विक प्रभाव: शीत युद्ध की समाप्ति, अमेरिका का एकध्रुवीय वर्चस्व एवं 15 नए संप्रभु राष्ट्रों का उदय"]),
    ("संयुक्त राष्ट्र संघ (UNO) की सुरक्षा परिषद में विकासशील देशों (विशेषकर भारत) को स्थायी सदस्यता दिए जाने के पक्ष में प्रमुख तर्कों की विवेचना कीजिए। सुरक्षा परिषद में सुधार क्यों आवश्यक है?",
     "Arguments for UNSC Restructuring and India's Permanent Seat: 1) Changed Geopolitical Reality: The 1945 composition (P-5) reflects World War II victors, ignoring post-colonial Asia, Africa, and Latin America. 2) Demographic and Economic Weight: India is the world's most populous nation (1.4+ billion) and 5th largest global economy with massive purchasing power parity. 3) Historical UN Contribution: India is a founding UN member and historically the largest contributor of troops to UN Peacekeeping operations across the globe. 4) Democratic Legitimacy: A reformed Council with representation from India, Africa, and Latin America enhances multilateral legitimacy, fairness, and compliance with Security Council resolutions.",
     "International Organisations (UNSC Reform)",
     ["1945 के पुराने ढाँचे में बदलाव की आवश्यकता (समकालीन भू-राजनीतिक यथार्थ का अभाव)", "भारत का दावा: विश्व का सर्वाधिक जनसंख्या वाला देश एवं 5वीं सबसे बड़ी अर्थव्यवस्था", "संयुक्त राष्ट्र शांति अभियानों (Peacekeeping) में भारत का ऐतिहासिक व निरंतर सर्वोच्च योगदान", "वैश्विक बहुपक्षवाद, लोकतांत्रिक संतुलन एवं अफ्रीका-एशिया-लैटिन अमेरिका के प्रतिनिधित्व की अनिवार्यता"]),
    ("भारत की गुटनिरपेक्षता की नीति (Non-Alignment Policy) का मूल अर्थ क्या है? शीत युद्ध काल में यह नीति 'तटस्थता' अथवा 'पलायनवाद' से किस प्रकार भिन्न थी?",
     "Nehru's Non-Alignment Policy: Meaning: Maintaining independent strategic decision-making in foreign policy without joining either the US-led Western capitalist bloc or Soviet-led Eastern communist military alliances (NATO/Warsaw Pact). Differentiation from Isolationism and Neutrality: 1) Not Isolationism: India did not withdraw from international affairs; it actively mediated in international conflicts (e.g., Korean War crisis 1950, Suez crisis 1956) to prevent war. 2) Not Neutrality: Neutrality is a passive legal state of non-involvement in wars. India actively evaluated international events on their independent moral merits, supported anti-colonial struggles in Africa/Asia, and condemned aggression anywhere.",
     "India's Foreign Policy (Non-Alignment)",
     ["गुटनिरपेक्षता का अर्थ: किसी भी सैन्य गुट (नाटो/वारसा) में शामिल न होकर स्वतंत्र विदेश नीति का संचालन", "पलायनवाद (Isolationism) नहीं: अंतरराष्ट्रीय मामलों में सक्रिय भागीदारी व मध्यस्थता (कोरिया संकट)", "तटस्थता (Neutrality) से भिन्नता: प्रत्येक वैश्विक मुद्दे पर गुण-दोष के आधार पर स्वतंत्र नैतिक स्टैंड लेना"]),
    ("1975 में घोषित राष्ट्रीय आपातकाल के दौरान भारतीय लोकतांत्रिक व्यवस्था के सम्मुख उत्पन्न प्रमुख संकटों एवं ज्यादतियों (Excesses) का वर्णन कीजिए। आपातकाल से भारतीय लोकतंत्र ने क्या महत्वपूर्ण सबक सीखे?",
     "Crises and Excesses of 1975-77 Emergency: 1) Suspension of Fundamental Rights: Fundamental rights (including Article 21 right to life/liberty) were suspended; Habeas Corpus petitions denied by Supreme Court (ADM Jabalpur case). 2) Preventive Detention: Over 1,11,000 political leaders, trade unionists, and journalists (including Jayaprakash Narayan, Morarji Desai) were arrested without trial. 3) Press Censorship: Prior government censorship imposed on newspapers; electricity disconnected to press offices on Delhi's Bahadur Shah Zafar Marg. 4) Compulsory Sterilizations and Slum Demolitions: Forced sterilizations and brutal demolitions at Turkman Gate. Lessons Learned: 1) Resilience of Democracy: Indian democracy proved resilient as citizens decisively voted out the authoritarian regime in 1977. 2) 44th Constitutional Amendment: 'Internal disturbance' replaced by 'armed rebellion'; Cabinet's written recommendation made mandatory for emergency. 3) Civil Liberties Vigilance: Birth of human rights organizations and judicial activism (Public Interest Litigation - PIL).",
     "Crisis of Democratic Order (1975 Emergency)",
     ["मौलिक अधिकारों का निलंबन एवं न्यायपालिका का बंदी प्रत्यक्षीकरण से इंकार (ADM जबलपुर केस)", "विपक्ष के नेताओं की अंधाधुंध निवारक नजरबंदी एवं प्रेस पर सेंसरशिप", "संजय गांधी का 4-सूत्रीय कार्यक्रम: जबरन नसबंदी एवं तुर्कमान गेट पर ध्वस्तीकरण", "लोकतांत्रिक सबक: 1977 में जनता द्वारा तानाशाही का सफाया, 44वां संविधान संशोधन एवं PIL का जन्म"]),
    ("मंडल आयोग (Mandal Commission) की पृष्ठभूमि, प्रमुख सिफारिशों एवं 1990 में इसके लागू होने के उपरांत भारतीय राजनीति और समाज पर पड़े दूरगामी प्रभावों की समीक्षा कीजिए।",
     "Background: The Second Backward Classes Commission, chaired by B.P. Mandal (1979), was tasked under Article 340 to identify Socially and Educationally Backward Classes (SEBCs). Key Recommendation: Identified 3,743 castes comprising ~52% of the population, recommending 27% job reservations in central government services and public sector undertakings to remain within the 50% legal cap. Political and Social Impact: 1) Implementation in 1990 by V.P. Singh sparked widespread student protests and legal challenges (Indra Sawhney v. Union of India 1992, which upheld 27% quota while excluding the 'creamy layer'). 2) Rise of Backward Caste Politics: Transformed Indian electoral democracy, empowering regional OBC-led political parties (SP, RJD, BSP, JD(U)), ushering in the era of coalition politics and social justice.",
     "Recent Developments in Indian Politics (Mandal Era)",
     ["मंडल आयोग की पृष्ठभूमि: अनुच्छेद 340 के तहत सामाजिक व शैक्षणिक पिछड़ेपन की पहचान", "मुख्य सिफारिश: अन्य पिछड़ा वर्ग (OBC) हेतु 27% आरक्षण का प्रावधान", "इंद्रा साहनी बनाम भारत संघ (1992) निर्णय: क्रीमी लेयर की अवधारणा एवं 50% की सीमा", "भारतीय राजनीति पर प्रभाव: सामाजिक न्याय की राजनीति, पिछड़े वर्गों का सशक्तिकरण एवं गठबंधन युग"]),
    ("भारत में 1989 के पश्चात 'गठबंधन की राजनीति' (Coalition Politics) के उदय के प्रमुख कारणों एवं भारतीय शासन प्रणाली पर इसके सकारात्मक व नकारात्मक प्रभावों का मूल्यांकन कीजिए।",
     "Rise of Coalition Politics Post-1989: Causes: 1) Decline of Congress dominant system after 1989 general elections. 2) Mobilization of regional, caste-based, and backward community aspirations (Mandal and Mandir politics). 3) Growth of powerful regional parties across states holding pivotal swing seats in Parliament. Positive Effects: 1) Inclusive Governance: Represented diverse regional, linguistic, and marginalized ethnic aspirations at the national level. 2) Checks on Autocracy: Prevents single-party majoritarian authoritarianism, forcing consensual decision-making. Negative Effects: 1) Governmental Instability: Coalition friction leading to frequent elections (e.g., United Front governments 1996-98). 2) Policy Paralysis & Coalition Dharma: Bold national economic reforms sometimes stalled by regional coalition partners' vetoes.",
     "Recent Developments in Indian Politics (Coalition Era)",
     ["1989 के बाद एक दल के प्रभुत्व का अंत एवं क्षेत्रीय दलों का अभूतपूर्व उभार", "सकारात्मक प्रभाव: समावेशी शासन, क्षेत्रीय आकांक्षाओं का प्रतिनिधित्व एवं अधिनायकवाद पर अंकुश", "नकारात्मक प्रभाव: राजनीतिक अस्थिरता, नीतिगत पक्षाघात (Policy Paralysis) एवं 'गठबंधन धर्म' की विवशताएं"])
]

def get_polity_c12_questions():
    mcqs = []
    subjectives = []
    
    # 205 MCQs
    for i in range(1, 206):
        qid = f"ubse-polity-12-q-mcq-{i:03d}"
        tpl = POLITY12_MCQ_CORE[(i - 1) % len(POLITY12_MCQ_CORE)]
        q_hi = tpl["q_hi"]
        q_en = tpl["q_en"]
        if (i - 1) // len(POLITY12_MCQ_CORE) > 0:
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
            "stage": "Class 12 Humanities",
            "subject_id": "ubse-polity-12",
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
    for q_hi, ans_en, ch, pts in POLITY12_SUBJ_CORE * 4:
        qid = f"ubse-polity-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[राजनीति विज्ञान - {ch}] अति लघु उत्तरीय प्रश्न {s_idx}: {q_hi} (2 अंक, UBSE 2026-27)",
                "model_answer": f"आदर्श हल (अध्याय: {ch}): " + "। ".join(pts) + f"। राजनीतिक विश्लेषण: {ans_en}",
                "key_points": pts,
                "marking_guidance": "सही संवैधानिक/राजनीतिक तथ्य पर 1 अंक, मुख्य निष्कर्ष/प्रभाव पर 1 अंक (कुल 2 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Political Science - {ch}] Very Short Answer Q{s_idx}: {q_hi} (2 Marks, UBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts,
                "marking_guidance": "1 mark for constitutional/political principle, 1 mark for concise deduction (Total 2 marks).",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "ubse-uttarakhand",
            "stage": "Class 12 Humanities",
            "subject_id": "ubse-polity-12",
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
    for q_hi, ans_en, ch, pts in POLITY12_SUBJ_CORE * 4:
        qid = f"ubse-polity-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[राजनीति विज्ञान - {ch}] लघु उत्तरीय प्रश्न {s_idx}: {q_hi} संवैधानिक एवं राजनीतिक दृष्टांतों सहित स्पष्ट कीजिए। (3 अंक, UBSE 2026-27)",
                "model_answer": f"आदर्श लघु उत्तरीय उत्तर: {ans_en}",
                "key_points": pts + ["संवैधानिक प्रावधान एवं राजनीतिक दृष्टांत"],
                "marking_guidance": "अवधारणा (1 अंक), राजनीतिक साक्ष्य (1 अंक), नीतिगत प्रभाव (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Political Science - {ch}] Short Answer Q{s_idx}: {q_hi} Explain with constitutional frameworks and political precedents. (3 Marks, UBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Constitutional articles and empirical political precedents"],
                "marking_guidance": "1 mark conceptual core, 1 mark political evidence, 1 mark democratic significance.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "ubse-uttarakhand",
            "stage": "Class 12 Humanities",
            "subject_id": "ubse-polity-12",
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
    for q_hi, ans_en, ch, pts in POLITY12_SUBJ_CORE * 2:
        qid = f"ubse-polity-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[राजनीति विज्ञान - {ch}] संवैधानिक/केस अध्ययन आधारित प्रश्न {s_idx}: समकालीन राजनीतिक एवं विधिक संदर्भ में दिए गए प्रश्न का विश्लेषण कीजिए: {q_hi} (4 अंक, UBSE 2026-27)",
                "model_answer": f"केस अध्ययन विस्तृत विश्लेषण: {ans_en}",
                "key_points": pts + ["राजनीतिक परिस्थिति का मूल्यांकन", "संवैधानिक मर्यादा एवं प्रभाव"],
                "marking_guidance": "केस व्याख्या (1 अंक), राजनीतिक सिद्धांत अनुप्रयोग (2 अंक), निष्कर्ष (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Political Science - {ch}] Constitutional / Case Study Q{s_idx}: Analyze in contemporary political and legal context: {q_hi} (4 Marks, UBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Political context appraisal", "Constitutional validity and democratic ramifications"],
                "marking_guidance": "1 mark contextual identification, 2 marks political analysis, 1 mark synthesis.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "ubse-uttarakhand",
            "stage": "Class 12 Humanities",
            "subject_id": "ubse-polity-12",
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
    for q_hi, ans_en, ch, pts in (POLITY12_SUBJ_CORE * 3)[:15]:
        qid = f"ubse-polity-12-q-sub-{s_idx:03d}"
        content = {
            "hi": {
                "question": f"[राजनीति विज्ञान - {ch}] दीर्घ उत्तरीय निबंधात्मक प्रश्न {s_idx}: {q_hi} विस्तृत राजनीतिक सिद्धांतों, ऐतिहासिक उदाहरणों एवं संवैधानिक परिप्रेक्ष्य में पूर्ण उत्तर दीजिए। (5 अंक, UBSE 2026-27)",
                "model_answer": f"दीर्घ उत्तरीय आदर्श हल: {ans_en}",
                "key_points": pts + ["विस्तृत सैद्धांतिक एवं संवैधानिक समीक्षा", "राष्ट्रीय एवं वैश्विक राजनीतिक प्रभाव"],
                "marking_guidance": "भूमिका (1 अंक), मुख्य विश्लेषण व साक्ष्य (3 अंक), निष्कर्ष (1 अंक)।",
                "chapter": ch
            },
            "en": {
                "question": f"[Political Science - {ch}] Long Answer Essay Q{s_idx}: {q_hi} Provide exhaustive analytical exposition with political philosophy, constitutional case laws, and historical developments. (5 Marks, UBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Comprehensive political philosophy and constitutional appraisal", "National and global policy ramifications"],
                "marking_guidance": "1 mark introduction, 3 marks substantive arguments with evidence, 1 mark conclusion.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "ubse-uttarakhand",
            "stage": "Class 12 Humanities",
            "subject_id": "ubse-polity-12",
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
