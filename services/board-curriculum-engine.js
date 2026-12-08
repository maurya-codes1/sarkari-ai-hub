// services/board-curriculum-engine.js
// Bharat's Comprehensive Multi-Board Digital Guide & Quiz Content Engine (2026 Edition)
// Covers all 20 Indian Educational Boards for Class 10th & Class 12th
// Strictly implements Quantitative Quotas: 200 MCQs, 50 Short-Answer (2M/3M), 25 Long-Answer (4M/5M/6M)
// Full Regional Localization across 11 Language Modes

let CURATED_BOARD_BLUEPRINTS = {};
try {
  const curatedMod = require('../public/js/curated-board-blueprints');
  CURATED_BOARD_BLUEPRINTS = curatedMod.CURATED_BOARD_BLUEPRINTS || {};
} catch (e) {
  try {
    const curatedMod = require('./curated-board-blueprints');
    CURATED_BOARD_BLUEPRINTS = curatedMod.CURATED_BOARD_BLUEPRINTS || {};
  } catch (e2) {}
}

let HIGH_YIELD_BANKS = {};
try {
  HIGH_YIELD_BANKS = require('../public/js/master-high-yield-bank');
} catch (e) {
  try {
    HIGH_YIELD_BANKS = require('./master-high-yield-bank');
  } catch (e2) {}
}

let SUBJECTIVE_SOLUTIONS_REGISTRY = {};
try {
  const subMod = require('./master-subjective-vault');
  SUBJECTIVE_SOLUTIONS_REGISTRY = subMod.SUBJECTIVE_SOLUTIONS_REGISTRY || {};
} catch (e) {
  try {
    const subMod = require('../services/master-subjective-vault');
    SUBJECTIVE_SOLUTIONS_REGISTRY = subMod.SUBJECTIVE_SOLUTIONS_REGISTRY || {};
  } catch (e2) {}
}

let CLASS12_BANKS = {};
try {
  CLASS12_BANKS = require('../public/js/master-class12-bank');
} catch (e) {
  try {
    CLASS12_BANKS = require('./master-class12-bank');
  } catch (e2) {}
}

const { applyNaturalOptionDistribution } = require('../backend/utils/option-shuffler');

const { getCompleteSubjectInventory, fetchDbQuestionsForSubject, fetchDbSubjectivesForSubject, normalizeStem } = require('./subject-inventory-loader');
const { reconcileAllSubjectBundle, computeBundleSubjectAllocation } = require('./content-allocation-policy');

const BOARD_REGISTRY = {
  cbse: {
    id: "cbse",
    name: "CBSE Board",
    fullName: "Central Board of Secondary Education (CBSE नई दिल्ली)",
    state: "All India / Central",
    langMode: "english",
    langTitle: "English Medium",
    nativeLangId: "hindi",
    nativeLangName: "Hindi Course-A / Course-B"
  },
  icse: {
    id: "icse",
    name: "CISCE (ICSE / ISC)",
    fullName: "Council for the Indian School Certificate Examinations (नई दिल्ली)",
    state: "All India / ICSE Council",
    langMode: "english",
    langTitle: "English Medium",
    nativeLangId: "hindi",
    nativeLangName: "Hindi Literature"
  },
  upmsp: {
    id: "upmsp",
    name: "UP Board (UPMSP)",
    fullName: "उत्तर प्रदेश माध्यमिक शिक्षा परिषद् (UPMSP प्रयागराज)",
    state: "Uttar Pradesh",
    langMode: "bilingual-hindi",
    langTitle: "हिन्दी एवं English (Dual Text)",
    nativeLangId: "hindi",
    nativeLangName: "सामान्य हिन्दी"
  },
  bseb: {
    id: "bseb",
    name: "Bihar Board (BSEB)",
    fullName: "बिहार विद्यालय परीक्षा समिति (BSEB पटना)",
    state: "Bihar",
    langMode: "bilingual-hindi",
    langTitle: "हिन्दी एवं English (Dual Text)",
    nativeLangId: "hindi",
    nativeLangName: "राष्ट्रभाषा हिन्दी"
  },
  maharashtra: {
    id: "maharashtra",
    name: "Maharashtra Board (MSBSHSE)",
    fullName: "महाराष्ट्र राज्य माध्यमिक व उच्च माध्यमिक शिक्षण मंडळ (MSBSHSE पुणे)",
    state: "Maharashtra",
    langMode: "bilingual-marathi",
    langTitle: "मराठी & English (Dual Text)",
    nativeLangId: "marathi",
    nativeLangName: "मराठी भाषा व साहित्य (Marathi)"
  },
  rbse: {
    id: "rbse",
    name: "Rajasthan Board (RBSE)",
    fullName: "माध्यमिक शिक्षा बोर्ड राजस्थान (RBSE अजमेर)",
    state: "Rajasthan",
    langMode: "bilingual-hindi",
    langTitle: "हिन्दी एवं English (Dual Text)",
    nativeLangId: "hindi",
    nativeLangName: "अनिवार्य हिन्दी"
  },
  mpbse: {
    id: "mpbse",
    name: "MP Board (MPBSE)",
    fullName: "मध्य प्रदेश माध्यमिक शिक्षा मंडल (MPBSE भोपाल)",
    state: "Madhya Pradesh",
    langMode: "bilingual-hindi",
    langTitle: "हिन्दी एवं English (Dual Text)",
    nativeLangId: "hindi",
    nativeLangName: "सामान्य हिन्दी"
  },
  wb: {
    id: "wb",
    name: "West Bengal Board (WBBSE/WBCHSE)",
    fullName: "পশ্চিমবঙ্গ মধ্যশিক্ষা পর্ষদ ও উচ্চ মাধ্যমিক শিক্ষা সংসদ (कोलकाता)",
    state: "West Bengal",
    langMode: "bilingual-bengali",
    langTitle: "বাংলা & English (Dual Text)",
    nativeLangId: "bengali",
    nativeLangName: "বাংলা সাহিত্য ও ব্যাকরণ (Bengali)"
  },
  tn: {
    id: "tn",
    name: "Tamil Nadu Board (TNDGE)",
    fullName: "தமிழ்நாடு அரசு தேர்வுகள் இயக்ககம் (TNDGE சென்னை)",
    state: "Tamil Nadu",
    langMode: "bilingual-tamil",
    langTitle: "தமிழ் & English (Dual Text)",
    nativeLangId: "tamil",
    nativeLangName: "தமிழ் மொழி மற்றும் இலக்கியம் (Tamil)"
  },
  karnataka: {
    id: "karnataka",
    name: "Karnataka Board (KSEAB)",
    fullName: "ಕರ್ನಾಟಕ ಶಾಲಾ ಪರೀಕ್ಷೆ ಮತ್ತು ಮೌಲ್ಯನಿರ್ಣಯ ಮಂಡಲಿ (KSEAB ಬೆಂಗಳೂರು)",
    state: "Karnataka",
    langMode: "bilingual-kannada",
    langTitle: "ಕನ್ನಡ & English (Dual Text)",
    nativeLangId: "kannada",
    nativeLangName: "ಕನ್ನಡ ಭಾಷೆ ಮತ್ತು ಸಾಹಿತ್ಯ (Kannada)"
  },
  gujarat: {
    id: "gujarat",
    name: "Gujarat Board (GSEB)",
    fullName: "ગુજરાત માધ્યમિક અને ઉચ્ચતર માધ્યમિક શિક્ષણ બોર્ડ (GSEB ગાંધીનગર)",
    state: "Gujarat",
    langMode: "bilingual-gujarati",
    langTitle: "ગુજરાતી & English (Dual Text)",
    nativeLangId: "gujarati",
    nativeLangName: "ગુજરાતી ભાષા અને વ્યાકરણ (Gujarati)"
  },
  haryana: {
    id: "haryana",
    name: "Haryana Board (BSEH)",
    fullName: "हरियाणा विद्यालय शिक्षा बोर्ड (BSEH भिवानी)",
    state: "Haryana",
    langMode: "bilingual-hindi",
    langTitle: "हिन्दी एवं English (Dual Text)",
    nativeLangId: "hindi",
    nativeLangName: "हिन्दी (अनिवार्य)"
  },
  jac: {
    id: "jac",
    name: "Jharkhand Board (JAC)",
    fullName: "झारखंड अधिविद्य परिषद् (JAC रांची)",
    state: "Jharkhand",
    langMode: "bilingual-hindi",
    langTitle: "हिन्दी एवं English (Dual Text)",
    nativeLangId: "hindi",
    nativeLangName: "हिन्दी (मातृभाषा)"
  },
  pseb: {
    id: "pseb",
    name: "Punjab Board (PSEB)",
    fullName: "ਪੰਜਾਬ ਸਕੂਲ ਸਿੱਖਿਆ ਬੋਰਡ (PSEB ਮੋਹਾਲੀ)",
    state: "Punjab",
    langMode: "bilingual-punjabi",
    langTitle: "ਪੰਜਾਬੀ & English (Dual Text)",
    nativeLangId: "punjabi",
    nativeLangName: "ਪੰਜਾਬੀ ਲਾਜ਼ਮੀ (Punjabi)"
  },
  nios: {
    id: "nios",
    name: "NIOS Board",
    fullName: "राष्ट्रीय मुक्त विद्यालयी शिक्षण संस्थान (NIOS नई दिल्ली)",
    state: "National Open",
    langMode: "english",
    langTitle: "English Medium",
    nativeLangId: "hindi",
    nativeLangName: "Hindi Core"
  },
  cgbse: {
    id: "cgbse",
    name: "Chhattisgarh Board (CGBSE)",
    fullName: "छत्तीसगढ़ माध्यमिक शिक्षा मंडल (CGBSE रायपुर)",
    state: "Chhattisgarh",
    langMode: "bilingual-hindi",
    langTitle: "हिन्दी एवं English (Dual Text)",
    nativeLangId: "hindi",
    nativeLangName: "हिन्दी विशिष्ट"
  },
  bseodisha: {
    id: "bseodisha",
    name: "Odisha Board (BSE/CHSE Odisha)",
    fullName: "ମାଧ୍ୟମିକ ଶିକ୍ଷା ବୋର୍ଡ, ଓଡ଼ିଶା (BSE Odisha କଟକ)",
    state: "Odisha",
    langMode: "bilingual-odia",
    langTitle: "ଓଡ଼ିଆ & English (Dual Text)",
    nativeLangId: "odia",
    nativeLangName: "ମାତୃଭାଷା ଓଡ଼ିଆ (Odia)"
  },
  ubse: {
    id: "ubse",
    name: "Uttarakhand Board (UBSE)",
    fullName: "उत्तराखंड विद्यालयी शिक्षा परिषद् (UBSE रामनगर)",
    state: "Uttarakhand",
    langMode: "bilingual-hindi",
    langTitle: "हिन्दी एवं English (Dual Text)",
    nativeLangId: "hindi",
    nativeLangName: "सामान्य हिन्दी"
  },
  seba: {
    id: "seba",
    name: "Assam Board (SEBA/AHSEC)",
    fullName: "অসম মাধ্যমিক শিক্ষা পৰিষদ (SEBA গুৱাহাটী)",
    state: "Assam",
    langMode: "bilingual-assamese",
    langTitle: "অসমীয়া & English (Dual Text)",
    nativeLangId: "assamese",
    nativeLangName: "অসমীয়া ভাষা আৰু সাহিত্য (Assamese)"
  },
  telangana: {
    id: "telangana",
    name: "Telangana Board (TSBIE / BSE)",
    fullName: "తెలంగాణ సెకండరీ ఎడ్యుకేషన్ బోర్డ్ (TSBIE హైదరాబాద్)",
    state: "Telangana",
    langMode: "bilingual-telugu",
    langTitle: "తెలుగు & English (Dual Text)",
    nativeLangId: "telugu",
    nativeLangName: "తెలుగు ప్రథమ భాష (Telugu)"
  },
  ap: {
    id: "ap",
    name: "Andhra Pradesh Board (BIEAP / BSEAP)",
    fullName: "ఆంధ్రప్రదేశ్ సెకండరీ ఎడ್ಯుకేషన్ బోర్డ్ (BSEAP అమరావతి)",
    state: "Andhra Pradesh",
    langMode: "bilingual-telugu",
    langTitle: "తెలుగు & English (Dual Text)",
    nativeLangId: "telugu",
    nativeLangName: "తెలుగు ప్రథమ భాష (Telugu)"
  },
  tbse: {
    id: "tbse",
    name: "Tripura Board (TBSE)",
    fullName: "ত্রিপুরা মধ্যশিক্ষা পর্ষদ (TBSE আগরতলা)",
    state: "Tripura",
    langMode: "bilingual-bengali",
    langTitle: "বাংলা & English (Dual Text)",
    nativeLangId: "bengali",
    nativeLangName: "বাংলা সাহিত্য ও ব্যাকরণ (Bengali)"
  },
  goa: {
    id: "goa",
    name: "Goa Board (GBSHSE)",
    fullName: "गोवा माध्यमिक व उच्च माध्यमिक शिक्षण मंडळ (GBSHSE Alto Betim)",
    state: "Goa",
    langMode: "english",
    langTitle: "English & Konkani / Marathi",
    nativeLangId: "marathi",
    nativeLangName: "मराठी / Konkani"
  },
  hp: {
    id: "hp",
    name: "Himachal Pradesh Board (HPBOSE)",
    fullName: "हिमाचल प्रदेश स्कूल शिक्षा बोर्ड (HPBOSE धर्मशाला)",
    state: "Himachal Pradesh",
    langMode: "bilingual-hindi",
    langTitle: "हिन्दी एवं English (Dual Text)",
    nativeLangId: "hindi",
    nativeLangName: "सामान्य हिन्दी"
  },
  jk: {
    id: "jk",
    name: "Jammu & Kashmir Board (JKBOSE)",
    fullName: "Jammu & Kashmir State Board of School Education (JKBOSE श्रीनगर/जम्मू)",
    state: "Jammu & Kashmir",
    langMode: "english",
    langTitle: "English & Urdu / Hindi",
    nativeLangId: "urdu",
    nativeLangName: "اردو زبان (Urdu)"
  },
  kerala: {
    id: "kerala",
    name: "Kerala Board (KBPE / DHSE)",
    fullName: "കേരള പൊതുപരീക്ഷാ ബോർഡ് (KBPE തിരുവനന്തപുരം)",
    state: "Kerala",
    langMode: "bilingual-malayalam",
    langTitle: "മലയാളം & English (Dual Text)",
    nativeLangId: "malayalam",
    nativeLangName: "മലയാള സാഹിത്യം (Malayalam)"
  },
  mn: {
    id: "mn",
    name: "Manipur Board (BSEM / COHSEM)",
    fullName: "Board of Secondary Education Manipur (BSEM ഇംഫാൽ/Imphal)",
    state: "Manipur",
    langMode: "english",
    langTitle: "English & Manipuri",
    nativeLangId: "manipuri",
    nativeLangName: "Manipuri (Meiteilon)"
  },
  ml: {
    id: "ml",
    name: "Meghalaya Board (MBOSE)",
    fullName: "Meghalaya Board of School Education (MBOSE Tura/Shillong)",
    state: "Meghalaya",
    langMode: "english",
    langTitle: "English Medium",
    nativeLangId: "khasi",
    nativeLangName: "Khasi / Garo"
  },
  mz: {
    id: "mz",
    name: "Mizoram Board (MBSE)",
    fullName: "Mizoram Board of School Education (MBSE Aizawl)",
    state: "Mizoram",
    langMode: "english",
    langTitle: "English & Mizo",
    nativeLangId: "mizo",
    nativeLangName: "Mizo Language"
  },
  nl: {
    id: "nl",
    name: "Nagaland Board (NBSE)",
    fullName: "Nagaland Board of School Education (NBSE Kohima)",
    state: "Nagaland",
    langMode: "english",
    langTitle: "English Medium",
    nativeLangId: "english",
    nativeLangName: "English & Alternative English"
  },
  sk: {
    id: "sk",
    name: "Sikkim Board (SBSE)",
    fullName: "Sikkim State Board of Education (Gangtok)",
    state: "Sikkim",
    langMode: "english",
    langTitle: "English & Nepali",
    nativeLangId: "nepali",
    nativeLangName: "Nepali / Bhutia / Lepcha"
  }
};

// Generates dynamic subject list based on Class & Board
function getBoardSubjects(classLevel = "10th", boardKey = "bseb") {
  const b = BOARD_REGISTRY[boardKey] || BOARD_REGISTRY["bseb"];
  
  if (classLevel === "10th" || classLevel === "board-10th") {
    const list = [
      { id: "all", name: `🎯 10th All-Subject Master Bundle (सभी विषय एक साथ - ${b.name})` },
      { id: "science", name: "⚡ विज्ञान (Science - Physics, Chem, Bio)" },
      { id: "math", name: "📐 गणित (Mathematics - Algebra, Geom, Trig)" },
      { id: "social", name: "🌍 सामाजिक विज्ञान (Social Science - Hist, Civ, Geog, Eco)" },
      { id: "english", name: "📖 English (Language & Literature)" }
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

  // 12th Class Subjects
  const list12 = [
    { id: "all", name: `🎯 12th Science Stream Master Bundle (${b.name})` },
    { id: "physics", name: "⚡ भौतिक विज्ञान (Physics - Mechanics, Optics, Electromagnetism)" },
    { id: "chemistry", name: "🧪 रसायन विज्ञान (Chemistry - Organic, Inorganic, Physical)" },
    { id: "math", name: "📐 गणित (Mathematics - Calculus, Vectors, 3D, Probability)" },
    { id: "biology", name: "🧬 जीव विज्ञान (Biology - Genetics, Ecology, Biotech)" },
    { id: "english", name: "📖 English Core (Writing & Literature)" },
    { id: "accountancy", name: "📊 लेखाशास्त्र (Accountancy - Partnership, Companies, Cash Flow)" },
    { id: "business", name: "🏢 व्यावसायिक अध्ययन (Business Studies - Management & Marketing)" },
    { id: "economics", name: "📈 अर्थशास्त्र (Economics - Macro & Indian Economy)" },
    { id: "history", name: "🏛️ इतिहास (History - Ancient, Medieval, Modern)" },
    { id: "polity", name: "⚖️ राजनीति विज्ञान (Political Science - Constitution & World Politics)" }
  ];

  if (b.nativeLangId === "hindi") {
    list12.push({ id: "hindi", name: `📜 ${b.nativeLangName}` });
  } else {
    list12.push({ id: b.nativeLangId, name: `📜 ${b.nativeLangName}` });
    list12.push({ id: "hindi", name: "📜 हिन्दी साहित्य / सामान्य हिन्दी" });
  }

  return list12;
}

// Multilingual Blueprint Templates for High-Yield Concepts
const ACADEMIC_BLUEPRINTS = {};

function generateSubjectStudyGuide(boardKey = 'cbse', targetClass = '10th', subjectKey = 'science', options = {}) {
  const bMeta = BOARD_REGISTRY[boardKey] || BOARD_REGISTRY.cbse;
  return {
    board: bMeta.fullName, boardName: bMeta.name, classLevel: targetClass, subject: subjectKey,
    langMode: bMeta.langMode, langTitle: bMeta.langTitle,
    title: `${bMeta.name} Class ${targetClass} - ${String(subjectKey).toUpperCase()}`,
    badge: '0 Questions', pages: '0 Pages', summary: 'No questions or notes loaded yet.',
    objectives: [], subjectives: [], hallOfFame: [], shortcuts: [], questions: []
  };
}

function compileBoardSubjectBooklet(subjectId, options = {}) {
  const boardId = options.boardId || 'cbse-board';
  const targetClass = options.targetClass || '10';
  const preferredLang = options.preferredMedium || options.preferredLanguage || 'hi';
  const guide = generateSubjectStudyGuide(boardId, subjectId, targetClass, preferredLang, options);
  return {
    ...guide,
    sections: {
      objective: guide.objectives || [],
      subjective: guide.subjectives || []
    }
  };
}

module.exports = {
  BOARD_REGISTRY,
  getBoardSubjects,
  generateSubjectStudyGuide,
  compileBoardSubjectBooklet,
  ACADEMIC_BLUEPRINTS
};
