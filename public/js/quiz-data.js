// Comprehensive Exam-Analyzed Multi-Exam Question Bank & Dynamic Mapping
// Powered by TCS, NTA & State Examination Board 2020-2025 Analysis

const EXAMS_CONFIG = [
  // 1. CENTRAL & DEFENCE EXAMS
  {
    id: "ssc-gd",
    name: "SSC GD Constable 2026",
    category: "central",
    isBoard: false,
    langMode: "bilingual-hindi",
    subjects: [
      { id: "all", name: "🎯 Full Exam Mixed Simulation (सभी विषय एक साथ - 80 Qs)" },
      { id: "gk", name: "🏛️ General Knowledge & General Awareness (TCS PYQs)" },
      { id: "math", name: "📐 Elementary Mathematics & Speed Calculation" },
      { id: "reasoning", name: "🧠 General Intelligence & Reasoning Ability" },
      { id: "hindi", name: "📖 सामान्य हिन्दी (मुहावरे, विलोम, पर्यायवाची, वर्तनी)" },
      { id: "english", name: "📖 General English (Grammar & Comprehension)" }
    ]
  },
  {
    id: "ssc-cgl",
    name: "SSC CGL / CHSL 2026 (Tier-1)",
    category: "central",
    isBoard: false,
    langMode: "bilingual-hindi",
    subjects: [
      { id: "all", name: "🎯 Full Tier-1 Simulation (100 Qs Standard)" },
      { id: "math", name: "📐 Quantitative Aptitude & Advanced Math" },
      { id: "reasoning", name: "🧠 General Intelligence & Logical Reasoning" },
      { id: "english", name: "📖 English Comprehension, Spotting Errors & Vocab" },
      { id: "gk", name: "🏛️ General Awareness, Science & Current Affairs" }
    ]
  },
  {
    id: "ssc-mts",
    name: "SSC MTS & Havaldar 2026",
    category: "central",
    isBoard: false,
    langMode: "bilingual-hindi",
    subjects: [
      { id: "all", name: "🎯 Full Exam Mock (Session 1 & Session 2)" },
      { id: "gk", name: "🏛️ General Awareness (High-Scoring Session-2)" },
      { id: "english", name: "📖 General English (Session-2 Target)" },
      { id: "math", name: "📐 Numerical & Mathematical Ability (Session-1)" },
      { id: "reasoning", name: "🧠 Reasoning Ability & Problem Solving (Session-1)" }
    ]
  },
  {
    id: "railway-alp",
    name: "Railway ALP & Technician (Grade I & III) 2026",
    category: "central",
    isBoard: false,
    langMode: "bilingual-hindi",
    subjects: [
      { id: "all", name: "🎯 Full CBT-1 Simulation (75 Qs Pattern)" },
      { id: "science", name: "⚡ General Science (Physics & Chemistry Numericals)" },
      { id: "tech", name: "🛠️ Basic Science & Engineering (Drawing, Units, Work/Power)" },
      { id: "math", name: "📐 Mathematics (Speed Arithmetic & Geometry)" },
      { id: "reasoning", name: "🧠 General Intelligence & Reasoning" }
    ]
  },
  {
    id: "railway-group-d",
    name: "Railway Group D & NTPC 2026",
    category: "central",
    isBoard: false,
    langMode: "bilingual-hindi",
    subjects: [
      { id: "all", name: "🎯 Full CBT Paper Mock (100 Qs Standard)" },
      { id: "science", name: "⚡ General Science (Physics, Chemistry, Life Science)" },
      { id: "math", name: "📐 Mathematics (Speed Shortcuts & DI)" },
      { id: "reasoning", name: "🧠 General Intelligence & Logical Reasoning" },
      { id: "gk", name: "🏛️ General Awareness & 10-Year Railway PYQs" }
    ]
  },
  {
    id: "upsc-cse",
    name: "UPSC Civil Services (IAS / IPS / IFS) 2026",
    category: "central",
    isBoard: false,
    langMode: "bilingual-hindi",
    subjects: [
      { id: "all", name: "🎯 Prelims GS-1 Full Simulation Mock" },
      { id: "polity", name: "⚖️ Indian Polity & Constitution (Articles, Supreme Court)" },
      { id: "history", name: "🏛️ Modern History & National Movement" },
      { id: "geography", name: "🗺️ Physical & Indian Geography (Climatology, Resources)" },
      { id: "economy", name: "📈 Indian Economy (Banking, Fiscal Policy, Inflation)" },
      { id: "environment", name: "🌿 Environment, Ecology & Biodiversity" },
      { id: "csat", name: "🧠 CSAT Paper-2 (Comprehension & Logical Reasoning)" }
    ]
  },
  {
    id: "upsc-nda",
    name: "UPSC NDA & NA (National Defence Academy)",
    category: "central",
    isBoard: false,
    langMode: "bilingual-hindi",
    subjects: [
      { id: "all", name: "🎯 Full NDA Mock (Maths + GAT)" },
      { id: "math", name: "📐 Mathematics (Calculus, Trigonometry, Vectors - 120 Qs)" },
      { id: "english", name: "📖 English (Grammar, Vocabulary & Comprehension - 50 Qs)" },
      { id: "science", name: "⚡ Physics, Chemistry & Biology (GAT Section)" },
      { id: "gk", name: "🏛️ History, Geography & Current Affairs" }
    ]
  },
  {
    id: "army-agniveer",
    name: "Indian Army Agniveer Rally (GD, Tech, Clerk, Tradesman)",
    category: "central",
    isBoard: false,
    langMode: "bilingual-hindi",
    subjects: [
      { id: "all", name: "🎯 Common Entrance Exam (CEE) 50 Qs Simulation" },
      { id: "gk", name: "🏛️ General Knowledge (15 Qs High-Yield)" },
      { id: "science", name: "⚡ General Science (15 Qs Core Physics, Chem, Bio)" },
      { id: "math", name: "📐 Elementary Mathematics (15 Qs Speed Arithmetic)" },
      { id: "reasoning", name: "🧠 Logical Reasoning (5 Qs)" }
    ]
  },
  {
    id: "iaf-agniveer",
    name: "Indian Air Force Agniveer Vayu (Science & Other than Science)",
    category: "central",
    isBoard: false,
    langMode: "bilingual-hindi",
    subjects: [
      { id: "all", name: "🎯 Phase-1 Online Test Full Mock" },
      { id: "physics", name: "⚡ Physics (10+2 Level Formulas & Numericals)" },
      { id: "math", name: "📐 Mathematics (Calculus, Trigonometry, Matrices)" },
      { id: "english", name: "📖 English (Comprehension & Grammar)" },
      { id: "raga", name: "🧠 RAGA (Reasoning & General Awareness)" }
    ]
  },
  {
    id: "navy-agniveer",
    name: "Indian Navy Agniveer (SSR & MR)",
    category: "central",
    isBoard: false,
    langMode: "bilingual-hindi",
    subjects: [
      { id: "all", name: "🎯 Computer-Based Examination (CBT) Full Mock" },
      { id: "science", name: "⚡ Science & Physics Fundamentals" },
      { id: "math", name: "📐 Mathematics (10th/12th Level Numerical Ability)" },
      { id: "english", name: "📖 English (Vocabulary, Prepositions, Voice)" },
      { id: "gk", name: "🏛️ General Awareness (Defence, History, Geography)" }
    ]
  },
  {
    id: "banking",
    name: "Banking (IBPS Clerk / PO & SBI Clerk / PO)",
    category: "central",
    isBoard: false,
    langMode: "bilingual-hindi",
    subjects: [
      { id: "all", name: "🎯 Prelims Speed Test (100 Qs Standard)" },
      { id: "quant", name: "📐 Quantitative Aptitude & Speed Math (DI, Simplification)" },
      { id: "reasoning", name: "🧠 Reasoning Ability & High-Level Puzzles" },
      { id: "english", name: "📖 English Language (Reading Comprehension & Cloze Test)" },
      { id: "banking-gk", name: "🏦 Banking Awareness, Monetary Policy & Financial GK" }
    ]
  },

  // 2. STATE POLICE BHARTI EXAMS
  {
    id: "up-police",
    name: "UP Police Constable & Sub-Inspector (SI)",
    category: "police",
    isBoard: false,
    langMode: "bilingual-hindi",
    subjects: [
      { id: "all", name: "🎯 Full Exam Paper (150 Qs Standard - 300 Marks)" },
      { id: "hindi", name: "📖 सामान्य हिन्दी (37 Questions Target - व्याकरण, गद्यांश)" },
      { id: "up-gk", name: "🏛️ सामान्य ज्ञान एवं उत्तर प्रदेश विशेष (UP GK)" },
      { id: "law", name: "⚖️ मूल विधि एवं संविधान (Mool Vidhi, IPC/BNS, Polity)" },
      { id: "math", name: "📐 संख्यात्मक एवं मानसिक योग्यता (Maths)" },
      { id: "reasoning", name: "🧠 मानसिक अभिरुचि, बुद्धिलब्धि एवं तार्किक क्षमता" }
    ]
  },
  {
    id: "bihar-police",
    name: "Bihar Police Constable (CSBC) & Daroga (SI)",
    category: "police",
    isBoard: false,
    langMode: "bilingual-hindi",
    subjects: [
      { id: "all", name: "🎯 Full Exam Paper Mock (100 Qs OMR Pattern)" },
      { id: "gk", name: "🏛️ सामान्य अध्ययन एवं बिहार स्पेशल GK" },
      { id: "science", name: "⚡ सामान्य विज्ञान (भौतिकी, रसायन, जीव विज्ञान)" },
      { id: "hindi", name: "📖 सामान्य हिन्दी (व्याकरण एवं रचना)" },
      { id: "math", name: "📐 गणित (संख्या पद्धति, प्रतिशत, लाभ-हानि)" }
    ]
  },
  {
    id: "delhi-police",
    name: "Delhi Police Constable & Head Constable (Executive)",
    category: "police",
    isBoard: false,
    langMode: "bilingual-hindi",
    subjects: [
      { id: "all", name: "🎯 Full Exam Paper Simulation (100 Qs CBT)" },
      { id: "gk", name: "🏛️ General Knowledge & Current Affairs (50 Qs Target)" },
      { id: "reasoning", name: "🧠 Reasoning Ability (25 Qs)" },
      { id: "math", name: "📐 Numerical Ability (15 Qs)" },
      { id: "computer", name: "💻 कम्प्यूटर ज्ञान (MS Excel, Word, Internet - 10 Qs)" }
    ]
  },
  {
    id: "rajasthan-police",
    name: "Rajasthan Police Constable Bharti",
    category: "police",
    isBoard: false,
    langMode: "bilingual-hindi",
    subjects: [
      { id: "all", name: "🎯 Full Written Exam Mock (150 Qs Level)" },
      { id: "reasoning", name: "🧠 तार्किक योग्यता एवं कम्प्यूटर सामान्य ज्ञान" },
      { id: "raj-gk", name: "🏛️ राजस्थान सामान्य ज्ञान (इतिहास, कला-संस्कृति, भूगोल)" },
      { id: "women-child", name: "⚖️ महिला एवं बाल अपराध सुरक्षा कानून नियम" },
      { id: "gs", name: "⚡ सामान्य विज्ञान एवं समसामयिकी (GS & Current Affairs)" }
    ]
  },
  {
    id: "mp-police",
    name: "MP Police Constable & Sub Inspector",
    category: "police",
    isBoard: false,
    langMode: "bilingual-hindi",
    subjects: [
      { id: "all", name: "🎯 Full Exam Paper Mock (100 Qs Standard)" },
      { id: "mp-gk", name: "🏛️ सामान्य ज्ञान एवं मध्य प्रदेश स्पेशल GK" },
      { id: "reasoning", name: "🧠 बौद्धिक क्षमता एवं मानसिक अभिरुचि" },
      { id: "science", name: "⚡ विज्ञान एवं सरल अंकगणित (Science & Math)" }
    ]
  },
  {
    id: "haryana-police",
    name: "Haryana Police Constable (HSSC)",
    category: "police",
    isBoard: false,
    langMode: "bilingual-hindi",
    subjects: [
      { id: "all", name: "🎯 HSSC CET Police Exam Mock" },
      { id: "har-gk", name: "🏛️ हरियाणा सामान्य ज्ञान एवं करंट अफेयर्स" },
      { id: "agri-animal", name: "🌾 कृषि एवं पशुपालन (Agriculture & Animal Husbandry)" },
      { id: "reasoning", name: "🧠 मानसिक क्षमता एवं तर्कशक्ति" },
      { id: "math", name: "📐 संख्यात्मक योग्यता (Maths)" },
      { id: "computer", name: "💻 बुनियादी कम्प्यूटर ज्ञान" }
    ]
  },
  {
    id: "wb-police",
    name: "West Bengal Police (WBP Constable & Kolkata Police)",
    category: "police",
    isBoard: false,
    langMode: "bilingual-bengali",
    subjects: [
      { id: "all", name: "🎯 Preliminary Written Test Full Mock (বাংলা & English)" },
      { id: "gk", name: "🏛️ General Awareness & West Bengal GK (সাধারণ জ্ঞান)" },
      { id: "math", name: "📐 Elementary Mathematics (পাটিগণিত ও পরিমিতি)" },
      { id: "reasoning", name: "🧠 Reasoning & Logical Analysis (যুক্তিবিচার)" },
      { id: "english", name: "📖 English Language Proficiency (ইংরেজী জ্ঞান)" }
    ]
  },
  {
    id: "maharashtra-police",
    name: "Maharashtra Police Constable Bharti (पोलीस शिपाई)",
    category: "police",
    isBoard: false,
    langMode: "bilingual-marathi",
    subjects: [
      { id: "all", name: "🎯 लेखी परीक्षा संपूर्ण सराव पेपर (100 गुण - मराठी)" },
      { id: "marathi", name: "📖 मराठी व्याकरण (मराठी भाषा, शब्दसंग्रह व व्याकरण)" },
      { id: "math", name: "📐 अंकगणित (अंकगणित व क्लृप्त्या - Mathematics)" },
      { id: "reasoning", name: "🧠 बुद्धिमत्ता चाचणी (तर्कक्षमता व आकलन)" },
      { id: "mah-gk", name: "🏛️ सामान्य ज्ञान व महाराष्ट्र चालू घडामोडी" }
    ]
  },

  // 3. NATIONAL ENTRANCE & HIGHER EDUCATION TESTS
  {
    id: "nta-neet",
    name: "NEET UG 2026 (Medical Entrance)",
    category: "entrance",
    isBoard: false,
    langMode: "bilingual-hindi",
    subjects: [
      { id: "all", name: "🎯 Full Mock Test Simulation (720 Marks Standard)" },
      { id: "biology", name: "🩺 Biology (Botany & Zoology - NCERT Line-by-Line 360 Marks)" },
      { id: "chemistry", name: "🧪 Chemistry (Organic, Inorganic & Physical 180 Marks)" },
      { id: "physics", name: "⚡ Physics (Mechanics, Optics, Modern Physics 180 Marks)" }
    ]
  },
  {
    id: "nta-jee",
    name: "JEE Main & JEE Advanced 2026 (Engineering)",
    category: "entrance",
    isBoard: false,
    langMode: "bilingual-hindi",
    subjects: [
      { id: "all", name: "🎯 Full 300 Marks Simulation (NTA Level)" },
      { id: "physics", name: "⚡ Physics (Kinematics, Electrodynamics, Modern Physics)" },
      { id: "chemistry", name: "🧪 Chemistry (Chemical Bonding, Coordination, Thermodynamics)" },
      { id: "math", name: "📐 Mathematics (Calculus, Coordinate Geometry, Vectors, Algebra)" }
    ]
  },
  {
    id: "nta-cuet",
    name: "NTA CUET UG 2026 (Central Universities)",
    category: "entrance",
    isBoard: false,
    langMode: "bilingual-hindi",
    subjects: [
      { id: "all", name: "🎯 Section III: General Test Full Simulation" },
      { id: "gk", name: "🏛️ General Knowledge, Current Affairs & Static GK" },
      { id: "reasoning", name: "🧠 General Mental Ability & Numerical Reasoning" },
      { id: "math", name: "📐 Quantitative Reasoning (Grade 8 Math)" },
      { id: "language", name: "📖 Section IA: English / Hindi Language Comprehension" }
    ]
  },
  {
    id: "clat-law",
    name: "CLAT (Common Law Admission Test)",
    category: "entrance",
    isBoard: false,
    langMode: "english",
    subjects: [
      { id: "all", name: "🎯 Full 120 Questions CLAT Simulation Mock" },
      { id: "legal", name: "⚖️ Legal Reasoning & Constitutional Principles" },
      { id: "logical", name: "🧠 Logical Reasoning & Critical Thinking" },
      { id: "english", name: "📖 English Language & Reading Passages" },
      { id: "gk", name: "🏛️ Current Affairs including General Knowledge" },
      { id: "quant", name: "📐 Quantitative Techniques & Data Interpretation" }
    ]
  },

  // 4. TEACHING & TET EXAMS / STATE PSCs
  {
    id: "ctet",
    name: "CTET (Central Teacher Eligibility Test - Paper 1 & 2)",
    category: "teaching",
    isBoard: false,
    langMode: "bilingual-hindi",
    subjects: [
      { id: "all", name: "🎯 CTET 150 Questions Master Simulation Mock" },
      { id: "cdp", name: "👶 Child Development & Pedagogy (बाल विकास एवं शिक्षाशास्त्र - 30 Qs)" },
      { id: "evs", name: "🌿 Environmental Studies (पर्यावरण अध्ययन - 30 Qs)" },
      { id: "math", name: "📐 Mathematics & Pedagogy (गणित एवं शिक्षणशास्त्र - 30 Qs)" },
      { id: "hindi", name: "📖 Language I: हिन्दी व्याकरण एवं भाषा शिक्षण" },
      { id: "english", name: "📖 Language II: English Comprehension & Pedagogy" },
      { id: "social", name: "🌍 Social Studies / Science (Paper 2 Special)" }
    ]
  },
  {
    id: "up-tet",
    name: "UP TET & Super TET 2026",
    category: "teaching",
    isBoard: false,
    langMode: "bilingual-hindi",
    subjects: [
      { id: "all", name: "🎯 Primary & Upper Primary Master Mock (150 Qs)" },
      { id: "cdp", name: "👶 बाल मनोविज्ञान एवं शिक्षण कौशल (Child Psychology & Pedagogy)" },
      { id: "hindi", name: "📖 सामान्य हिन्दी (गद्यांश, पद्यांश, व्याकरण)" },
      { id: "math", name: "📐 गणित एवं शिक्षण विधियाँ" },
      { id: "evs", name: "🌿 पर्यावरण एवं सामाजिक अध्ययन (EVS)" },
      { id: "sanskrit", name: "🕉️ संस्कृत भाषा एवं व्याकरण" }
    ]
  },
  {
    id: "bpsc-tre",
    name: "Bihar BPSC TRE (Teacher Recruitment) & BPSC Prelims",
    category: "teaching",
    isBoard: false,
    langMode: "bilingual-hindi",
    subjects: [
      { id: "all", name: "🎯 BPSC 150 Qs General Studies Master Mock" },
      { id: "bihar-special", name: "🌾 बिहार विशेष (इतिहास, भूगोल, अर्थव्यवस्था एवं कला)" },
      { id: "modern-history", name: "🏛️ भारतीय राष्ट्रीय आंदोलन एवं आधुनिक भारत का इतिहास" },
      { id: "science", name: "⚡ सामान्य विज्ञान (भौतिक, रसायन, जीव विज्ञान)" },
      { id: "polity", name: "⚖️ भारतीय राजव्यवस्था एवं संविधान" },
      { id: "math-reasoning", name: "📐 प्राथमिक गणित एवं मानसिक क्षमता परीक्षण" }
    ]
  },
  {
    id: "reet",
    name: "REET (Rajasthan Eligibility Examination for Teachers)",
    category: "teaching",
    isBoard: false,
    langMode: "bilingual-hindi",
    subjects: [
      { id: "all", name: "🎯 Level 1 & Level 2 Full Test (150 Qs Standard)" },
      { id: "cdp", name: "👶 बाल विकास एवं शिक्षण विधियाँ (CDP)" },
      { id: "raj-gk", name: "🏛️ राजस्थान का भूगोल, इतिहास एवं कला संस्कृति" },
      { id: "hindi", name: "📖 भाषा I: हिन्दी" },
      { id: "math", name: "📐 गणित एवं शिक्षण विधियाँ" },
      { id: "evs", name: "🌿 पर्यावरण अध्ययन (Level 1)" }
    ]
  },
  {
    id: "ugc-net",
    name: "UGC NET / CSIR NET 2026",
    category: "teaching",
    isBoard: false,
    langMode: "bilingual-hindi",
    subjects: [
      { id: "all", name: "🎯 Paper-1 General Teaching & Research Aptitude (50 Qs)" },
      { id: "teaching-apt", name: "🎓 Teaching Aptitude & Learner Characteristics" },
      { id: "research-apt", name: "🔬 Research Aptitude (Types, Methods & Ethics)" },
      { id: "higher-edu", name: "🏛️ Higher Education System (Policies, Governance)" },
      { id: "ict", name: "💻 Information & Communication Technology (ICT)" },
      { id: "data-interp", name: "📊 Data Interpretation & Mathematical Reasoning" }
    ]
  },

  // 5. BOARD EXAMS (CLASS 10TH & 12TH) - 20 BOARDS
  {
    id: "board-10th",
    name: "Class 10th Board (मैट्रिक बोर्ड परीक्षा 2026)",
    isBoard: true,
    boards: [
      { id: "cbse", name: "CBSE Board (Central Board of Secondary Education)" },
      { id: "icse", name: "CISCE Board (ICSE / ISC नई दिल्ली)" },
      { id: "upmsp", name: "उत्तर प्रदेश बोर्ड (UPMSP प्रयागराज)" },
      { id: "bseb", name: "बिहार विद्यालय परीक्षा समिति (BSEB पटना)" },
      { id: "maharashtra", name: "महाराष्ट्र राज्य माध्यमिक शिक्षण मंडळ (MSBSHSE पुणे)" },
      { id: "rbse", name: "माध्यमिक शिक्षा बोर्ड राजस्थान (RBSE अजमेर)" },
      { id: "mpbse", name: "मध्य प्रदेश माध्यमिक शिक्षा मंडल (MPBSE भोपाल)" },
      { id: "wb", name: "पश्चिम बंगाल बोर्ड (WBBSE कोलकाता)" },
      { id: "tn", name: "तमिलनाडु स्टेट बोर्ड (TNDGE चेन्नई)" },
      { id: "karnataka", name: "कर्नाटक स्कूल परीक्षा बोर्ड (KSEAB बेंगलुरु)" },
      { id: "gujarat", name: "गुजरात माध्यमिक बोर्ड (GSEB गांधीनगर)" },
      { id: "haryana", name: "हरियाणा विद्यालय शिक्षा बोर्ड (BSEH भिवानी)" },
      { id: "jac", name: "झारखंड अधिविद्य परिषद् (JAC रांची)" },
      { id: "pseb", name: "पंजाब स्कूल शिक्षा बोर्ड (PSEB मोहाली)" },
      { id: "nios", name: "राष्ट्रीय मुक्त विद्यालयी शिक्षण संस्थान (NIOS)" },
      { id: "cgbse", name: "छत्तीसगढ़ माध्यमिक शिक्षा मंडल (CGBSE रायपुर)" },
      { id: "bseodisha", name: "ओडिशा माध्यमिक शिक्षा बोर्ड (BSE Odisha कटक)" },
      { id: "ubse", name: "उत्तराखंड विद्यालयी शिक्षा परिषद् (UBSE रामनगर)" },
      { id: "seba", name: "असम माध्यमिक शिक्षा बोर्ड (SEBA गुवाहाटी)" },
      { id: "bsetelangana", name: "तेलंगाना एवं आंध्र प्रदेश बोर्ड (BSE Telangana / BIEAP)" },
      { id: "hpbose", name: "हिमाचल प्रदेश स्कूल शिक्षा बोर्ड (HPBOSE धर्मशाला)" },
      { id: "jkbose", name: "जम्मू और कश्मीर स्टेट बोर्ड (JKBOSE जम्मू/श्रीनगर)" },
      { id: "kerala", name: "കേരള ഡിഎച്ച്എസ്ഇ (DHSE Kerala तिरुवनंतपुरम)" },
      { id: "gbshse", name: "गोवा माध्यमिक व उच्च माध्यमिक मंडळ (GBSHSE पोरवोरिम)" },
      { id: "bsem", name: "Board of Secondary Education Manipur (BSEM इंफाल)" },
      { id: "mbose", name: "Meghalaya Board of School Education (MBOSE तुरा/शिलांग)" },
      { id: "mbse", name: "Mizoram Board of School Education (MBSE आइजोल)" },
      { id: "nbse", name: "Nagaland Board of School Education (NBSE कोहिमा)" },
      { id: "tbse", name: "ত্রিপুরা মধ্যশিক্ষা পর্ষদ (TBSE अगरतला)" },
      { id: "bseap", name: "ఆంధ్రప్రదేశ్ సెకండరీ బోర్డ్ (BSEAP विजयवाड़ा)" },
      { id: "bsetg", name: "తెలంగాణ ఎగ్జామినేషన్స్ (BSETG हैदराबाद)" }
    ],
    subjects: [
      { id: "all", name: "🎯 10th All-Subject 1-Night Passing Mock" },
      { id: "science", name: "⚡ विज्ञान (Science - Physics, Chem, Bio)" },
      { id: "math", name: "📐 गणित (Mathematics - Quadratic, Trig, Geometry)" },
      { id: "social", name: "🌍 सामाजिक विज्ञान (Social Science)" },
      { id: "hindi", name: "📖 हिन्दी (व्याकरण एवं गद्य-पद्य)" }
    ]
  },
  {
    id: "board-12th-science",
    name: "Class 12th Science Stream (12वीं विज्ञान संकाय)",
    isBoard: true,
    stream: "science",
    boards: [
      { id: "cbse", name: "CBSE Board (Central Board of Secondary Education)" },
      { id: "icse", name: "CISCE Board (ICSE / ISC नई दिल्ली)" },
      { id: "upmsp", name: "उत्तर प्रदेश बोर्ड (UPMSP प्रयागराज)" },
      { id: "bseb", name: "बिहार विद्यालय परीक्षा समिति (BSEB पटना)" },
      { id: "maharashtra", name: "महाराष्ट्र राज्य उच्च माध्यमिक शिक्षण मंडळ (MSBSHSE पुणे)" },
      { id: "rbse", name: "माध्यमिक शिक्षा बोर्ड राजस्थान (RBSE अजमेर)" },
      { id: "mpbse", name: "मध्य प्रदेश माध्यमिक शिक्षा मंडल (MPBSE भोपाल)" },
      { id: "wb", name: "पश्चिम बंगाल उच्च माध्यमिक बोर्ड (WBCHSE कोलकाता)" },
      { id: "tn", name: "तमिलनाडु स्टेट बोर्ड (TNDGE चेन्नई)" },
      { id: "karnataka", name: "कर्नाटक स्कूल परीक्षा बोर्ड (KSEAB बेंगलुरु)" },
      { id: "gujarat", name: "गुजरात उच्च माध्यमिक बोर्ड (GSEB गांधीनगर)" },
      { id: "haryana", name: "हरियाणा विद्यालय शिक्षा बोर्ड (BSEH भिवानी)" },
      { id: "jac", name: "झारखंड अधिविद्य परिषद् (JAC रांची)" },
      { id: "pseb", name: "पंजाब स्कूल शिक्षा बोर्ड (PSEB मोहाली)" },
      { id: "nios", name: "राष्ट्रीय मुक्त विद्यालयी शिक्षण संस्थान (NIOS)" },
      { id: "cgbse", name: "छत्तीसगढ़ माध्यमिक शिक्षा मंडल (CGBSE रायपुर)" },
      { id: "bseodisha", name: "ओडिशा उच्च माध्यमिक शिक्षा परिषद (CHSE Odisha)" },
      { id: "ubse", name: "उत्तराखंड विद्यालयी शिक्षा परिषद् (UBSE रामनगर)" },
      { id: "seba", name: "असम उच्चतर माध्यमिक शिक्षा परिषद (AHSEC गुवाहाटी)" },
      { id: "bsetelangana", name: "तेलंगाना एवं आंध्र प्रदेश बोर्ड (BSE Telangana / BIEAP)" },
      { id: "hpbose", name: "हिमाचल प्रदेश स्कूल शिक्षा बोर्ड (HPBOSE धर्मशाला)" },
      { id: "jkbose", name: "जम्मू और कश्मीर स्टेट बोर्ड (JKBOSE जम्मू/श्रीनगर)" },
      { id: "kerala", name: "കേരള ഡിഎച്ച്എസ്ഇ (DHSE Kerala तिरुवनंतपुरम)" },
      { id: "gbshse", name: "गोवा माध्यमिक व उच्च माध्यमिक मंडळ (GBSHSE पोरवोरिम)" },
      { id: "bsem", name: "Board of Secondary Education Manipur (BSEM इंफाल)" },
      { id: "mbose", name: "Meghalaya Board of School Education (MBOSE तुरा/शिलांग)" },
      { id: "mbse", name: "Mizoram Board of School Education (MBSE आइजोल)" },
      { id: "nbse", name: "Nagaland Board of School Education (NBSE कोहिमा)" },
      { id: "tbse", name: "ত্রিপুরা মধ্যশিক্ষা পর্ষদ (TBSE अगरतला)" },
      { id: "bseap", name: "ఆంధ్రప్రదేశ్ సెకండరీ బోర్డ్ (BSEAP विजयवाड़ा)" },
      { id: "bsetg", name: "తెలంగాణ ఎగ్జామినేషన్స్ (BSETG हैदराबाद)" }
    ],
    subjects: [
      { id: "all", name: "🎯 12th Science Full Simulation Mock (सभी विज्ञान विषय)" },
      { id: "physics", name: "⚡ भौतिक विज्ञान (Physics - Optics, Electromagnetism, Modern Physics)" },
      { id: "chemistry", name: "🧪 रसायन विज्ञान (Chemistry - Organic, Inorganic, Solutions)" },
      { id: "math", name: "📐 गणित (Mathematics - Calculus, Vectors, 3D, Matrices)" },
      { id: "biology", name: "🧬 जीव विज्ञान (Biology - Genetics, Ecology, Biotech)" },
      { id: "hindi", name: "📖 सामान्य हिन्दी (General Hindi)" },
      { id: "english", name: "📖 English Core (Literature & Grammar)" }
    ]
  },
  {
    id: "board-12th-commerce",
    name: "Class 12th Commerce Stream (12वीं वाणिज्य संकाय)",
    isBoard: true,
    stream: "commerce",
    boards: [
      { id: "cbse", name: "CBSE Board (Central Board of Secondary Education)" },
      { id: "icse", name: "CISCE Board (ICSE / ISC नई दिल्ली)" },
      { id: "upmsp", name: "उत्तर प्रदेश बोर्ड (UPMSP प्रयागराज)" },
      { id: "bseb", name: "बिहार विद्यालय परीक्षा समिति (BSEB पटना)" },
      { id: "maharashtra", name: "महाराष्ट्र राज्य उच्च माध्यमिक शिक्षण मंडळ (MSBSHSE पुणे)" },
      { id: "rbse", name: "माध्यमिक शिक्षा बोर्ड राजस्थान (RBSE अजमेर)" },
      { id: "mpbse", name: "मध्य प्रदेश माध्यमिक शिक्षा मंडल (MPBSE भोपाल)" },
      { id: "wb", name: "पश्चिम बंगाल उच्च माध्यमिक बोर्ड (WBCHSE कोलकाता)" },
      { id: "tn", name: "तमिलनाडु स्टेट बोर्ड (TNDGE चेन्नई)" },
      { id: "karnataka", name: "कर्नाटक स्कूल परीक्षा बोर्ड (KSEAB बेंगलुरु)" },
      { id: "gujarat", name: "गुजरात उच्च माध्यमिक बोर्ड (GSEB गांधीनगर)" },
      { id: "haryana", name: "हरियाणा विद्यालय शिक्षा बोर्ड (BSEH भिवानी)" },
      { id: "jac", name: "झारखंड अधिविद्य परिषद् (JAC रांची)" },
      { id: "pseb", name: "पंजाब स्कूल शिक्षा बोर्ड (PSEB मोहाली)" },
      { id: "nios", name: "राष्ट्रीय मुक्त विद्यालयी शिक्षण संस्थान (NIOS)" },
      { id: "cgbse", name: "छत्तीसगढ़ माध्यमिक शिक्षा मंडल (CGBSE रायपुर)" },
      { id: "bseodisha", name: "ओडिशा उच्च माध्यमिक शिक्षा परिषद (CHSE Odisha)" },
      { id: "ubse", name: "उत्तराखंड विद्यालयी शिक्षा परिषद् (UBSE रामनगर)" },
      { id: "seba", name: "असम उच्चतर माध्यमिक शिक्षा परिषद (AHSEC गुवाहाटी)" },
      { id: "bsetelangana", name: "तेलंगाना एवं आंध्र प्रदेश बोर्ड (BSE Telangana / BIEAP)" },
      { id: "hpbose", name: "हिमाचल प्रदेश स्कूल शिक्षा बोर्ड (HPBOSE धर्मशाला)" },
      { id: "jkbose", name: "जम्मू और कश्मीर स्टेट बोर्ड (JKBOSE जम्मू/श्रीनगर)" },
      { id: "kerala", name: "കേരള ഡിഎച്ച്എസ്ഇ (DHSE Kerala तिरुवनंतपुरम)" },
      { id: "gbshse", name: "गोवा माध्यमिक व उच्च माध्यमिक मंडळ (GBSHSE पोरवोरिम)" },
      { id: "bsem", name: "Board of Secondary Education Manipur (BSEM इंफाल)" },
      { id: "mbose", name: "Meghalaya Board of School Education (MBOSE तुरा/शिलांग)" },
      { id: "mbse", name: "Mizoram Board of School Education (MBSE आइजोल)" },
      { id: "nbse", name: "Nagaland Board of School Education (NBSE कोहिमा)" },
      { id: "tbse", name: "ত্রিপুরা মধ্যশিক্ষা পর্ষদ (TBSE अगरतला)" },
      { id: "bseap", name: "ఆంధ్రప్రదేశ్ సెకండరీ బోర్డ్ (BSEAP विजयवाड़ा)" },
      { id: "bsetg", name: "తెలంగాణ ఎగ్జామినేషన్స్ (BSETG हैदराबाद)" }
    ],
    subjects: [
      { id: "all", name: "🎯 12th Commerce Full Simulation Mock (सभी वाणिज्य विषय)" },
      { id: "accountancy", name: "📊 लेखाशास्त्र (Accountancy - Partnership, Share Capital, Cash Flow)" },
      { id: "business", name: "🏢 व्यावसायिक अध्ययन (Business Studies - Management, Marketing, Finance)" },
      { id: "economics", name: "📈 अर्थशास्त्र (Economics - Macroeconomics & Indian Economy)" },
      { id: "entrepreneurship", name: "💡 उद्यमिता एवं व्यावसायिक गणित (Entrepreneurship)" },
      { id: "hindi", name: "📖 सामान्य हिन्दी (General Hindi)" },
      { id: "english", name: "📖 English Core (Literature & Grammar)" }
    ]
  },
  {
    id: "board-12th-arts",
    name: "Class 12th Arts Stream (12वीं कला संकाय)",
    isBoard: true,
    stream: "arts",
    boards: [
      { id: "cbse", name: "CBSE Board (Central Board of Secondary Education)" },
      { id: "icse", name: "CISCE Board (ICSE / ISC नई दिल्ली)" },
      { id: "upmsp", name: "उत्तर प्रदेश बोर्ड (UPMSP प्रयागराज)" },
      { id: "bseb", name: "बिहार विद्यालय परीक्षा समिति (BSEB पटना)" },
      { id: "maharashtra", name: "महाराष्ट्र राज्य उच्च माध्यमिक शिक्षण मंडळ (MSBSHSE पुणे)" },
      { id: "rbse", name: "माध्यमिक शिक्षा बोर्ड राजस्थान (RBSE अजमेर)" },
      { id: "mpbse", name: "मध्य प्रदेश माध्यमिक शिक्षा मंडल (MPBSE भोपाल)" },
      { id: "wb", name: "पश्चिम बंगाल उच्च माध्यमिक बोर्ड (WBCHSE कोलकाता)" },
      { id: "tn", name: "तमिलनाडु स्टेट बोर्ड (TNDGE चेन्नई)" },
      { id: "karnataka", name: "कर्नाटक स्कूल परीक्षा बोर्ड (KSEAB बेंगलुरु)" },
      { id: "gujarat", name: "गुजरात उच्च माध्यमिक बोर्ड (GSEB गांधीनगर)" },
      { id: "haryana", name: "हरियाणा विद्यालय शिक्षा बोर्ड (BSEH भिवानी)" },
      { id: "jac", name: "झारखंड अधिविद्य परिषद् (JAC रांची)" },
      { id: "pseb", name: "पंजाब स्कूल शिक्षा बोर्ड (PSEB मोहाली)" },
      { id: "nios", name: "राष्ट्रीय मुक्त विद्यालयी शिक्षण संस्थान (NIOS)" },
      { id: "cgbse", name: "छत्तीसगढ़ माध्यमिक शिक्षा मंडल (CGBSE रायपुर)" },
      { id: "bseodisha", name: "ओडिशा उच्च माध्यमिक शिक्षा परिषद (CHSE Odisha)" },
      { id: "ubse", name: "उत्तराखंड विद्यालयी शिक्षा परिषद् (UBSE रामनगर)" },
      { id: "seba", name: "असम उच्चतर माध्यमिक शिक्षा परिषद (AHSEC गुवाहाटी)" },
      { id: "bsetelangana", name: "तेलंगाना एवं आंध्र प्रदेश बोर्ड (BSE Telangana / BIEAP)" },
      { id: "hpbose", name: "हिमाचल प्रदेश स्कूल शिक्षा बोर्ड (HPBOSE धर्मशाला)" },
      { id: "jkbose", name: "जम्मू और कश्मीर स्टेट बोर्ड (JKBOSE जम्मू/श्रीनगर)" },
      { id: "kerala", name: "കേരള ഡിഎച്ച്എസ്ഇ (DHSE Kerala तिरुवनंतपुरम)" },
      { id: "gbshse", name: "गोवा माध्यमिक व उच्च माध्यमिक मंडळ (GBSHSE पोरवोरिम)" },
      { id: "bsem", name: "Board of Secondary Education Manipur (BSEM इंफाल)" },
      { id: "mbose", name: "Meghalaya Board of School Education (MBOSE तुरा/शिलांग)" },
      { id: "mbse", name: "Mizoram Board of School Education (MBSE आइजोल)" },
      { id: "nbse", name: "Nagaland Board of School Education (NBSE कोहिमा)" },
      { id: "tbse", name: "ত্রিপুরা মধ্যশিক্ষা পর্ষদ (TBSE अगरतला)" },
      { id: "bseap", name: "ఆంధ్రప్రదేశ్ సెకండరీ బోర్డ్ (BSEAP विजयवाड़ा)" },
      { id: "bsetg", name: "తెలంగాణ ఎగ్జామినేషన్స్ (BSETG हैदराबाद)" }
    ],
    subjects: [
      { id: "all", name: "🎯 12th Arts Full Simulation Mock (सभी कला विषय)" },
      { id: "history", name: "🏛️ इतिहास (History - Ancient, Medieval, Modern)" },
      { id: "polity", name: "⚖️ राजनीति विज्ञान (Political Science - Constitution & Global Politics)" },
      { id: "geography", name: "🗺️ भूगोल (Geography - Human Geography & Resources)" },
      { id: "economics", name: "📈 अर्थशास्त्र (Economics - Micro & Macro Economics)" },
      { id: "sociology", name: "👥 समाजशास्त्र (Sociology - Indian Society & Social Change)" },
      { id: "hindi", name: "📖 हिन्दी साहित्य / सामान्य हिन्दी (Hindi Literature)" },
      { id: "english", name: "📖 English Core (Literature & Grammar)" }
    ]
  },

  // 6. ALL-INDIA MASTER MIX
  {
    id: "all-india-mix",
    name: "All-India Competition Master Mix Mock",
    category: "master",
    isBoard: false,
    langMode: "bilingual-hindi",
    subjects: [
      { id: "all", name: "🎯 100 Questions All-India Competition Mix" },
      { id: "gk", name: "🏛️ General Knowledge & 10-Year PYQ" },
      { id: "science", name: "⚡ General Science High-Yield" },
      { id: "math", name: "📐 Mathematics & Speed Calculation" },
      { id: "reasoning", name: "🧠 Reasoning Ability & Problem Solving" },
      { id: "hindi", name: "📖 सामान्य हिन्दी" },
      { id: "english", name: "📖 General English" }
    ]
  }
];

// Curated Master Question Repository
const MASTER_QUESTIONS = [];

function shuffleArray(arr) {
  for (let i = arr.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1));
    [arr[i], arr[j]] = [arr[j], arr[i]];
  }
  return arr;
}

// ================= 20 MAJOR INDIAN BOARDS METADATA & MULTILINGUAL QUIZ ENGINE =================
const BOARD_METADATA = {
  cbse: { id: "cbse", name: "CBSE Board", fullName: "Central Board of Secondary Education (CBSE)", langMode: "english", nativeLangId: "hindi", nativeLangName: "Hindi Course-A / Course-B" },
  icse: { id: "icse", name: "CISCE (ICSE/ISC)", fullName: "Council for the Indian School Certificate Examinations", langMode: "english", nativeLangId: "hindi", nativeLangName: "Hindi Literature" },
  upmsp: { id: "upmsp", name: "UP Board (UPMSP)", fullName: "उत्तर प्रदेश माध्यमिक शिक्षा परिषद् (UPMSP प्रयागराज)", langMode: "bilingual-hindi", nativeLangId: "hindi", nativeLangName: "सामान्य हिन्दी" },
  bseb: { id: "bseb", name: "Bihar Board (BSEB)", fullName: "बिहार विद्यालय परीक्षा समिति (BSEB पटना)", langMode: "bilingual-hindi", nativeLangId: "hindi", nativeLangName: "राष्ट्रभाषा हिन्दी" },
  maharashtra: { id: "maharashtra", name: "Maharashtra Board (MSBSHSE)", fullName: "महाराष्ट्र राज्य माध्यमिक व उच्च माध्यमिक शिक्षण मंडळ (पुणे)", langMode: "bilingual-marathi", nativeLangId: "marathi", nativeLangName: "मराठी भाषा व साहित्य (Marathi)" },
  rbse: { id: "rbse", name: "Rajasthan Board (RBSE)", fullName: "माध्यमिक शिक्षा बोर्ड राजस्थान (RBSE अजमेर)", langMode: "bilingual-hindi", nativeLangId: "hindi", nativeLangName: "अनिवार्य हिन्दी" },
  mpbse: { id: "mpbse", name: "MP Board (MPBSE)", fullName: "मध्य प्रदेश माध्यमिक शिक्षा मंडल (MPBSE भोपाल)", langMode: "bilingual-hindi", nativeLangId: "hindi", nativeLangName: "सामान्य हिन्दी" },
  wb: { id: "wb", name: "West Bengal Board (WBBSE)", fullName: "পশ্চিমবঙ্গ মধ্যশিক্ষা পর্ষদ (WBBSE কলকাতা)", langMode: "bilingual-bengali", nativeLangId: "bengali", nativeLangName: "বাংলা সাহিত্য ও ব্যাকরণ (Bengali)" },
  tn: { id: "tn", name: "Tamil Nadu Board (TNDGE)", fullName: "தமிழ்நாடு அரசு தேர்வுகள் இயக்ககம் (TNDGE சென்னை)", langMode: "bilingual-tamil", nativeLangId: "tamil", nativeLangName: "தமிழ் மொழி மற்றும் இலக்கியம் (Tamil)" },
  karnataka: { id: "karnataka", name: "Karnataka Board (KSEAB)", fullName: "ಕರ್ನಾಟಕ ಶಾಲಾ ಪರೀಕ್ಷೆ ಮತ್ತು ಮೌಲ್ಯನಿರ್ಣಯ ಮಂಡಲಿ (KSEAB)", langMode: "bilingual-kannada", nativeLangId: "kannada", nativeLangName: "ಕನ್ನಡ ಭಾಷೆ ಮತ್ತು ಸಾಹಿತ್ಯ (Kannada)" },
  gujarat: { id: "gujarat", name: "Gujarat Board (GSEB)", fullName: "ગુજરાત માધ્યમિક અને ઉચ્ચતર માધ્યમિક શિક્ષણ બોર્ડ (GSEB)", langMode: "bilingual-gujarati", nativeLangId: "gujarati", nativeLangName: "ગુજરાતી ભાષા અને વ્યાકરણ (Gujarati)" },
  haryana: { id: "haryana", name: "Haryana Board (BSEH)", fullName: "हरियाणा विद्यालय शिक्षा बोर्ड (BSEH भिवानी)", langMode: "bilingual-hindi", nativeLangId: "hindi", nativeLangName: "हिन्दी (अनिवार्य)" },
  jac: { id: "jac", name: "Jharkhand Board (JAC)", fullName: "झारखंड अधिविद्य परिषद् (JAC रांची)", langMode: "bilingual-hindi", nativeLangId: "hindi", nativeLangName: "हिन्दी (मातृभाषा)" },
  pseb: { id: "pseb", name: "Punjab Board (PSEB)", fullName: "ਪੰਜਾਬ ਸਕੂਲ ਸਿੱਖਿਆ ਬੋਰਡ (PSEB ਮੋਹਾਲੀ)", langMode: "bilingual-punjabi", nativeLangId: "punjabi", nativeLangName: "ਪੰਜਾਬੀ ਲਾਜ਼ਮੀ (Punjabi)" },
  nios: { id: "nios", name: "NIOS Board", fullName: "राष्ट्रीय मुक्त विद्यालयी शिक्षण संस्थान (NIOS)", langMode: "english", nativeLangId: "hindi", nativeLangName: "Hindi Core" },
  cgbse: { id: "cgbse", name: "Chhattisgarh Board (CGBSE)", fullName: "छत्तीसगढ़ माध्यमिक शिक्षा मंडल (CGBSE रायपुर)", langMode: "bilingual-hindi", nativeLangId: "hindi", nativeLangName: "हिन्दी विशिष्ट" },
  bseodisha: { id: "bseodisha", name: "Odisha Board (BSE Odisha)", fullName: "ମାଧ୍ୟମିକ ଶିକ୍ଷା ବୋର୍ଡ, ଓଡ଼ିଶା (BSE Odisha କଟକ)", langMode: "bilingual-odia", nativeLangId: "odia", nativeLangName: "ମାତୃଭାଷା ଓଡ଼ିଆ (Odia)" },
  ubse: { id: "ubse", name: "Uttarakhand Board (UBSE)", fullName: "उत्तराखंड विद्यालयी शिक्षा परिषद् (UBSE रामनगर)", langMode: "bilingual-hindi", nativeLangId: "hindi", nativeLangName: "सामान्य हिन्दी" },
  seba: { id: "seba", name: "Assam Board (SEBA/AHSEC)", fullName: "অসম মাধ্যমিক শিক্ষা পৰিষদ (SEBA গুৱাহাটী)", langMode: "bilingual-assamese", nativeLangId: "assamese", nativeLangName: "অসমীয়া ভাষা আৰু সাহিত্য (Assamese)" },
  bsetelangana: { id: "bsetelangana", name: "Telangana & AP Board (BSE Telangana / BIEAP)", fullName: "తెలంగాణ & ఆంధ్రప్రదేశ్ బోర్డ్ ఆఫ్ సెకండరీ ఎడ్యుకేషన్", langMode: "bilingual-telugu", nativeLangId: "telugu", nativeLangName: "తెలుగు ప్రథమ భాష (Telugu)" },
  hpbose: { id: "hpbose", name: "HPBOSE (Himachal)", fullName: "हिमाचल प्रदेश स्कूल शिक्षा बोर्ड (HPBOSE धर्मशाला)", langMode: "bilingual-hindi", nativeLangId: "hindi", nativeLangName: "अनिवार्य हिन्दी" },
  jkbose: { id: "jkbose", name: "JKBOSE (J&K)", fullName: "जम्मू और कश्मीर स्टेट बोर्ड ऑफ स्कूल एजुकेशन (JKBOSE)", langMode: "bilingual-urdu", nativeLangId: "urdu", nativeLangName: "اردو لازمی (Urdu) / Hindi" },
  kerala: { id: "kerala", name: "Kerala Board (DHSE)", fullName: "കേരള ഡിഎച്ച്എസ്ഇ (DHSE Kerala തിരുവനന്തപുരം)", langMode: "bilingual-malayalam", nativeLangId: "malayalam", nativeLangName: "മലയാളം സാഹിത്യം (Malayalam)" },
  gbshse: { id: "gbshse", name: "Goa Board (GBSHSE)", fullName: "गोवा माध्यमिक व उच्च माध्यमिक शिक्षण मंडळ (GBSHSE)", langMode: "english", nativeLangId: "konkani", nativeLangName: "कोंकणी / English" },
  bsem: { id: "bsem", name: "Manipur Board (BSEM)", fullName: "Board of Secondary Education Manipur (BSEM)", langMode: "english", nativeLangId: "english", nativeLangName: "General English" },
  mbose: { id: "mbose", name: "Meghalaya Board (MBOSE)", fullName: "Meghalaya Board of School Education (MBOSE)", langMode: "english", nativeLangId: "english", nativeLangName: "General English" },
  mbse: { id: "mbse", name: "Mizoram Board (MBSE)", fullName: "Mizoram Board of School Education (MBSE)", langMode: "english", nativeLangId: "english", nativeLangName: "General English" },
  nbse: { id: "nbse", name: "Nagaland Board (NBSE)", fullName: "Nagaland Board of School Education (NBSE)", langMode: "english", nativeLangId: "english", nativeLangName: "General English" },
  tbse: { id: "tbse", name: "Tripura Board (TBSE)", fullName: "ত্রিপুরা মধ্যশিক্ষা পর্ষদ (TBSE আগরতলা)", langMode: "bilingual-bengali", nativeLangId: "bengali", nativeLangName: "বাংলা সাহিত্য (Bengali)" },
  bseap: { id: "bseap", name: "Andhra Pradesh Board (BSEAP)", fullName: "ఆంధ్రప్రదేశ్ సెకండరీ ఎడ్యుకేషన్ బోర్డ్ (BSEAP)", langMode: "bilingual-telugu", nativeLangId: "telugu", nativeLangName: "తెలుగు ప్రథమ భాష (Telugu)" },
  bsetg: { id: "bsetg", name: "Telangana Board (BSETG)", fullName: "తెలంగాణ డైరెక్టరేట్ ఆఫ్ గవర్నమెంట్ ఎగ్జామినేషన్స్ (BSETG)", langMode: "bilingual-telugu", nativeLangId: "telugu", nativeLangName: "తెలుగు ప్రథమ భాష (Telugu)" }
};

// Returns full academic subject roster for any given board & class
function getSubjectsForBoard(examId = "board-10th", boardId = "bseb") {
  const b = BOARD_METADATA[boardId] || BOARD_METADATA["bseb"];
  
  if (examId === "board-10th") {
    const list = [
      { id: "all", name: `🎯 10th All-Subject Simulation (सभी विषय एक साथ - ${b.name})` },
      { id: "science", name: "⚡ विज्ञान (Science - Physics, Chem, Bio)" },
      { id: "math", name: "📐 गणित (Mathematics - Algebra, Geom, Trig)" },
      { id: "social", name: "🌍 सामाजिक विज्ञान (Social Science - Hist, Civ, Geog, Eco)" },
      { id: "english", name: "📖 English Language & Literature" }
    ];
    if (b.nativeLangId === "hindi") {
      list.push({ id: "hindi", name: `📜 ${b.nativeLangName}` });
      list.push({ id: "sanskrit", name: "🕉️ संस्कृत (Sanskrit)" });
    } else {
      list.push({ id: b.nativeLangId, name: `📜 ${b.nativeLangName}` });
      list.push({ id: "hindi", name: "📜 द्वितीय भाषा हिन्दी (Second Language Hindi)" });
    }
    return list;
  }

  // 12th Science Stream
  if (examId === "board-12th-science" || examId === "board-12th") {
    const list = [
      { id: "all", name: `🎯 12th Science Stream Full Mock (${b.name})` },
      { id: "physics", name: "⚡ भौतिक विज्ञान (Physics - Optics, Electromagnetism, Modern Physics)" },
      { id: "chemistry", name: "🧪 रसायन विज्ञान (Chemistry - Organic, Inorganic, Solutions)" },
      { id: "math", name: "📐 गणित (Mathematics - Calculus, Vectors, 3D, Matrices)" },
      { id: "biology", name: "🧬 जीव विज्ञान (Biology - Genetics, Ecology, Biotech)" },
      { id: "english", name: "📖 English Core (Writing & Literature)" }
    ];
    if (b.nativeLangId === "hindi") {
      list.push({ id: "hindi", name: `📜 ${b.nativeLangName}` });
      list.push({ id: "sanskrit", name: "🕉️ संस्कृत (Sanskrit)" });
    } else {
      list.push({ id: b.nativeLangId, name: `📜 ${b.nativeLangName}` });
      list.push({ id: "hindi", name: "📜 सामान्य हिन्दी" });
    }
    return list;
  }

  // 12th Commerce Stream
  if (examId === "board-12th-commerce") {
    const list = [
      { id: "all", name: `🎯 12th Commerce Stream Full Mock (${b.name})` },
      { id: "accountancy", name: "📊 लेखाशास्त्र (Accountancy - Partnership, Shares, Cash Flow)" },
      { id: "business", name: "🏢 व्यावसायिक अध्ययन (Business Studies - Management, Marketing, Finance)" },
      { id: "economics", name: "📈 अर्थशास्त्र (Economics - Macroeconomics & Indian Economy)" },
      { id: "entrepreneurship", name: "💡 उद्यमिता एवं व्यावसायिक गणित (Entrepreneurship)" },
      { id: "english", name: "📖 English Core (Writing & Literature)" }
    ];
    if (b.nativeLangId === "hindi") {
      list.push({ id: "hindi", name: `📜 ${b.nativeLangName}` });
    } else {
      list.push({ id: b.nativeLangId, name: `📜 ${b.nativeLangName}` });
      list.push({ id: "hindi", name: "📜 सामान्य हिन्दी" });
    }
    return list;
  }

  // 12th Arts Stream
  if (examId === "board-12th-arts") {
    const list = [
      { id: "all", name: `🎯 12th Arts Stream Full Mock (${b.name})` },
      { id: "history", name: "🏛️ इतिहास (History - Ancient, Medieval, Modern)" },
      { id: "polity", name: "⚖️ राजनीति विज्ञान (Political Science - Constitution & Global Politics)" },
      { id: "geography", name: "🗺️ भूगोल (Geography - Human Geography & Resources)" },
      { id: "economics", name: "📈 अर्थशास्त्र (Economics - Micro & Macro Economics)" },
      { id: "sociology", name: "👥 समाजशास्त्र (Sociology - Indian Society & Social Change)" },
      { id: "english", name: "📖 English Core (Writing & Literature)" }
    ];
    if (b.nativeLangId === "hindi") {
      list.push({ id: "hindi", name: `📜 ${b.nativeLangName}` });
    } else {
      list.push({ id: b.nativeLangId, name: `📜 ${b.nativeLangName}` });
      list.push({ id: "hindi", name: "📜 हिन्दी साहित्य" });
    }
    return list;
  }

  return [];
}

// Multilingual Blueprint Matrix for Live Quiz
const CLIENT_BLUEPRINTS = [];

function shuffleArray(arr) {
  for (let i = arr.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1));
    [arr[i], arr[j]] = [arr[j], arr[i]];
  }
  return arr;
}

function getSubjectDisplayName(subjectKey = "") {
  const map = {
    math: "📐 गणित (Mathematics)",
    quant: "📐 Quantitative Aptitude",
    science: "⚡ विज्ञान (General Science)",
    physics: "⚡ भौतिक विज्ञान (Physics)",
    chemistry: "🧪 रसायन विज्ञान (Chemistry)",
    biology: "🧬 जीव विज्ञान (Biology)",
    social: "🌍 सामाजिक विज्ञान (Social Science)",
    history: "🏛️ इतिहास (History)",
    polity: "⚖️ राजनीति विज्ञान (Polity & Constitution)",
    geography: "🗺️ भूगोल (Geography)",
    economics: "📈 अर्थशास्त्र (Economics)",
    accountancy: "📊 लेखाशास्त्र (Accountancy)",
    business: "🏢 व्यावसायिक अध्ययन (Business Studies)",
    entrepreneurship: "💡 उद्यमिता (Entrepreneurship)",
    sociology: "👥 समाजशास्त्र (Sociology)",
    hindi: "📖 सामान्य हिन्दी (Hindi)",
    english: "📖 General English",
    marathi: "📖 मराठी भाषा व साहित्य (Marathi)",
    bengali: "📖 বাংলা ভাষা ও সাহিত্য (Bengali)",
    tamil: "📖 தமிழ் மொழி மற்றும் இலக்கியம் (Tamil)",
    telugu: "📖 తెలుగు భాష మరియు సాహిత్యం (Telugu)",
    gujarati: "📖 ગુજરાતી ભાષા અને સાહિત્ય (Gujarati)",
    punjabi: "📖 ਪੰਜਾਬੀ ਭਾਸ਼ਾ ਅਤੇ ਸਾਹਿਤ (Punjabi)",
    urdu: "📖 اردو زبان و ادب (Urdu)",
    reasoning: "🧠 तर्कशक्ति (Reasoning Ability)",
    gk: "🏛️ सामान्य ज्ञान (GK & Current Affairs)",
    tech: "🛠️ Basic Science & Engineering"
  };
  return map[subjectKey.toLowerCase()] || (subjectKey ? subjectKey.toUpperCase() : "General Target");
}

const REGIONAL_LANGUAGE_BANKS = { marathi: [], bengali: [], tamil: [] };

function getHighYieldVault() {
  if (typeof window !== 'undefined') {
    return {
      // 10th Core Banks
      hindi: window.HIGH_YIELD_HINDI_BANK || (typeof HIGH_YIELD_HINDI_BANK !== 'undefined' ? HIGH_YIELD_HINDI_BANK : []),
      math: window.HIGH_YIELD_MATH_BANK || (typeof HIGH_YIELD_MATH_BANK !== 'undefined' ? HIGH_YIELD_MATH_BANK : []),
      science: window.HIGH_YIELD_SCIENCE_BANK || (typeof HIGH_YIELD_SCIENCE_BANK !== 'undefined' ? HIGH_YIELD_SCIENCE_BANK : []),
      social: window.HIGH_YIELD_SOCIAL_BANK || (typeof HIGH_YIELD_SOCIAL_BANK !== 'undefined' ? HIGH_YIELD_SOCIAL_BANK : []),
      english: window.HIGH_YIELD_ENGLISH_BANK || (typeof HIGH_YIELD_ENGLISH_BANK !== 'undefined' ? HIGH_YIELD_ENGLISH_BANK : []),
      sanskrit: window.HIGH_YIELD_SANSKRIT_BANK || (typeof HIGH_YIELD_SANSKRIT_BANK !== 'undefined' ? HIGH_YIELD_SANSKRIT_BANK : []),
      // Regional Language Banks
      marathi: REGIONAL_LANGUAGE_BANKS.marathi || [],
      bengali: REGIONAL_LANGUAGE_BANKS.bengali || [],
      tamil: REGIONAL_LANGUAGE_BANKS.tamil || [],
      // 12th Stream-Specific Banks
      physics: window.CLASS12_PHYSICS_BANK || (typeof CLASS12_PHYSICS_BANK !== 'undefined' ? CLASS12_PHYSICS_BANK : []),
      chemistry: window.CLASS12_CHEMISTRY_BANK || (typeof CLASS12_CHEMISTRY_BANK !== 'undefined' ? CLASS12_CHEMISTRY_BANK : []),
      biology: window.CLASS12_BIOLOGY_BANK || (typeof CLASS12_BIOLOGY_BANK !== 'undefined' ? CLASS12_BIOLOGY_BANK : []),
      math12: window.CLASS12_MATH_BANK || (typeof CLASS12_MATH_BANK !== 'undefined' ? CLASS12_MATH_BANK : []),
      accountancy: window.CLASS12_ACCOUNTANCY_BANK || (typeof CLASS12_ACCOUNTANCY_BANK !== 'undefined' ? CLASS12_ACCOUNTANCY_BANK : []),
      business: window.CLASS12_BUSINESS_BANK || (typeof CLASS12_BUSINESS_BANK !== 'undefined' ? CLASS12_BUSINESS_BANK : []),
      economics: window.CLASS12_ECONOMICS_BANK || (typeof CLASS12_ECONOMICS_BANK !== 'undefined' ? CLASS12_ECONOMICS_BANK : []),
      history: window.CLASS12_HISTORY_BANK || (typeof CLASS12_HISTORY_BANK !== 'undefined' ? CLASS12_HISTORY_BANK : []),
      polity: window.CLASS12_POLITY_BANK || (typeof CLASS12_POLITY_BANK !== 'undefined' ? CLASS12_POLITY_BANK : []),
      geography: window.CLASS12_GEOGRAPHY_BANK || (typeof CLASS12_GEOGRAPHY_BANK !== 'undefined' ? CLASS12_GEOGRAPHY_BANK : []),
      // Competitive Banks
      reasoning: window.COMPETITIVE_REASONING_BANK || (typeof COMPETITIVE_REASONING_BANK !== 'undefined' ? COMPETITIVE_REASONING_BANK : []),
      compMath: window.COMPETITIVE_MATH_BANK || (typeof COMPETITIVE_MATH_BANK !== 'undefined' ? COMPETITIVE_MATH_BANK : []),
      compLaw: window.UP_POLICE_LAW_SPECIAL_BANK || (typeof UP_POLICE_LAW_SPECIAL_BANK !== 'undefined' ? UP_POLICE_LAW_SPECIAL_BANK : []),
      compTech: window.RAILWAY_SCIENCE_TECH_BANK || (typeof RAILWAY_SCIENCE_TECH_BANK !== 'undefined' ? RAILWAY_SCIENCE_TECH_BANK : []),
      compGk: window.COMPETITIVE_GK_GS_BANK || (typeof COMPETITIVE_GK_GS_BANK !== 'undefined' ? COMPETITIVE_GK_GS_BANK : [])
    };
  }
  if (typeof require !== 'undefined') {
    let hy10 = {}, hyComp = {}, hy12 = {};
    try { hy10 = require('./master-high-yield-bank'); } catch (e) {
      try { hy10 = require('./public/js/master-high-yield-bank'); } catch (e2) {}
    }
    try { hyComp = require('./master-competitive-bank'); } catch (e) {
      try { hyComp = require('./public/js/master-competitive-bank'); } catch (e2) {}
    }
    try { hy12 = require('./master-class12-bank'); } catch (e) {
      try { hy12 = require('./public/js/master-class12-bank'); } catch (e2) {}
    }
    return {
      hindi: hy10.HIGH_YIELD_HINDI_BANK || [],
      math: hy10.HIGH_YIELD_MATH_BANK || [],
      science: hy10.HIGH_YIELD_SCIENCE_BANK || [],
      social: hy10.HIGH_YIELD_SOCIAL_BANK || [],
      english: hy10.HIGH_YIELD_ENGLISH_BANK || [],
      sanskrit: hy10.HIGH_YIELD_SANSKRIT_BANK || [],
      physics: hy12.CLASS12_PHYSICS_BANK || [],
      chemistry: hy12.CLASS12_CHEMISTRY_BANK || [],
      biology: hy12.CLASS12_BIOLOGY_BANK || [],
      math12: hy12.CLASS12_MATH_BANK || [],
      accountancy: hy12.CLASS12_ACCOUNTANCY_BANK || [],
      business: hy12.CLASS12_BUSINESS_BANK || [],
      economics: hy12.CLASS12_ECONOMICS_BANK || [],
      history: hy12.CLASS12_HISTORY_BANK || [],
      polity: hy12.CLASS12_POLITY_BANK || [],
      geography: hy12.CLASS12_GEOGRAPHY_BANK || [],
      reasoning: hyComp.COMPETITIVE_REASONING_BANK || [],
      compMath: hyComp.COMPETITIVE_MATH_BANK || [],
      compLaw: hyComp.UP_POLICE_LAW_SPECIAL_BANK || [],
      compTech: hyComp.RAILWAY_SCIENCE_TECH_BANK || [],
      compGk: hyComp.COMPETITIVE_GK_GS_BANK || []
    };
  }
  return {};
}

// Generate fully localized questions for any of the 20 Indian Boards
// Guarantees zero repetition for tests up to 80 questions and strict subject isolation (Hindi only loads Hindi)
function getBoardLocalizedQuestions(boardId = "bseb", classLevel = "10th", subjectId = "all", requestedCount = 30, stream = "science") {
  const b = BOARD_METADATA[boardId] || BOARD_METADATA["bseb"];
  const langMode = b.langMode || "bilingual-hindi";
  const normSub = (subjectId || 'all').toLowerCase();

  // If in Node.js environment, load authentic questions directly from inventory loader for complete fidelity
  if (typeof require !== 'undefined') {
    try {
      let invLoader = null;
      try { invLoader = require('./services/subject-inventory-loader'); } catch (e1) {
        try { invLoader = require('../services/subject-inventory-loader'); } catch (e2) {
          try { invLoader = require('../../services/subject-inventory-loader'); } catch (e3) {}
        }
      }
      if (invLoader && invLoader.getCompleteSubjectInventory) {
        const inv = invLoader.getCompleteSubjectInventory(subjectId, {
          boardId,
          is12th: classLevel === '12th',
          targetClass: classLevel,
          langMode
        });
        if (inv && inv.length > 0) {
          return inv.slice(0, requestedCount).map((item, idx) => ({
            id: `${b.id}-${classLevel}-${subjectId}-${idx + 1}`,
            uniqueKey: `${b.id}-${classLevel}-${idx + 1}-${Date.now()}-${Math.random().toString(36).substring(2, 6)}`,
            examTags: [classLevel === "12th" ? `board-12th-${stream}` : "board-10th"],
            subjectTags: [subjectId],
            subjectName: getSubjectDisplayName(subjectId),
            q: item.q,
            options: [...item.options],
            correct: item.correct !== undefined ? item.correct : 0,
            ans: item.ans,
            explanation: item.explanation || item.exp,
            topic: `${item.topic || subjectId} (${b.name})`,
            boardTag: b.name
          }));
        }
      }
    } catch (e) {}
  }

  const vault = getHighYieldVault();

  const formatHyItem = (item, subKey, idx) => ({
    id: `${b.id}-${classLevel}-${subKey}-${idx + 1}`,
    uniqueKey: `${b.id}-${classLevel}-${subKey}-${idx + 1}-${Date.now()}-${Math.random().toString(36).substring(2, 6)}`,
    examTags: [classLevel === "12th" ? `board-12th-${stream}` : "board-10th"],
    subjectTags: [subKey],
    subjectName: getSubjectDisplayName(subKey),
    q: item.q,
    options: [...item.options],
    correct: item.correct !== undefined ? item.correct : 0,
    ans: item.ans,
    explanation: item.exp || item.explanation,
    topic: `${item.topic} (${b.name})`,
    boardTag: b.name
  });

  // 1. STRICT SUBJECT-SPECIFIC SELECTION: 10th & 12th Streams (Science, Commerce, Arts)
  // Completely prevents fallback to other subjects. If user picks Accountancy, they get pure Accountancy!
  let specificBank = null;
  let cleanSub = normSub;

  if (classLevel === '12th') {
    if (normSub === 'physics' || normSub.includes('physics') || normSub.includes('भौतिक')) {
      specificBank = vault.physics;
      cleanSub = 'physics';
    } else if (normSub === 'chemistry' || normSub.includes('chemistry') || normSub.includes('रसायन')) {
      specificBank = vault.chemistry;
      cleanSub = 'chemistry';
    } else if (normSub === 'biology' || normSub.includes('biology') || normSub.includes('जीव विज्ञान') || normSub.includes('bio')) {
      specificBank = vault.biology;
      cleanSub = 'biology';
    } else if (normSub === 'math' || normSub.includes('math') || normSub.includes('गणित')) {
      specificBank = (vault.math12 && vault.math12.length > 0) ? vault.math12 : vault.math;
      cleanSub = 'math';
    } else if (normSub === 'accountancy' || normSub.includes('account') || normSub.includes('लेखाशास्त्र')) {
      specificBank = vault.accountancy;
      cleanSub = 'accountancy';
    } else if (normSub === 'business' || normSub.includes('business') || normSub.includes('व्यवसाय') || normSub.includes('bst')) {
      specificBank = vault.business;
      cleanSub = 'business';
    } else if (normSub === 'economics' || normSub.includes('econom') || normSub.includes('अर्थशास्त्र')) {
      specificBank = vault.economics;
      cleanSub = 'economics';
    } else if (normSub === 'history' || normSub.includes('history') || normSub.includes('इतिहास')) {
      specificBank = vault.history;
      cleanSub = 'history';
    } else if (normSub === 'polity' || normSub.includes('polity') || normSub.includes('राजनीति') || normSub.includes('political')) {
      specificBank = vault.polity;
      cleanSub = 'polity';
    } else if (normSub === 'geography' || normSub.includes('geograph') || normSub.includes('भूगोल')) {
      specificBank = vault.geography;
      cleanSub = 'geography';
    } else if (normSub === 'hindi' || normSub.includes('hindi') || normSub.includes('हिन्दी')) {
      specificBank = vault.hindi;
      cleanSub = 'hindi';
    } else if (normSub === 'english' || normSub.includes('english') || normSub.includes('अंग्रेजी')) {
      specificBank = vault.english;
      cleanSub = 'english';
    } else if (normSub === 'marathi' || normSub.includes('marathi') || normSub.includes('मराठी')) {
      specificBank = vault.marathi;
      cleanSub = 'marathi';
    } else if (normSub === 'bengali' || normSub.includes('bengali') || normSub.includes('বাংলা')) {
      specificBank = vault.bengali;
      cleanSub = 'bengali';
    } else if (normSub === 'tamil' || normSub.includes('tamil') || normSub.includes('தமிழ்')) {
      specificBank = vault.tamil;
      cleanSub = 'tamil';
    }
  } else {
    // 10th Core subjects
    if (normSub === 'hindi' || normSub.includes('hindi') || normSub.includes('हिन्दी')) {
      specificBank = vault.hindi;
      cleanSub = 'hindi';
    } else if (normSub === 'math' || normSub.includes('math') || normSub.includes('गणित') || normSub.includes('quant')) {
      specificBank = vault.math;
      cleanSub = 'math';
    } else if (normSub === 'science' || normSub.includes('science') || normSub.includes('विज्ञान')) {
      specificBank = vault.science;
      cleanSub = 'science';
    } else if (normSub === 'social' || normSub.includes('social') || normSub.includes('सामाजिक') || normSub.includes('sst')) {
      specificBank = vault.social;
      cleanSub = 'social';
    } else if (normSub === 'english' || normSub.includes('english') || normSub.includes('अंग्रेजी')) {
      specificBank = vault.english;
      cleanSub = 'english';
    } else if (normSub === 'sanskrit' || normSub.includes('sanskrit') || normSub.includes('संस्कृत')) {
      specificBank = vault.sanskrit;
      cleanSub = 'sanskrit';
    } else if (normSub === 'marathi' || normSub.includes('marathi') || normSub.includes('मराठी')) {
      specificBank = vault.marathi;
      cleanSub = 'marathi';
    } else if (normSub === 'bengali' || normSub.includes('bengali') || normSub.includes('বাংলা')) {
      specificBank = vault.bengali;
      cleanSub = 'bengali';
    } else if (normSub === 'tamil' || normSub.includes('tamil') || normSub.includes('தமிழ்')) {
      specificBank = vault.tamil;
      cleanSub = 'tamil';
    }
  }

  if (specificBank && specificBank.length > 0) {
    const shuffledBank = shuffleArray([...specificBank]);
    const result = [];
    const seenTitles = new Set();
    for (let i = 0; i < shuffledBank.length && result.length < requestedCount; i++) {
      const item = shuffledBank[i];
      const cleanTitle = (item.q || '').split('\n')[0].trim();
      if (!seenTitles.has(cleanTitle)) {
        seenTitles.add(cleanTitle);
        result.push(formatHyItem(item, cleanSub, result.length));
      }
    }
    return result;
  }

  // 2. ALL SUBJECTS (Class 12th): Interleave strictly within chosen stream (Science, Commerce, Arts)
  if (normSub === 'all' && classLevel === '12th') {
    let streamBanks = [];
    if (stream === 'commerce') {
      streamBanks = [
        { name: 'accountancy', list: vault.accountancy },
        { name: 'business', list: vault.business },
        { name: 'economics', list: vault.economics },
        { name: 'hindi', list: vault.hindi },
        { name: 'english', list: vault.english }
      ];
    } else if (stream === 'arts') {
      streamBanks = [
        { name: 'history', list: vault.history },
        { name: 'polity', list: vault.polity },
        { name: 'geography', list: vault.geography },
        { name: 'economics', list: vault.economics },
        { name: 'hindi', list: vault.hindi },
        { name: 'english', list: vault.english }
      ];
    } else {
      // science
      streamBanks = [
        { name: 'physics', list: vault.physics },
        { name: 'chemistry', list: vault.chemistry },
        { name: 'biology', list: vault.biology },
        { name: 'math', list: (vault.math12 && vault.math12.length > 0) ? vault.math12 : vault.math },
        { name: 'hindi', list: vault.hindi },
        { name: 'english', list: vault.english }
      ];
    }
    const activeBanks = streamBanks.filter(b => b.list && b.list.length > 0);
    if (activeBanks.length > 0) {
      activeBanks.forEach(b => { b.shuffled = shuffleArray([...b.list]); });
      const result = [];
      let bIdx = 0;
      const counters = {};
      activeBanks.forEach(b => { counters[b.name] = 0; });
      const totalAvailable = activeBanks.reduce((sum, b) => sum + b.shuffled.length, 0);
      const targetCount = Math.min(requestedCount, totalAvailable);
      let attempts = 0;

      const seenTitles = new Set();
      while (result.length < targetCount && attempts < targetCount * 5) {
        attempts++;
        const bEntry = activeBanks[bIdx % activeBanks.length];
        const sub = bEntry.name;
        const list = bEntry.shuffled;
        if (counters[sub] < list.length) {
          const item = list[counters[sub]];
          counters[sub]++;
          const cleanTitle = (item.q || '').split('\n')[0].trim();
          if (!seenTitles.has(cleanTitle)) {
            seenTitles.add(cleanTitle);
            result.push(formatHyItem(item, sub, result.length));
          }
        }
        bIdx++;
      }
      return result;
    }
  }

  // 2. ALL SUBJECTS (Class 10th): Interleave balanced questions across all 6 core subjects (510+ pool)
  // Ensures 30, 50, 80 question tests have zero repetition and even distribution
  if (normSub === 'all' && classLevel === '10th') {
    const bHindi = shuffleArray([...(vault.hindi || [])]);
    const bMath = shuffleArray([...(vault.math || [])]);
    const bSci = shuffleArray([...(vault.science || [])]);
    const bSoc = shuffleArray([...(vault.social || [])]);
    const bEng = shuffleArray([...(vault.english || [])]);
    const bSkt = shuffleArray([...(vault.sanskrit || [])]);

    const banks = [
      { name: 'hindi', list: bHindi },
      { name: 'math', list: bMath },
      { name: 'science', list: bSci },
      { name: 'social', list: bSoc },
      { name: 'english', list: bEng },
      { name: 'sanskrit', list: bSkt }
    ];

    const result = [];
    let bIdx = 0;
    const counters = { hindi: 0, math: 0, science: 0, social: 0, english: 0, sanskrit: 0 };
    const totalAvailable = banks.reduce((sum, b) => sum + b.list.length, 0);
    const targetCount = Math.min(requestedCount, totalAvailable);
    let attempts = 0;

    const seenTitles = new Set();
    while (result.length < targetCount && attempts < targetCount * 5) {
      attempts++;
      const bEntry = banks[bIdx % banks.length];
      const sub = bEntry.name;
      const list = bEntry.list;
      if (list && counters[sub] < list.length) {
        const item = list[counters[sub]];
        counters[sub]++;
        const cleanTitle = (item.q || '').split('\n')[0].trim();
        if (!seenTitles.has(cleanTitle)) {
          seenTitles.add(cleanTitle);
          result.push(formatHyItem(item, sub, result.length));
        }
      }
      bIdx++;
    }
    return result;
  }

  // 3. Fallback / Class 12th Specialized Streams (Physics, Chemistry, Biology, Commerce, Arts)
  let candidates = CLIENT_BLUEPRINTS.filter(bp => {
    const classMatch = (classLevel === "12th") ? bp.class === "12th" : bp.class === "10th";
    let subMatch = false;
    
    if (subjectId === "all") {
      if (classLevel === "10th") {
        subMatch = true;
      } else {
        if (stream === "commerce") {
          subMatch = ["accountancy", "business", "economics", "hindi", "english", "entrepreneurship"].includes(bp.subject);
        } else if (stream === "arts") {
          subMatch = ["history", "polity", "geography", "sociology", "economics", "hindi", "english"].includes(bp.subject);
        } else {
          subMatch = ["physics", "chemistry", "math", "biology", "hindi", "english"].includes(bp.subject);
        }
      }
    } else {
      subMatch = (bp.subject === subjectId);
    }
    return classMatch && subMatch;
  });

  if (candidates.length === 0 && subjectId !== "all") {
    candidates = CLIENT_BLUEPRINTS.filter(bp => bp.subject === subjectId);
  }
  const isRegionalLang = ['bengali', 'tamil', 'telugu', 'marathi', 'gujarati', 'punjabi', 'odia', 'assamese', 'urdu', 'kannada', 'malayalam'].some(l => normSub.includes(l));
  if (candidates.length === 0 && isRegionalLang) {
    const regList = REGIONAL_LANGUAGE_BANKS[cleanSub] || REGIONAL_LANGUAGE_BANKS.marathi || [];
    if (regList.length > 0) {
      return regList.slice(0, requestedCount).map((item, idx) => formatHyItem(item, cleanSub, idx));
    }
  }
  if (candidates.length === 0 && !isRegionalLang) {
    candidates = CLIENT_BLUEPRINTS.filter(bp => bp.class === classLevel);
  }
  if (candidates.length === 0 && !isRegionalLang) candidates = CLIENT_BLUEPRINTS;

  let pool = [...candidates];
  shuffleArray(pool);

  const result = [];
  let idx = 0;
  const count = Math.min(requestedCount, pool.length);
  while (result.length < count) {
    const bp = pool[idx];
    const loc = bp.loc[langMode] || bp.loc["bilingual-hindi"] || bp.loc["english"];
    const subName = getSubjectDisplayName(bp.subject);

    let qText = loc.q;
    if (loc.sub && langMode !== "english") {
      qText += `\n[${loc.sub}]`;
    } else if (loc.sub && langMode === "english") {
      qText += `\n[${b.name} Class ${classLevel} - High Yield Model]`;
    }

    result.push({
      id: `${b.id}-${classLevel}-${subjectId}-${result.length + 1}`,
      uniqueKey: `${b.id}-${classLevel}-${result.length + 1}-${Date.now()}-${Math.random().toString(36).substring(2, 6)}`,
      examTags: [classLevel === "12th" ? `board-12th-${stream}` : "board-10th"],
      subjectTags: [bp.subject],
      subjectName: subName,
      q: qText,
      options: [...loc.options],
      correct: loc.correct !== undefined ? loc.correct : 1,
      ans: loc.ans,
      explanation: loc.exp,
      topic: `${bp.topic} (${b.name})`,
      boardTag: b.name
    });
    idx++;
  }

  return result;
}

// ================= COMPETITIVE, POLICE, DEFENCE, ENTRANCE & TEACHING BLUEPRINTS =================
// Full Localization: Marathi (Maharashtra Police), Bengali (WB Police), English (CLAT), Bilingual Hindi+English
const COMPETITIVE_BLUEPRINTS = [];

function getCompetitiveLocalizedQuestions(examId = "ssc-gd", subjectId = "all", requestedCount = 30) {
  const examObj = EXAMS_CONFIG.find(e => e.id === examId) || EXAMS_CONFIG[0];
  const langMode = examObj.langMode || "bilingual-hindi";
  const examName = examObj.name;
  const vault = getHighYieldVault();

  const normSub = (subjectId || 'all').toLowerCase();

  // 1. Strict Subject-Wise High-Yield Integration for Competitive Exams & School Boards
  let specificBank = null;
  let cleanSub = normSub.replace(/^subj-/, '');

  if (normSub === 'reasoning' || normSub.includes('reason') || normSub.includes('तर्क') || normSub.includes('तार्किक') || normSub.includes('बुद्धिलब्धि') || normSub.includes('अभिरुचि')) {
    specificBank = vault.reasoning;
    cleanSub = 'reasoning';
  } else if (normSub === 'physics' || normSub.includes('physics') || normSub.includes('भौतिक')) {
    specificBank = vault.physics;
    cleanSub = 'physics';
  } else if (normSub === 'chemistry' || normSub.includes('chemistry') || normSub.includes('रसायन')) {
    specificBank = vault.chemistry;
    cleanSub = 'chemistry';
  } else if (normSub === 'biology' || normSub.includes('biology') || normSub.includes('जीव विज्ञान') || normSub.includes('वनस्पति') || normSub.includes('जंतु')) {
    specificBank = vault.biology;
    cleanSub = 'biology';
  } else if (normSub === 'math12' || normSub.includes('math12') || normSub.includes('higher-math') || normSub.includes('उच्च गणित')) {
    specificBank = vault.math12;
    cleanSub = 'math12';
  } else if (normSub === 'accountancy' || normSub.includes('account') || normSub.includes('लेखा')) {
    specificBank = vault.accountancy;
    cleanSub = 'accountancy';
  } else if (normSub === 'business' || normSub.includes('business') || normSub.includes('व्यवसाय')) {
    specificBank = vault.business;
    cleanSub = 'business';
  } else if (normSub === 'economics' || normSub === 'economy' || normSub.includes('econom') || normSub.includes('अर्थशास्त्र')) {
    specificBank = vault.economics;
    cleanSub = 'economics';
  } else if (normSub === 'history' || normSub.includes('history') || normSub.includes('इतिहास')) {
    specificBank = vault.history;
    cleanSub = 'history';
  } else if (normSub === 'polity' || normSub.includes('polity') || normSub.includes('राजनीति')) {
    specificBank = vault.polity;
    cleanSub = 'polity';
  } else if (normSub === 'geography' || normSub.includes('geograph') || normSub.includes('भूगोल')) {
    specificBank = vault.geography;
    cleanSub = 'geography';
  } else if (normSub === 'math' || normSub.includes('math') || normSub.includes('गणित') || normSub.includes('quant') || normSub.includes('संख्यात्मक')) {
    specificBank = (vault.compMath && vault.compMath.length > 0) ? vault.compMath : vault.math;
    cleanSub = 'math';
  } else if (normSub === 'law' || normSub.includes('मूलविधि') || normSub.includes('विधि') || normSub.includes('mool') || normSub.includes('police-law')) {
    specificBank = vault.compLaw;
    cleanSub = 'law';
  } else if (normSub === 'tech' || normSub === 'railway-sci' || normSub.includes('railway-sci') || normSub.includes('tech')) {
    specificBank = (vault.compTech && vault.compTech.length > 0) ? vault.compTech : vault.science;
    cleanSub = 'science';
  } else if (normSub === 'science' || normSub.includes('science') || normSub.includes('विज्ञान')) {
    specificBank = vault.science;
    cleanSub = 'science';
  } else if (normSub === 'social' || normSub.includes('social') || normSub.includes('सामाजिक')) {
    specificBank = vault.social;
    cleanSub = 'social';
  } else if (normSub === 'gk' || normSub === 'gs' || normSub.includes('gk') || normSub.includes('general') || normSub.includes('सामान्य ज्ञान') || normSub.includes('up-gk') || normSub.includes('affairs')) {
    specificBank = [...(vault.compGk || []), ...(vault.compLaw || []), ...(vault.social || [])];
    cleanSub = 'gk';
  } else if (normSub === 'hindi' || normSub.includes('hindi') || normSub.includes('हिन्दी')) {
    specificBank = vault.hindi;
    cleanSub = 'hindi';
  } else if (normSub === 'english' || normSub.includes('english') || normSub.includes('अंग्रेजी')) {
    specificBank = vault.english;
    cleanSub = 'english';
  } else if (normSub === 'sanskrit' || normSub.includes('sanskrit') || normSub.includes('संस्कृत')) {
    specificBank = vault.sanskrit;
    cleanSub = 'sanskrit';
  }

  if (specificBank && specificBank.length > 0) {
    const shuffledBank = shuffleArray([...specificBank]);
    const result = [];
    const seenTitles = new Set();
    for (let i = 0; i < shuffledBank.length && result.length < requestedCount; i++) {
      const item = shuffledBank[i];
      const cleanTitle = (item.q || '').split('\n')[0].trim();
      if (!seenTitles.has(cleanTitle)) {
        seenTitles.add(cleanTitle);
        result.push({
          id: `${examId}-${cleanSub}-${result.length + 1}`,
          uniqueKey: `${examId}-${cleanSub}-${result.length + 1}-${Date.now()}-${Math.random().toString(36).substring(2, 6)}`,
          examTags: [examId],
          subjectTags: [cleanSub],
          subjectName: getSubjectDisplayName(cleanSub),
          q: item.q,
          options: [...item.options],
          correct: item.correct !== undefined ? item.correct : 0,
          ans: item.ans,
          explanation: item.exp || item.explanation,
          topic: `${item.topic} (${examName})`,
          boardTag: examName
        });
      }
    }
    return result;
  }

  // Interleave for 'all' based on exam type:
  if (normSub === 'all') {
    let examBanks = [];
    if (examId === 'up-police' || examId.includes('police')) {
      examBanks = [
        { name: 'law', list: vault.compLaw },
        { name: 'gk', list: vault.compGk },
        { name: 'hindi', list: vault.hindi },
        { name: 'math', list: (vault.compMath && vault.compMath.length > 0) ? vault.compMath : vault.math },
        { name: 'reasoning', list: vault.reasoning }
      ];
    } else if (examId.includes('railway')) {
      examBanks = [
        { name: 'tech', list: vault.compTech },
        { name: 'math', list: (vault.compMath && vault.compMath.length > 0) ? vault.compMath : vault.math },
        { name: 'reasoning', list: vault.reasoning },
        { name: 'gk', list: vault.compGk }
      ];
    } else {
      // SSC GD / CGL / Central
      examBanks = [
        { name: 'reasoning', list: vault.reasoning },
        { name: 'math', list: (vault.compMath && vault.compMath.length > 0) ? vault.compMath : vault.math },
        { name: 'gk', list: vault.compGk },
        { name: 'hindi', list: vault.hindi },
        { name: 'english', list: vault.english }
      ];
    }
    const activeBanks = examBanks.filter(b => b.list && b.list.length > 0);
    if (activeBanks.length > 0) {
      activeBanks.forEach(b => { b.shuffled = shuffleArray([...b.list]); });
      const result = [];
      let bIdx = 0;
      const counters = {};
      activeBanks.forEach(b => { counters[b.name] = 0; });
      const totalAvailable = activeBanks.reduce((sum, b) => sum + b.shuffled.length, 0);
      const targetCount = Math.min(requestedCount, totalAvailable);
      let attempts = 0;

      const seenTitles = new Set();
      while (result.length < targetCount && attempts < targetCount * 5) {
        attempts++;
        const bEntry = activeBanks[bIdx % activeBanks.length];
        const sub = bEntry.name;
        const list = bEntry.shuffled;
        if (counters[sub] < list.length) {
          const item = list[counters[sub]];
          counters[sub]++;
          const cleanTitle = (item.q || '').split('\n')[0].trim();
          if (!seenTitles.has(cleanTitle)) {
            seenTitles.add(cleanTitle);
            result.push({
              id: `${examId}-${sub}-${result.length + 1}`,
              uniqueKey: `${examId}-${sub}-${result.length + 1}-${Date.now()}-${Math.random().toString(36).substring(2, 6)}`,
              examTags: [examId],
              subjectTags: [sub],
              subjectName: getSubjectDisplayName(sub),
              q: item.q,
              options: [...item.options],
              correct: item.correct !== undefined ? item.correct : 0,
              ans: item.ans,
              explanation: item.exp || item.explanation,
              topic: `${item.topic} (${examName})`,
              boardTag: examName
            });
          }
        }
        bIdx++;
      }
      return result;
    }
  }

  // 2. Filter blueprints matching subject and exam tags
  const cleanSubTag = (subjectId || 'all').replace(/^subj-/, '').toLowerCase();
  let candidates = COMPETITIVE_BLUEPRINTS.filter(bp => {
    const subMatch = (cleanSubTag === "all") || bp.subjectTags.some(t => t.toLowerCase() === cleanSubTag || `subj-${t.toLowerCase()}` === subjectId.toLowerCase());
    const examMatch = (examId === "all-india-mix") || bp.examTags.includes(examId) || bp.examTags.includes(examObj.category) || bp.examTags.includes("all");
    return subMatch && examMatch;
  });

  if (candidates.length === 0 && cleanSubTag !== "all") {
    // Search for blueprints matching subject across any exam
    candidates = COMPETITIVE_BLUEPRINTS.filter(bp => {
      return bp.subjectTags.some(t => t.toLowerCase() === cleanSubTag || `subj-${t.toLowerCase()}` === subjectId.toLowerCase());
    });
  }

  // Only fall back to all blueprints if exam was 'all' subjects
  if (candidates.length === 0 && cleanSubTag === "all") {
    candidates = COMPETITIVE_BLUEPRINTS;
  }

  // Interleave subjects when 'all' is selected
  let pool = [];
  if (subjectId === "all") {
    const subjectsMap = {};
    candidates.forEach(bp => {
      const primarySub = bp.subjectTags.find(t => t !== "all") || "gk";
      if (!subjectsMap[primarySub]) subjectsMap[primarySub] = [];
      subjectsMap[primarySub].push(bp);
    });
    Object.values(subjectsMap).forEach(list => shuffleArray(list));

    const subjectKeys = Object.keys(subjectsMap);
    let sIdx = 0;
    const counters = {};
    subjectKeys.forEach(k => { counters[k] = 0; });

    while (pool.length < Math.max(requestedCount * 2, candidates.length * 3)) {
      const sk = subjectKeys[sIdx % subjectKeys.length];
      const list = subjectsMap[sk];
      if (list && list.length > 0) {
        pool.push(list[counters[sk] % list.length]);
        counters[sk]++;
      }
      sIdx++;
      if (pool.length >= requestedCount * 3) break;
    }
  } else {
    pool = [...candidates];
    shuffleArray(pool);
  }

  const result = [];
  let idx = 0;
  const count = Math.min(requestedCount, pool.length);
  while (result.length < count) {
    const bp = pool[idx];
    const loc = bp.loc[langMode] || bp.loc["bilingual-hindi"] || bp.loc["english"];
    const mainSub = bp.subjectTags.find(t => t !== "all") || "general";
    const subName = getSubjectDisplayName(mainSub);

    let qText = loc.q;
    if (loc.sub && langMode !== "english") {
      qText += `\n[${loc.sub}]`;
    } else if (loc.sub && langMode === "english") {
      qText += `\n[${examName} - High-Yield Target Model]`;
    }

    result.push({
      id: `${examId}-${subjectId}-${result.length + 1}`,
      uniqueKey: `${examId}-${result.length + 1}-${Date.now()}-${Math.random().toString(36).substring(2, 6)}`,
      examTags: [examId],
      subjectTags: [...bp.subjectTags],
      subjectName: subName,
      q: qText,
      options: [...loc.options],
      correct: loc.correct !== undefined ? loc.correct : 0,
      ans: loc.ans,
      explanation: loc.exp,
      topic: `${bp.topic} (${examName})`,
      boardTag: examName
    });
    idx++;
  }

  return result;
}

// Master Filter: Checks whether exam is Board (and uses exact Board Medium) or Competitive CBT
function getFilteredQuestions(examId = "ssc-gd", subjectId = "all", requestedCount = 30, boardId = "") {
  const examObj = (typeof EXAMS_CONFIG !== 'undefined') ? EXAMS_CONFIG.find(e => e.id === examId) : null;
  const isBoardExam = examObj ? Boolean(examObj.isBoard) : (examId.startsWith("board-") || examId.includes("10th") || examId.includes("12th"));

  if (isBoardExam) {
    let classLevel = "10th";
    let stream = "general";
    if (examId.includes("12th") || examId.includes("12")) {
      classLevel = "12th";
      if (examId.includes("commerce")) stream = "commerce";
      else if (examId.includes("arts")) stream = "arts";
      else stream = "science";
    }
    const effectiveBoard = boardId || "bseb";
    return getBoardLocalizedQuestions(effectiveBoard, classLevel, subjectId, requestedCount, stream);
  }

  // All Central, Police, Defence, Entrance & Teaching Exams (with strict medium/regional language fidelity):
  return getCompetitiveLocalizedQuestions(examId, subjectId, requestedCount);
}

if (typeof module !== 'undefined' && module.exports) {
  module.exports = {
    EXAMS_CONFIG,
    BOARD_METADATA,
    CLIENT_BLUEPRINTS,
    COMPETITIVE_BLUEPRINTS,
    getHighYieldVault,
    getBoardLocalizedQuestions,
    getCompetitiveLocalizedQuestions,
    getFilteredQuestions,
    getSubjectsForBoard
  };
}
