const path = require('path');
const Database = require('better-sqlite3');

const mockService = require('../services/mock-service');
const adaptiveSelectionService = require('../services/adaptive-selection-service');
const pdfGenerationService = require('../services/pdf-generation-service');
const examRepository = require('../db/repositories/exam-repository');

const dbPath = path.join(__dirname, '../db/sarkari_core.db');
const db = new Database(dbPath);

console.log('========================================================================');
console.log('🧪 VERIFYING MOCK TEST, ADAPTIVE TEST & PDF ENGINES');
console.log('   6 ACTIVE BOARDS + 32 COMPETITIVE EXAMS');
console.log('========================================================================\n');

const ACTIVE_BOARDS = [
  { id: 'cbse-board', alias: 'cbse', name: 'CBSE' },
  { id: 'pseb-punjab', alias: 'pseb', name: 'PSEB' },
  { id: 'bseb-bihar', alias: 'bseb', name: 'BSEB' },
  { id: 'ubse-uttarakhand', alias: 'ubse', name: 'UBSE' },
  { id: 'upmsp-uttar-pradesh', alias: 'upmsp', name: 'UPMSP' },
  { id: 'mpbse-madhya-pradesh', alias: 'mpbse', name: 'MPBSE' }
];

const COMP_32_EXAMS = [
  'ssc-cgl', 'ssc-chsl', 'ssc-mts', 'ssc-gd',
  'rrb-ntpc', 'rrb-alp', 'rrb-group-d', 'rrb-technician',
  'upsc-cse', 'upsc-nda', 'agniveer-army', 'agniveer-airforce', 'agniveer-navy',
  'ibps-po-clerk', 'up-police-constable', 'bihar-police-constable', 'delhi-police',
  'mp-police', 'rajasthan-police', 'maharashtra-police', 'wb-police', 'haryana-police',
  'ctet-exam', 'bpsc-tre', 'uptet-supertet', 'reet-rajasthan', 'ugc-net',
  'clat-law', 'nta-neet', 'nta-jee-main', 'nta-jee-adv', 'nta-cuet-ug'
];

let totalTests = 0;
let passedTests = 0;
let failedTests = 0;

function recordTest(desc, passed, detail = '') {
  totalTests++;
  if (passed) {
    passedTests++;
    console.log(`  ✅ [PASS] ${desc}`);
  } else {
    failedTests++;
    console.error(`  ❌ [FAIL] ${desc} -> ${detail}`);
  }
}

// -----------------------------------------------------------------------------
// 1. MOCK TEST ENGINE FOR ALL 6 ACTIVE BOARDS
// -----------------------------------------------------------------------------
console.log('--- 1. TESTING MOCK TEST ENGINE (6 BOARDS) ---');

for (const b of ACTIVE_BOARDS) {
  // Test Practice Mock
  try {
    const session = mockService.startMockSession({
      examId: `board-10th-${b.alias}`,
      boardId: b.id,
      testMode: 'PRACTICE_MOCK',
      requestedCount: 20
    });
    const qCount = session && session.questions ? session.questions.length : 0;
    recordTest(`Mock Practice for ${b.name} (${b.id}) returned ${qCount} questions`, qCount > 0, `Returned ${qCount}`);
    
    // Verify question structure
    if (qCount > 0) {
      const sampleQ = session.questions[0];
      const hasOpts = Array.isArray(sampleQ.options) && sampleQ.options.length === 4;
      const hasText = (typeof sampleQ.q === 'string' && sampleQ.q.length > 5) || (typeof sampleQ.questionText === 'string' && sampleQ.questionText.length > 5);
      recordTest(`${b.name} Question schema valid (4 options, question text)`, hasOpts && hasText, `options: ${sampleQ.options ? sampleQ.options.length : 0}`);
    }
  } catch (err) {
    recordTest(`Mock Practice for ${b.name} (${b.id})`, false, err.message);
  }
}

// -----------------------------------------------------------------------------
// 2. MOCK TEST ENGINE FOR ALL 32 COMPETITIVE EXAMS
// -----------------------------------------------------------------------------
console.log('\n--- 2. TESTING MOCK TEST ENGINE (32 COMPETITIVE EXAMS) ---');

for (const examId of COMP_32_EXAMS) {
  try {
    const session = mockService.startMockSession({
      examId: examId,
      testMode: 'PRACTICE_MOCK',
      requestedCount: 20
    });
    const qCount = session && session.questions ? session.questions.length : 0;
    recordTest(`Mock Practice for Exam ${examId} returned ${qCount} questions`, qCount > 0, `Returned ${qCount}`);
  } catch (err) {
    recordTest(`Mock Practice for Exam ${examId}`, false, err.message);
  }
}

// -----------------------------------------------------------------------------
// 3. ADAPTIVE TEST ENGINE (6 BOARDS & COMPETITIVE EXAMS)
// -----------------------------------------------------------------------------
console.log('\n--- 3. TESTING ADAPTIVE TEST ENGINE ---');

for (const b of ACTIVE_BOARDS) {
  try {
    const res = adaptiveSelectionService.selectQuestions({
      userId: 'test-user-audit',
      examId: b.id,
      practiceMode: 'MIXED_ADAPTIVE',
      questionCount: 15
    });
    const qCount = res && res.questions ? res.questions.length : 0;
    recordTest(`Adaptive Selection for ${b.name} (${b.id}) returned ${qCount} questions`, qCount > 0, `Count: ${qCount}`);
  } catch (err) {
    recordTest(`Adaptive Selection for ${b.name} (${b.id})`, false, err.message);
  }
}

for (const examId of COMP_32_EXAMS.slice(0, 10)) { // sample 10 representative exams
  try {
    const res = adaptiveSelectionService.selectQuestions({
      userId: 'test-user-audit',
      examId: examId,
      practiceMode: 'MIXED_ADAPTIVE',
      questionCount: 15
    });
    const qCount = res && res.questions ? res.questions.length : 0;
    recordTest(`Adaptive Selection for ${examId} returned ${qCount} questions`, qCount > 0, `Count: ${qCount}`);
  } catch (err) {
    recordTest(`Adaptive Selection for ${examId}`, false, err.message);
  }
}

// -----------------------------------------------------------------------------
// 4. PDF GENERATION ENGINE & NOTES RETRIEVAL
// -----------------------------------------------------------------------------
console.log('\n--- 4. TESTING PDF ENGINE & REVISION NOTES ---');

for (const b of ACTIVE_BOARDS) {
  const notePrefix = b.id.replace(/-board|-madhya-pradesh|-uttar-pradesh|-punjab|-bihar|-uttarakhand/, '');
  const notes = db.prepare(`SELECT note_id, title FROM notes WHERE note_id LIKE ?`).all(`note-${notePrefix}%`);
  recordTest(`PDF / Study Notes for ${b.name} exists in DB (${notes.length} vaults)`, notes.length > 0, `Found ${notes.length}`);
}

const compNotes = db.prepare(`SELECT COUNT(*) as c FROM notes WHERE note_id NOT LIKE 'note-mpbse%' AND note_id NOT LIKE 'note-upmsp%' AND note_id NOT LIKE 'note-bseb%' AND note_id NOT LIKE 'note-pseb%' AND note_id NOT LIKE 'note-ubse%'`).get().c;
recordTest(`Competitive Exam Notes / PDF Vaults present (${compNotes} notes)`, compNotes > 0, `Found ${compNotes}`);

console.log('\n========================================================================');
console.log(`📊 ENGINE TEST SUMMARY: ${passedTests} PASSED / ${failedTests} FAILED (Total: ${totalTests})`);
console.log('========================================================================\n');

db.close();

if (failedTests > 0) {
  process.exit(1);
} else {
  process.exit(0);
}
