// backend/scripts/freeze_25_boards.js
// Freezes the 25 unverified boards while keeping the 6 verified boards active:
// 1. CBSE (cbse-board)
// 2. PSEB (pseb-punjab)
// 3. BSEB (bseb-bihar)
// 4. UBSE (ubse-uttarakhand)
// 5. UPMSP (upmsp-uttar-pradesh)
// 6. MPBSE (mpbse-madhya-pradesh)

const path = require('path');
const Database = require('better-sqlite3');

const dbPath = path.join(__dirname, '../db/sarkari_core.db');
const db = new Database(dbPath);

const ACTIVE_BOARD_IDS = [
  'cbse-board',
  'pseb-punjab',
  'bseb-bihar',
  'ubse-uttarakhand',
  'upmsp-uttar-pradesh',
  'mpbse-madhya-pradesh'
];

console.log('❄️ FREEZING 25 UNVERIFIED BOARDS IN SARKARI CORE DB...');

// 1. Check current status
const qTotal = db.prepare('SELECT COUNT(*) as c FROM questions').get().c;
const activeQs = db.prepare(`
  SELECT COUNT(*) as c FROM questions 
  WHERE board_id IN (${ACTIVE_BOARD_IDS.map(() => '?').join(',')})
`).get(...ACTIVE_BOARD_IDS).c;

const compQs = db.prepare('SELECT COUNT(*) as c FROM questions WHERE board_id IS NULL').get().c;

const otherQs = db.prepare(`
  SELECT COUNT(*) as c FROM questions 
  WHERE board_id IS NOT NULL AND board_id NOT IN (${ACTIVE_BOARD_IDS.map(() => '?').join(',')})
`).get(...ACTIVE_BOARD_IDS).c;

console.log(`Initial Question Counts: Total=${qTotal}, 6 Boards=${activeQs}, Competitive=${compQs}, 25 Other Boards=${otherQs}`);

// 2. Perform Question Freeze
const updateQs = db.prepare(`
  UPDATE questions 
  SET is_published = 0, practice_eligible = 0, full_exam_eligible = 0, trust_status = 'FROZEN'
  WHERE board_id IS NOT NULL AND board_id NOT IN (${ACTIVE_BOARD_IDS.map(() => '?').join(',')})
`);
const qResult = updateQs.run(...ACTIVE_BOARD_IDS);
console.log(`✅ Frozen ${qResult.changes} questions across 25 boards.`);

// 3. Perform Board Freeze in boards table
const updateBoards = db.prepare(`
  UPDATE boards 
  SET active = 0, verification_status = 'FROZEN'
  WHERE board_id NOT IN (${ACTIVE_BOARD_IDS.map(() => '?').join(',')})
`);
const bResult = updateBoards.run(...ACTIVE_BOARD_IDS);
console.log(`✅ Marked ${bResult.changes} boards as active=0, verification_status='FROZEN' in boards table.`);

// Ensure active boards are active=1 and VERIFIED
const ensureActive = db.prepare(`
  UPDATE boards 
  SET active = 1, verification_status = 'VERIFIED'
  WHERE board_id IN (${ACTIVE_BOARD_IDS.map(() => '?').join(',')})
`);
ensureActive.run(...ACTIVE_BOARD_IDS);

// Ensure active 6 board questions are published, eligible, and marked VERIFIED
const ensureActiveQs = db.prepare(`
  UPDATE questions 
  SET is_published = 1, practice_eligible = 1, full_exam_eligible = 1, trust_status = 'VERIFIED'
  WHERE board_id IN (${ACTIVE_BOARD_IDS.map(() => '?').join(',')})
    AND question_type_id IN ('single_mcq', 'mcq')
`);
const mcqRes = ensureActiveQs.run(...ACTIVE_BOARD_IDS);
console.log(`✅ Ensured active MCQ questions published and VERIFIED: ${mcqRes.changes}`);

// Ensure active 6 board subjective questions have trust_status = 'VERIFIED'
const ensureSubjectives = db.prepare(`
  UPDATE questions
  SET trust_status = 'VERIFIED'
  WHERE board_id IN (${ACTIVE_BOARD_IDS.map(() => '?').join(',')})
    AND question_type_id NOT IN ('single_mcq', 'mcq')
`);
const subjRes = ensureSubjectives.run(...ACTIVE_BOARD_IDS);
console.log(`✅ Ensured active Subjective questions VERIFIED: ${subjRes.changes}`);

// 4. Integrity check
const fKeyCheck = db.prepare('PRAGMA foreign_key_check').all();
console.log(`Foreign key errors: ${fKeyCheck.length}`);

const integrity = db.prepare('PRAGMA integrity_check').get();
console.log(`Database integrity: ${integrity.integrity_check}`);

console.log('❄️ Freeze operation complete.');
