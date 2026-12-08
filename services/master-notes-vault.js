// Clean Master Notes Vault (All legacy questions and notes cleared)
const SCIENCE_OBJECTIVES = [];
const MATHS_OBJECTIVES = [];
const GK_POLITY_OBJECTIVES = [];
const HINDI_OBJECTIVES = [];
const REASONING_OBJECTIVES = [];
const BOARD_SUBJECTIVE_2M = [];
const BOARD_SUBJECTIVE_5M = [];
const SPEED_SHORTCUTS = [];
const HALL_OF_FAME_QUESTIONS = [];

function getMasterStudyMaterial() {
  return {
    objectives: [],
    subjectives: [],
    hallOfFame: [],
    shortcuts: [],
    pages: '0 Pages'
  };
}

module.exports = {
  getMasterStudyMaterial,
  SCIENCE_OBJECTIVES,
  MATHS_OBJECTIVES,
  GK_POLITY_OBJECTIVES,
  HINDI_OBJECTIVES,
  REASONING_OBJECTIVES,
  BOARD_SUBJECTIVE_2M,
  BOARD_SUBJECTIVE_5M,
  SPEED_SHORTCUTS,
  HALL_OF_FAME_QUESTIONS
};
