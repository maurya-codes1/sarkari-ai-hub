const Database = require('better-sqlite3');
const path = require('path');

const db = new Database(path.join(__dirname, '../db/sarkari_core.db'));

console.log('=== BOARDS TABLE SCHEMA ===');
const boardSchema = db.prepare("SELECT sql FROM sqlite_master WHERE type='table' AND name='boards'").get();
console.log(boardSchema ? boardSchema.sql : 'No boards table');

console.log('\n=== ALL BOARDS IN DATABASE ===');
const boards = db.prepare("SELECT * FROM boards").all();
console.log(`Total boards in boards table: ${boards.length}`);
console.table(boards.map(b => ({
  board_id: b.board_id,
  name: b.name || b.board_name || b.title,
  state: b.state,
  is_active: b.is_active,
  status: b.status || b.verification_status
})));

console.log('\n=== QUESTION COUNTS BY BOARD_ID ===');
const qCounts = db.prepare(`
  SELECT 
    CASE WHEN board_id IS NULL THEN 'COMPETITIVE_EXAMS (NULL)' ELSE board_id END as board,
    COUNT(*) as total_questions,
    SUM(CASE WHEN question_type_id = 'single_mcq' THEN 1 ELSE 0 END) as mcq_count,
    SUM(CASE WHEN question_type_id != 'single_mcq' THEN 1 ELSE 0 END) as subjective_count,
    SUM(CASE WHEN practice_eligible = 1 THEN 1 ELSE 0 END) as practice_eligible,
    SUM(CASE WHEN full_exam_eligible = 1 THEN 1 ELSE 0 END) as full_exam_eligible,
    SUM(CASE WHEN is_published = 1 THEN 1 ELSE 0 END) as is_published
  FROM questions 
  GROUP BY board_id
  ORDER BY total_questions DESC
`).all();
console.table(qCounts);

console.log('\n=== COMPETITIVE EXAMS BY EXAM_ID / CATEGORY ===');
const compExams = db.prepare(`
  SELECT 
    COALESCE(exam_id, 'NO_EXAM_ID') as exam,
    COUNT(*) as count
  FROM questions
  WHERE board_id IS NULL
  GROUP BY exam_id
  ORDER BY count DESC
`).all();
console.log(`Total competitive exams categories: ${compExams.length}`);
console.table(compExams.slice(0, 15));

db.close();
