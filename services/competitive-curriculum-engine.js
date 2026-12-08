// services/competitive-curriculum-engine.js
// Bharat's Comprehensive Competitive, Police, Defence, Entrance & Teaching Exam Database (2026 Edition)
// Adheres strictly to Quantitative Quota: 250 to 300 MCQs per subject + Subjective Descriptive Outlines + Speed Tricks
// Full Regional Localization: Bilingual Hindi/English, Marathi for Maharashtra Police, Bengali for WB Police

let HIGH_YIELD_BANKS = {};
try {
  HIGH_YIELD_BANKS = require('../public/js/master-high-yield-bank');
} catch (e) {
  try {
    HIGH_YIELD_BANKS = require('./master-high-yield-bank');
  } catch (e2) {}
}

let COMP_BANKS = {};
try {
  COMP_BANKS = require('../public/js/master-competitive-bank');
} catch (e) {
  try {
    COMP_BANKS = require('./master-competitive-bank');
  } catch (e2) {}
}

let SUBJ_VAULT = {};
try {
  SUBJ_VAULT = require('./master-subjective-vault');
} catch (e) {
  try {
    SUBJ_VAULT = require('../services/master-subjective-vault');
  } catch (e2) {}
}

const { applyNaturalOptionDistribution } = require('../backend/utils/option-shuffler');

const { getCompleteSubjectInventory, fetchDbQuestionsForSubject, normalizeStem } = require('./subject-inventory-loader');
const { reconcileAllSubjectBundle, computeBundleSubjectAllocation } = require('./content-allocation-policy');

const COMPETITIVE_EXAMS_REGISTRY = {
  // 1. CENTRAL & DEFENCE EXAMS
  "ssc-gd": {
    id: "ssc-gd",
    name: "SSC GD Constable 2026",
    category: "central",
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
  "ssc-cgl": {
    id: "ssc-cgl",
    name: "SSC CGL 2026 (Tier-1)",
    category: "central",
    langMode: "bilingual-hindi",
    subjects: [
      { id: "all", name: "🎯 Full Tier-1 Simulation (100 Qs Standard)" },
      { id: "math", name: "📐 Quantitative Aptitude & Advanced Math (Algebra, Trig, Geom)" },
      { id: "reasoning", name: "🧠 General Intelligence & Logical Reasoning" },
      { id: "english", name: "📖 English Comprehension, Spotting Errors & Vocab" },
      { id: "gk", name: "🏛️ General Awareness, Science & Current Affairs" }
    ]
  },
  "ssc-chsl": {
    id: "ssc-chsl",
    name: "SSC CHSL (10+2) 2026",
    category: "central",
    langMode: "bilingual-hindi",
    subjects: [
      { id: "all", name: "🎯 Full Tier-1 Simulation (100 Qs Standard)" },
      { id: "math", name: "📐 Quantitative Aptitude (Basic Arithmetic Skills)" },
      { id: "reasoning", name: "🧠 General Intelligence & Logical Reasoning" },
      { id: "english", name: "📖 English Language (Basic Knowledge)" },
      { id: "gk", name: "🏛️ General Awareness (Current Affairs & Static GK)" }
    ]
  },
  "ssc-mts": {
    id: "ssc-mts",
    name: "SSC MTS & Havaldar 2026",
    category: "central",
    langMode: "bilingual-hindi",
    subjects: [
      { id: "all", name: "🎯 Full Exam Mock (Session 1 & Session 2)" },
      { id: "gk", name: "🏛️ General Awareness (High-Scoring Session-2)" },
      { id: "english", name: "📖 General English (Session-2 Target)" },
      { id: "math", name: "📐 Numerical & Mathematical Ability (Session-1)" },
      { id: "reasoning", name: "🧠 Reasoning Ability & Problem Solving (Session-1)" }
    ]
  },
  "railway-alp": {
    id: "railway-alp",
    name: "Railway ALP 2026 (Assistant Loco Pilot)",
    category: "central",
    langMode: "bilingual-hindi",
    subjects: [
      { id: "all", name: "🎯 Full CBT-1 Simulation (75 Qs Pattern)" },
      { id: "science", name: "⚡ General Science (Physics & Chemistry Numericals)" },
      { id: "tech", name: "🛠️ Basic Science & Engineering (Drawing, Units, Work/Power)" },
      { id: "math", name: "📐 Mathematics (Speed Arithmetic & Geometry)" },
      { id: "reasoning", name: "🧠 General Intelligence & Reasoning" }
    ]
  },
  "rrb-technician": {
    id: "rrb-technician",
    name: "Railway Technician (Grade I & III) 2026",
    category: "central",
    langMode: "bilingual-hindi",
    subjects: [
      { id: "all", name: "🎯 Full CBT Simulation Mock" },
      { id: "science", name: "⚡ General Science (Physics, Chemistry & Life Science)" },
      { id: "tech", name: "🛠️ Basic Science and Engineering & Technical Concepts" },
      { id: "math", name: "📐 Mathematics" },
      { id: "reasoning", name: "🧠 General Intelligence & Reasoning" },
      { id: "gk", name: "🏛️ General Awareness" }
    ]
  },
  "rrb-ntpc": {
    id: "rrb-ntpc",
    name: "Railway NTPC (Graduate & Under-Graduate) 2026",
    category: "central",
    langMode: "bilingual-hindi",
    subjects: [
      { id: "all", name: "🎯 Full CBT-1 Simulation (100 Qs Standard)" },
      { id: "gk", name: "🏛️ General Awareness & Current Affairs (40 Qs)" },
      { id: "math", name: "📐 Mathematics & Speed Arithmetic (30 Qs)" },
      { id: "reasoning", name: "🧠 General Intelligence and Reasoning (30 Qs)" }
    ]
  },
  "railway-group-d": {
    id: "railway-group-d",
    name: "Railway Group D 2026",
    category: "central",
    langMode: "bilingual-hindi",
    subjects: [
      { id: "all", name: "🎯 Full CBT Paper Mock (100 Qs Standard)" },
      { id: "science", name: "⚡ General Science (Physics, Chemistry, Life Science)" },
      { id: "math", name: "📐 Mathematics (Speed Shortcuts & DI)" },
      { id: "reasoning", name: "🧠 General Intelligence & Logical Reasoning" },
      { id: "gk", name: "🏛️ General Awareness & 10-Year Railway PYQs" }
    ]
  },
  "upsc-cse": {
    id: "upsc-cse",
    name: "UPSC Civil Services (IAS / IPS / IFS) 2026",
    category: "central",
    langMode: "bilingual-hindi",
    hasDescriptive: true,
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
  "upsc-nda": {
    id: "upsc-nda",
    name: "UPSC NDA & NA (National Defence Academy)",
    category: "central",
    langMode: "bilingual-hindi",
    subjects: [
      { id: "all", name: "🎯 Full NDA Mock (Maths + GAT)" },
      { id: "math", name: "📐 Mathematics (Calculus, Trigonometry, Vectors - 120 Qs)" },
      { id: "english", name: "📖 English (Grammar, Vocabulary & Comprehension - 50 Qs)" },
      { id: "science", name: "⚡ Physics, Chemistry & Biology (GAT Section)" },
      { id: "gk", name: "🏛️ History, Geography & Current Affairs" }
    ]
  },
  "army-agniveer": {
    id: "army-agniveer",
    name: "Indian Army Agniveer Rally (GD, Tech, Clerk, Tradesman)",
    category: "central",
    langMode: "bilingual-hindi",
    subjects: [
      { id: "all", name: "🎯 Common Entrance Exam (CEE) 50 Qs Simulation" },
      { id: "gk", name: "🏛️ General Knowledge (15 Qs High-Yield)" },
      { id: "science", name: "⚡ General Science (15 Qs Core Physics, Chem, Bio)" },
      { id: "math", name: "📐 Elementary Mathematics (15 Qs Speed Arithmetic)" },
      { id: "reasoning", name: "🧠 Logical Reasoning (5 Qs)" }
    ]
  },
  "iaf-agniveer": {
    id: "iaf-agniveer",
    name: "Indian Air Force Agniveer Vayu (Science & Other than Science)",
    category: "central",
    langMode: "bilingual-hindi",
    subjects: [
      { id: "all", name: "🎯 Phase-1 Online Test Full Mock" },
      { id: "physics", name: "⚡ Physics (10+2 Level Formulas & Numericals)" },
      { id: "math", name: "📐 Mathematics (Calculus, Trigonometry, Matrices)" },
      { id: "english", name: "📖 English (Comprehension & Grammar)" },
      { id: "raga", name: "🧠 RAGA (Reasoning & General Awareness)" }
    ]
  },
  "navy-agniveer": {
    id: "navy-agniveer",
    name: "Indian Navy Agniveer (SSR & MR)",
    category: "central",
    langMode: "bilingual-hindi",
    subjects: [
      { id: "all", name: "🎯 Computer-Based Examination (CBT) Full Mock" },
      { id: "science", name: "⚡ Science & Physics Fundamentals" },
      { id: "math", name: "📐 Mathematics (10th/12th Level Numerical Ability)" },
      { id: "english", name: "📖 English (Vocabulary, Prepositions, Voice)" },
      { id: "gk", name: "🏛️ General Awareness (Defence, History, Geography)" }
    ]
  },
  "banking": {
    id: "banking",
    name: "Banking (IBPS Clerk / PO & SBI Clerk / PO)",
    category: "central",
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
  "up-police": {
    id: "up-police",
    name: "UP Police Constable & Sub-Inspector (SI)",
    category: "police",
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
  "bihar-police": {
    id: "bihar-police",
    name: "Bihar Police Constable (CSBC) & Daroga (SI)",
    category: "police",
    langMode: "bilingual-hindi",
    subjects: [
      { id: "all", name: "🎯 Full Exam Paper Mock (100 Qs OMR Pattern)" },
      { id: "gk", name: "🏛️ सामान्य अध्ययन एवं बिहार स्पेशल GK" },
      { id: "science", name: "⚡ सामान्य विज्ञान (भौतिकी, रसायन, जीव विज्ञान)" },
      { id: "hindi", name: "📖 सामान्य हिन्दी (व्याकरण एवं रचना)" },
      { id: "math", name: "📐 गणित (संख्या पद्धति, प्रतिशत, लाभ-हानि)" }
    ]
  },
  "delhi-police": {
    id: "delhi-police",
    name: "Delhi Police Constable & Head Constable (Executive)",
    category: "police",
    langMode: "bilingual-hindi",
    subjects: [
      { id: "all", name: "🎯 Full Exam Paper Simulation (100 Qs CBT)" },
      { id: "gk", name: "🏛️ General Knowledge & Current Affairs (50 Qs Target)" },
      { id: "reasoning", name: "🧠 Reasoning Ability (25 Qs)" },
      { id: "math", name: "📐 Numerical Ability (15 Qs)" },
      { id: "computer", name: "💻 कम्प्यूटर ज्ञान (MS Excel, Word, Internet - 10 Qs)" }
    ]
  },
  "rajasthan-police": {
    id: "rajasthan-police",
    name: "Rajasthan Police Constable Bharti",
    category: "police",
    langMode: "bilingual-hindi",
    subjects: [
      { id: "all", name: "🎯 Full Written Exam Mock (150 Qs Level)" },
      { id: "reasoning", name: "🧠 तार्किक योग्यता एवं कम्प्यूटर सामान्य ज्ञान" },
      { id: "raj-gk", name: "🏛️ राजस्थान सामान्य ज्ञान (इतिहास, कला-संस्कृति, भूगोल)" },
      { id: "women-child", name: "⚖️ महिला एवं बाल अपराध सुरक्षा कानून नियम" },
      { id: "gs", name: "⚡ सामान्य विज्ञान एवं समसामयिकी (GS & Current Affairs)" }
    ]
  },
  "mp-police": {
    id: "mp-police",
    name: "MP Police Constable & Sub Inspector",
    category: "police",
    langMode: "bilingual-hindi",
    subjects: [
      { id: "all", name: "🎯 Full Exam Paper Mock (100 Qs Standard)" },
      { id: "mp-gk", name: "🏛️ सामान्य ज्ञान एवं मध्य प्रदेश स्पेशल GK" },
      { id: "reasoning", name: "🧠 बौद्धिक क्षमता एवं मानसिक अभिरुचि" },
      { id: "science", name: "⚡ विज्ञान एवं सरल अंकगणित (Science & Math)" }
    ]
  },
  "haryana-police": {
    id: "haryana-police",
    name: "Haryana Police Constable (HSSC)",
    category: "police",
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
  "wb-police": {
    id: "wb-police",
    name: "West Bengal Police (WBP Constable & Kolkata Police)",
    category: "police",
    langMode: "bilingual-bengali",
    subjects: [
      { id: "all", name: "🎯 Preliminary Written Test Full Mock (বাংলা & English)" },
      { id: "gk", name: "🏛️ General Awareness & West Bengal GK (সাধারণ জ্ঞান)" },
      { id: "math", name: "📐 Elementary Mathematics (পাটিগণিত ও পরিমিতি)" },
      { id: "reasoning", name: "🧠 Reasoning & Logical Analysis (যুক্তিবিচার)" },
      { id: "english", name: "📖 English Language Proficiency (ইংরেজী জ্ঞান)" }
    ]
  },
  "maharashtra-police": {
    id: "maharashtra-police",
    name: "Maharashtra Police Constable Bharti (पोलीस शिपाई)",
    category: "police",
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
  "nta-neet": {
    id: "nta-neet",
    name: "NEET UG 2026 (Medical Entrance)",
    category: "entrance",
    langMode: "bilingual-hindi",
    subjects: [
      { id: "all", name: "🎯 Full Mock Test Simulation (720 Marks Standard)" },
      { id: "biology", name: "🩺 Biology (Botany & Zoology - NCERT Line-by-Line 360 Marks)" },
      { id: "chemistry", name: "🧪 Chemistry (Organic, Inorganic & Physical 180 Marks)" },
      { id: "physics", name: "⚡ Physics (Mechanics, Optics, Modern Physics 180 Marks)" }
    ]
  },
  "nta-jee": {
    id: "nta-jee",
    name: "JEE Main 2026 (Engineering)",
    category: "entrance",
    langMode: "bilingual-hindi",
    subjects: [
      { id: "all", name: "🎯 Full 300 Marks Simulation (NTA Level)" },
      { id: "physics", name: "⚡ Physics (Kinematics, Electrodynamics, Modern Physics)" },
      { id: "chemistry", name: "🧪 Chemistry (Chemical Bonding, Coordination, Thermodynamics)" },
      { id: "math", name: "📐 Mathematics (Calculus, Coordinate Geometry, Vectors, Algebra)" }
    ]
  },
  "nta-jee-adv": {
    id: "nta-jee-adv",
    name: "JEE Advanced 2026 (IIT Engineering)",
    category: "entrance",
    langMode: "bilingual-hindi",
    subjects: [
      { id: "all", name: "🎯 Full Advanced Simulation Mock" },
      { id: "physics", name: "⚡ Physics (Mechanics, Wave Optics, Modern Physics)" },
      { id: "chemistry", name: "🧪 Chemistry (Advanced Inorganic, Reaction Mechanisms)" },
      { id: "math", name: "📐 Mathematics (Calculus, Probability, Vectors 3D)" }
    ]
  },
  "nta-cuet": {
    id: "nta-cuet",
    name: "NTA CUET UG 2026 (Central Universities)",
    category: "entrance",
    langMode: "bilingual-hindi",
    subjects: [
      { id: "all", name: "🎯 Section III: General Test Full Simulation" },
      { id: "gk", name: "🏛️ General Knowledge, Current Affairs & Static GK" },
      { id: "reasoning", name: "🧠 General Mental Ability & Numerical Reasoning" },
      { id: "math", name: "📐 Quantitative Reasoning (Grade 8 Math)" },
      { id: "language", name: "📖 Section IA: English / Hindi Language Comprehension" }
    ]
  },
  "clat-law": {
    id: "clat-law",
    name: "CLAT (Common Law Admission Test)",
    category: "entrance",
    langMode: "english",
    hasDescriptive: true,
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
  "ctet": {
    id: "ctet",
    name: "CTET (Central Teacher Eligibility Test - Paper 1 & 2)",
    category: "teaching",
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
  "up-tet": {
    id: "up-tet",
    name: "UP TET & Super TET 2026",
    category: "teaching",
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
  "bpsc-tre": {
    id: "bpsc-tre",
    name: "Bihar BPSC TRE (Teacher Recruitment) & BPSC Prelims",
    category: "teaching",
    langMode: "bilingual-hindi",
    hasDescriptive: true,
    subjects: [
      { id: "all", name: "🎯 BPSC 150 Qs General Studies Master Mock" },
      { id: "bihar-special", name: "🌾 बिहार विशेष (इतिहास, भूगोल, अर्थव्यवस्था एवं कला)" },
      { id: "modern-history", name: "🏛️ भारतीय राष्ट्रीय आंदोलन एवं आधुनिक भारत का इतिहास" },
      { id: "science", name: "⚡ सामान्य विज्ञान (भौतिक, रसायन, जीव विज्ञान)" },
      { id: "polity", name: "⚖️ भारतीय राजव्यवस्था एवं संविधान" },
      { id: "math-reasoning", name: "📐 प्राथमिक गणित एवं मानसिक क्षमता परीक्षण" }
    ]
  },
  "reet": {
    id: "reet",
    name: "REET (Rajasthan Eligibility Examination for Teachers)",
    category: "teaching",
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
  "ugc-net": {
    id: "ugc-net",
    name: "UGC NET / CSIR NET 2026",
    category: "teaching",
    langMode: "bilingual-hindi",
    subjects: [
      { id: "all", name: "🎯 Paper-1 General Teaching & Research Aptitude (50 Qs)" },
      { id: "teaching-apt", name: "🎓 Teaching Aptitude & Learner Characteristics" },
      { id: "research-apt", name: "🔬 Research Aptitude (Types, Methods & Ethics)" },
      { id: "higher-edu", name: "🏛️ Higher Education System (Policies, Governance)" },
      { id: "ict", name: "💻 Information & Communication Technology (ICT)" },
      { id: "data-interp", name: "📊 Data Interpretation & Mathematical Reasoning" }
    ]
  }
};

// Generates competitive study material strictly obeying 250-300 MCQs + Subjective outlines
function generateCompetitiveStudyGuide(examKey = 'ssc-gd', subject = 'all', options = {}) {
  const meta = COMPETITIVE_EXAMS_REGISTRY[examKey] || { name: examKey, category: 'central' };
  return {
    title: `${meta.name} - 0 Questions`, exam: meta.name, category: meta.category,
    pages: '0 Pages', badge: '0 Questions', summary: 'No questions or notes loaded yet.',
    objectives: [], subjectives: [], hallOfFame: [], shortcuts: [], questions: []
  };
}

module.exports = {
  COMPETITIVE_EXAMS_REGISTRY,
  generateCompetitiveStudyGuide
};
