const fs = require('fs');
const Database = require('better-sqlite3');
const path = require('path');

const db = new Database(path.join(__dirname, '../db/sarkari_core.db'));

const BOARDS = [
  { id: 'cbse-board', name: 'CBSE (Central Board of Secondary Education)' },
  { id: 'pseb-punjab', name: 'PSEB (Punjab School Education Board)' },
  { id: 'bseb-bihar', name: 'BSEB (Bihar School Examination Board)' },
  { id: 'ubse-uttarakhand', name: 'UBSE (Uttarakhand Board of School Education)' },
  { id: 'upmsp-uttar-pradesh', name: 'UPMSP (Uttar Pradesh Madhyamik Shiksha Parishad)' },
  { id: 'mpbse-madhya-pradesh', name: 'MPBSE (Madhya Pradesh Board of Secondary Education)' }
];

const results = {};

for (const b of BOARDS) {
  const total = db.prepare("SELECT COUNT(*) as c FROM questions WHERE board_id = ?").get(b.id).c;
  const mcqs = db.prepare("SELECT COUNT(*) as c FROM questions WHERE board_id = ? AND question_type_id = 'single_mcq'").get(b.id).c;
  const subs = db.prepare("SELECT COUNT(*) as c FROM questions WHERE board_id = ? AND question_type_id != 'single_mcq'").get(b.id).c;

  const subjects = db.prepare(`
    SELECT 
      q.stage,
      q.subject_id,
      COALESCE(s.name, q.subject_id) as subject_name,
      SUM(CASE WHEN q.question_type_id = 'single_mcq' THEN 1 ELSE 0 END) as mcq_count,
      SUM(CASE WHEN q.question_type_id != 'single_mcq' THEN 1 ELSE 0 END) as sub_count,
      COUNT(*) as total_count
    FROM questions q
    LEFT JOIN subjects s ON q.subject_id = s.subject_id
    WHERE q.board_id = ?
    GROUP BY q.stage, q.subject_id
    ORDER BY q.stage, q.subject_id
  `).all(b.id);

  results[b.id] = {
    board_name: b.name,
    total,
    mcqs,
    subs,
    subjectsCount: subjects.length,
    subjects
  };
}

fs.writeFileSync(path.join(__dirname, 'audit_6_boards_subjects.json'), JSON.stringify(results, null, 2), 'utf8');
console.log('✅ Wrote audit_6_boards_subjects.json successfully');

db.close();
