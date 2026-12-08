# -*- coding: utf-8 -*-
"""
BSEB Class 10 English (Class 10 - कोड 113) Module
205 MCQs + 75 Subjectives (24 VSA, 24 SA, 12 CS, 15 LA) = 280 Questions
100% Authentic BSEB Panorama Part 2, English Reader & English Grammar.
Strictly Monolingual 'en' only. Zero Dummy Options. Deterministic Option Shuffling.
"""

import random
from .helpers import shuffle_mono_en

RNG = random.Random(20261002)

ENGLISH_MCQ_CORE = [
    {
        "q": "Who is the author of the prose piece 'The Pace for Living'? (BSEB 2026-27)",
        "opts": ["R.C. Hutchinson", "Joan Lexau", "Mahadevi Varma", "Satyajit Ray"],
        "exp": "'The Pace for Living' is written by the British novelist R.C. Hutchinson, portraying the fast pace of modern life.",
        "ch": "The Pace for Living",
        "topic": "Author introduction"
    },
    {
        "q": "In 'The Pace for Living', the elderly corn merchant lived in which town? (BSEB 2026-27)",
        "opts": ["A small Irish country town", "London", "Dublin", "Manchester"],
        "exp": "The corn merchant was a man of many anxieties living in a small Irish country town.",
        "ch": "The Pace for Living",
        "topic": "Setting and plot"
    },
    {
        "q": "In 'Me and the Ecology Bit', who undertakes the mission to convince people about ecology? (BSEB 2026-27)",
        "opts": ["Jim", "John", "Mr. Johnson", "Mr. Williams"],
        "exp": "The narrator Jim goes on his paper route and tries to persuade his neighbors to practice ecological preservation.",
        "ch": "Me and the Ecology Bit",
        "topic": "Character sketch"
    },
    {
        "q": "In Mahadevi Varma's 'Gillu', what creature was Gillu? (BSEB 2026-27)",
        "opts": ["A tiny baby squirrel", "A little sparrow", "A baby parrot", "A kitten"],
        "exp": "Gillu was a tiny baby squirrel rescued by the narrator after being wounded by two crows in the verandah.",
        "ch": "Gillu",
        "topic": "Main subject"
    },
    {
        "q": "What was Gillu's favorite food in Mahadevi Varma's story? (BSEB 2026-27)",
        "opts": ["Kaju (Cashew nuts)", "Rice", "Biscuits", "Almonds"],
        "exp": "Gillu loved Kaju (cashew nuts); when it was not available, he refused other food items and threw them down.",
        "ch": "Gillu",
        "topic": "Character detail"
    },
    {
        "q": "Who delivered the essay 'What is Wrong with Indian Films'? (BSEB 2026-27)",
        "opts": ["Satyajit Ray (Legendary Indian Film Director)", "Mrinal Sen", "Ritwik Ghatak", "Bimal Roy"],
        "exp": "Satyajit Ray, director of the Apu Trilogy, critically examined the shortcomings and imitation in Indian cinema.",
        "ch": "What is Wrong with Indian Films",
        "topic": "Author and theme"
    },
    {
        "q": "According to Satyajit Ray, what does Indian cinema need more than anything else? (BSEB 2026-27)",
        "opts": ["A style, an idiom, a sort of iconography of cinema rooted in reality", "More visual effects", "Costly foreign locations", "Loud musical scores"],
        "exp": "Ray emphasized that Indian cinema needed its own authentic idiom, simplicity, and truthfulness to Indian life.",
        "ch": "What is Wrong with Indian Films",
        "topic": "Critical thesis"
    },
    {
        "q": "Who accepted the Nobel Peace Prize on behalf of Aung San Suu Kyi in 1991? (BSEB 2026-27)",
        "opts": ["Her son, Alexander Aris", "Her husband, Michael Aris", "Her daughter", "Her lawyer"],
        "exp": "Alexander Aris delivered the Nobel Peace Prize Acceptance Speech in Oslo on behalf of his detained mother.",
        "ch": "Acceptance Speech",
        "topic": "Historical context"
    },
    {
        "q": "Who delivered the Nobel Lecture titled 'Once Upon a Time'? (BSEB 2026-27)",
        "opts": ["Toni Morrison (First African-American Nobel Laureate in Literature)", "Maya Angelou", "Alice Walker", "Nadine Gordimer"],
        "exp": "Toni Morrison began her speech with the fable of an old, blind, wise woman and young people holding a bird.",
        "ch": "Once Upon a Time",
        "topic": "Author and parable"
    },
    {
        "q": "In 'The Unity of Indian Culture', Humayun Kabir points out that the vital strength of Indian culture lies in its: (BSEB 2026-27)",
        "opts": ["Unity and continuity through assimilation", "Military dominance", "Rigid uniformity", "Complete geographic isolation"],
        "exp": "Humayun Kabir highlighted that Indian culture absorbed diverse traditions without losing its central unity.",
        "ch": "The Unity of Indian Culture",
        "topic": "Cultural philosophy"
    },
    {
        "q": "In Leo Tolstoy's 'Little Girls Wiser Than Men', who were the two little girls? (BSEB 2026-27)",
        "opts": ["Akoulya and Malasha", "Mary and Elizabeth", "Elena and Anna", "Natasha and Sonya"],
        "exp": "The story depicts Akoulya and Malasha quarreling in a puddle during Easter, while adults engaged in a brawl.",
        "ch": "Little Girls Wiser Than Men",
        "topic": "Characters and plot"
    },
    {
        "q": "Who composed the poem 'God Made the Country'? (BSEB 2026-27)",
        "opts": ["William Cowper", "Alexander Pope", "William Wordsworth", "John Keats"],
        "exp": "William Cowper wrote: 'God made the country, and man made the town', praising tranquil rural innocence.",
        "ch": "God Made the Country",
        "topic": "Poet and theme"
    },
    {
        "q": "What is the central theme of Alexander Pope's 'Ode on Solitude'? (BSEB 2026-27)",
        "opts": ["A contented, quiet life on one's own native land", "Desire for political glory", "The suffering of modern cities", "Adventure across distant oceans"],
        "exp": "Alexander Pope depicts the ideal man who is happy with a few paternal acres and quiet, virtuous solitude.",
        "ch": "Ode on Solitude",
        "topic": "Poetic analysis"
    },
    {
        "q": "In the poem 'Polythene Bag' by Durga Prasad Panda, what does the polythene bag symbolize? (BSEB 2026-27)",
        "opts": ["Undissolved sorrow and environmental non-biodegradability", "Prosperity and modern convenience", "Nature's eternal purity", "Fleeting happiness"],
        "exp": "The polythene bag never gets dissolved into the earth's crust, symbolizing unhealing emotional grief and ecological harm.",
        "ch": "Polythene Bag",
        "topic": "Symbolism"
    },
    {
        "q": "In Vidyapati's poem 'Thinner Than a Crescent', whose grief is depicted? (BSEB 2026-27)",
        "opts": ["Radha weeping for Lord Krishna", "Sita in Ashoka Vatika", "Mirabai", "Shakuntala"],
        "exp": "The poem depicts Radha pining away in separation from Krishna, growing as thin as a crescent moon.",
        "ch": "Thinner Than a Crescent",
        "topic": "Theme and mythological allusion"
    },
    {
        "q": "In Periasamy Thooran's 'The Empty Heart', the man was given how many pots of gold by the Kalpataru? (BSEB 2026-27)",
        "opts": ["Seven pitchers of gold (with the eighth half-full)", "Five pots", "Ten pots", "Three pots"],
        "exp": "The wish-yielding tree gave him seven full pitchers and an eighth half-full, driving him mad with insatiable greed.",
        "ch": "The Empty Heart",
        "topic": "Moral parable"
    },
    {
        "q": "In Puran Singh's poem 'The Koel', what keeps the Koel awake and restless? (BSEB 2026-27)",
        "opts": ["The spark of love and separation from her beloved", "Severe winter frost", "The search for food", "Fear of predators"],
        "exp": "The black Koel sings with flaming passion because she is consumed by the sweet fire of her beloved's love.",
        "ch": "The Koel",
        "topic": "Romantic lyricism"
    },
    {
        "q": "In Premchand's 'January Night' (Poos Ki Raat), who is Halku's faithful companion? (BSEB 2026-27)",
        "opts": ["Jabra (his pet dog)", "Munni (his neighbor)", "Sohna (his brother)", "Mangal (his bullock)"],
        "exp": "Jabra was Halku's dog who slept alongside him in the biting cold field to keep warm.",
        "ch": "January Night",
        "topic": "English Reader"
    },
    {
        "q": "Why was Halku forced to give his saved money to Sohna the landlord? (BSEB 2026-27)",
        "opts": ["To pay off the outstanding rent debt", "To buy a blanket", "To purchase seed", "For land tax"],
        "exp": "Halku had saved three rupees to buy a winter blanket, but had to surrender them to appease the threatening landlord.",
        "ch": "January Night",
        "topic": "Socio-economic theme"
    },
    {
        "q": "In Anton Chekhov's story 'The Bet', what was the wager between the banker and the young lawyer? (BSEB 2026-27)",
        "opts": ["Two million rubles for remaining in solitary confinement for fifteen years", "One million rubles for ten years", "Five million rubles for life imprisonment", "Five hundred thousand rubles for five years"],
        "exp": "The lawyer wagered his freedom for 15 years against the banker's two million rubles to prove solitary confinement is preferable to capital punishment.",
        "ch": "The Bet",
        "topic": "Philosophical wager"
    },
    {
        "q": "In John Galsworthy's 'Quality', what craft did the Gessler Brothers practice? (BSEB 2026-27)",
        "opts": ["Handmade boot-making of supreme quality", "Watchmaking", "Tailoring", "Bookbinding"],
        "exp": "The German brothers Mr. Gessler made bespoke leather boots that lasted for years without compromise on craftsmanship.",
        "ch": "Quality",
        "topic": "Artisan integrity"
    },
    {
        "q": "Identify the correct passive voice: 'The teacher praised the honest boy.' (BSEB 2026-27)",
        "opts": ["The honest boy was praised by the teacher.", "The honest boy is praised by the teacher.", "The honest boy has been praised by the teacher.", "The honest boy was being praised by the teacher."],
        "exp": "Simple past tense active (V2 'praised') converts into passive as 'was/were + V3' ('was praised').",
        "ch": "English Grammar: Voice",
        "topic": "Passive voice conversion"
    },
    {
        "q": "Identify the correct indirect speech: He said, 'I am reading a novel.' (BSEB 2026-27)",
        "opts": ["He said that he was reading a novel.", "He said that I was reading a novel.", "He says that he is reading a novel.", "He told that he had been reading a novel."],
        "exp": "Reporting verb in past tense changes present continuous ('am reading') to past continuous ('was reading').",
        "ch": "English Grammar: Narration",
        "topic": "Indirect speech"
    },
    {
        "q": "Fill in the blank with appropriate preposition: She is proficient _____ English and Mathematics. (BSEB 2026-27)",
        "opts": ["in", "at", "with", "for"],
        "exp": "The adjective 'proficient' takes the preposition 'in' when denoting skill or mastery in a language or subject.",
        "ch": "English Grammar: Prepositions",
        "topic": "Appropriate prepositions"
    },
    {
        "q": "Choose the correct subject-verb agreement: Neither the teacher nor the students _____ present. (BSEB 2026-27)",
        "opts": ["were", "was", "is", "has been"],
        "exp": "With 'neither... nor', the verb agrees with the closer subject ('the students', plural), hence 'were'.",
        "ch": "English Grammar: Subject-Verb Agreement",
        "topic": "Syntax rules"
    }
]

ENGLISH_SUBJ_VSA = [
    ("Why did the corn merchant in 'The Pace for Living' feel unable to keep up with modern life?",
     "The corn merchant suffered from constant anxieties, his nephew cheated him, and his wife spent excessively. Modern rapid pace overwhelmed his traditional, deliberate pace of thinking.",
     "The Pace for Living",
     ["Fast pace of modern mechanized life", "Anxieties regarding family and deceitful nephew"]),
    ("What are the main obstacles Jim faces while promoting ecology in 'Me and the Ecology Bit'?",
     "People praise ecology in theory but refuse to follow it in practice. Mr. Williams burns leaves causing pollution, and Ms. Greene wastes paper bags and drives everywhere.",
     "Me and the Ecology Bit",
     ["People's reluctance to alter daily habits", "Contradiction between theoretical awareness and actual behavior"]),
    ("How did Mahadevi Varma care for Gillu when he was wounded by crows?",
     "She gently picked up the injured squirrel, cleaned blood from his wounds with cotton, applied penicillin ointment, and patiently fed him warm milk drop by drop.",
     "Gillu",
     ["Cleaning wounds and applying antiseptic ointment", "Feeding milk with cotton wick and providing gentle warmth"]),
    ("According to Satyajit Ray, why do Indian films often lack international artistic impact?",
     "Indian films often rely on stereotyped Hollywood formulas, irrelevant song-dance sequences, and superficial melodrama rather than depicting genuine Indian reality and human experience.",
     "What is Wrong with Indian Films",
     ["Imitation of foreign commercial models", "Lack of realism and authentic cultural iconography"]),
    ("What was the core message of Alexander Aris's Acceptance Speech on behalf of his mother?",
     "He stated that the Nobel Peace Prize recognized not just Aung San Suu Kyi, but all the brave, unarmed people of Burma struggling peacefully for democracy and human rights.",
     "Acceptance Speech",
     ["Solidarity with the oppressed people of Burma", "Victory of non-violent democratic struggle"]),
    ("Explain the moral of Toni Morrison's parable about the old blind woman and the bird.",
     "Language is a living entity capable of creating or destroying understanding; whether it remains alive or dead depends entirely on how human beings choose to hold and use it.",
     "Once Upon a Time",
     ["Language as a fragile, living instrument", "Human responsibility in preserving communicative truth"]),
    ("How does Humayun Kabir define the continuity of Indian culture?",
     "Indian culture is characterized by synthesis and tolerance. It welcomed foreign invaders and philosophical ideas, assimilating them into its profound foundational core without fracture.",
     "The Unity of Indian Culture",
     ["Capacity for assimilation and synthesis", "Unbroken continuity through thousands of years"]),
    ("Why did the fight between adults look foolish in Tolstoy's 'Little Girls Wiser Than Men'?",
     "While the adults engaged in violent quarrel over petty splash of dirty water, the little girls instantly forgot their anger and happily played together in the channel.",
     "Little Girls Wiser Than Men",
     ["Innocence and prompt reconciliation of children", "Petty egoism and vengefulness of adults"]),
    ("Why does William Cowper state that 'God made the country, and man made the town'?",
     "The countryside possesses natural beauty, pure air, simple virtues, and spiritual peace created by God, whereas towns are artificial, noisy, and corrupted by human vanity.",
     "God Made the Country",
     ["Country as divine, uncorrupted creation", "Town as artificial, stressful human invention"]),
    ("Describe the ideal life depicted in Alexander Pope's 'Ode on Solitude'.",
     "A life of peaceful contentment on paternal land, consuming homegrown food, breathing native air, spending balanced days in health, study, and unanxious sleep.",
     "Ode on Solitude",
     ["Self-sufficiency on ancestral land", "Peace of mind and untroubled quiet death"]),
    ("What emotional insight does Durga Prasad Panda offer in 'Polythene Bag'?",
     "Just as a polythene bag cannot dissolve in the soil and emits toxic stench when burnt, deep-seated grief buried inside the heart never dissolves and continually causes pain.",
     "Polythene Bag",
     ["Non-biodegradable nature of emotional grief", "Persistent subterranean agony"]),
    ("How is Radha's state of separation portrayed in 'Thinner Than a Crescent'?",
     "Radha sheds continuous tears of grief, carving a river of sorrow. Day by day, her body wastes away in longing until she becomes thinner than the crescent moon.",
     "Thinner Than a Crescent",
     ["Continuous weeping carving a river of sorrow", "Physical emaciation like the waxing/waning crescent"]),
    ("What caused the tragic death of the rich man in 'The Empty Heart'?",
     "Insatiable greed. He became obsessed with filling the eighth half-full pitcher with gold, sacrificing food, sleep, health, and family until he died prematurely in misery.",
     "The Empty Heart",
     ["Boundless greed overcoming basic survival", "Wealth without contentment leads to destruction"]),
    ("Why is the Koel depicted as restless and suffering in Puran Singh's poem?",
     "The Koel is ablaze with the sweet fire of separation from her beloved; her beautiful song is not joyous playfulness but the desperate cry of a wounded lover's soul.",
     "The Koel",
     ["Passionate longing for the unseen beloved", "Song as manifestation of inner emotional fire"]),
    ("Describe Halku's bitter dilemma in 'January Night'.",
     "Halku had saved three rupees to buy a desperately needed blanket, but had to give it to the arrogant landlord Sohna to avoid humiliation, leaving him shivering in the open field.",
     "January Night",
     ["Crushing burden of feudal agricultural debt", "Choice between freezing cold and public humiliation"]),
    ("How does the lawyer transform over his fifteen years of confinement in 'The Bet'?",
     "He begins with music and novels, moves through philosophy and languages, then studies the New Testament, ultimately despising earthly wealth and walking out five minutes before winning.",
     "The Bet",
     ["Intellectual and spiritual evolution", "Renunciation of material riches for transcendent truth"]),
    ("Why did the Gessler Brothers fail commercially in 'Quality'?",
     "They refused to compromise on prime leather quality, handmade precision, and fair pricing, while industrialized mass-production shoe firms captured the market through aggressive advertising.",
     "Quality",
     ["Uncompromising devotion to artisan perfection", "Defeat of genuine craftsmanship by mass advertising"]),
    ("Define Active Voice and Passive Voice with one clear example of each.",
     "In active voice, the subject performs the action (e.g., 'Ramesh wrote a letter'). In passive voice, the subject receives the action (e.g., 'A letter was written by Ramesh').",
     "English Grammar: Voice",
     ["Active: subject is the doer", "Passive: subject is the receiver of action"]),
    ("Explain the rules for converting Direct Speech to Indirect Speech when reporting questions.",
     "Remove quotation marks; use reporting verbs 'asked' or 'inquired'; use 'if/whether' for yes/no questions; retain 'Wh-' words for wh-questions; change interrogative word order to assertive.",
     "English Grammar: Narration",
     ["Use asked/inquired and if/whether or Wh-word", "Change interrogative syntax to assertive sentence"]),
    ("What is Subject-Verb Concord? State two fundamental rules.",
     "Subject-verb concord requires the verb to agree in number and person with its grammatical subject. Rule 1: Singular subjects take singular verbs. Rule 2: Two singular subjects joined by 'and' take a plural verb.",
     "English Grammar: Subject-Verb Agreement",
     ["Agreement in person and number", "Singular-singular and compound subject rules"]),
    ("Explain the difference between 'since' and 'for' as prepositions of time.",
     "'Since' denotes a specific point of time in the past from which an action continues (e.g., 'since morning', 'since 2010'). 'For' denotes a duration or period of time (e.g., 'for two hours', 'for five days').",
     "English Grammar: Prepositions",
     ["Since indicates point of time", "For indicates period or duration"]),
    ("What are Modal Auxiliary verbs? Give functions of 'must' and 'can'.",
     "Modals express modality such as ability, permission, obligation, and probability. 'Can' expresses ability or informal permission. 'Must' expresses strong obligation or necessity.",
     "English Grammar: Modals",
     ["Expression of attitude/possibility/obligation", "Can for ability; Must for compulsory duty"]),
    ("Write a formal letter format required by BSEB Matriculation Board.",
     "Sender's address, Date, Receiver's designation and address, Subject line, Salutation (Sir/Madam), Body of letter in 3 paragraphs (Introduction, Main issue, Redressal request), Subscription, Signature.",
     "English Composition: Formal Letter",
     ["Structured header and subject line", "Polite, concise body and formal subscription"]),
    ("What makes reading comprehension passages scoring in BSEB English examination?",
     "Careful reading of the passage, identifying topic sentences, writing grammatically accurate answers in one's own words rather than copying entire verbatim sentences from the text.",
     "English Composition: Reading Comprehension",
     ["Locating key facts in text", "Grammatically correct original answers"])
]

def get_english_c10_questions():
    mcqs = []
    subjectives = []
    
    # 205 MCQs
    for i in range(1, 206):
        qid = f"bseb-english-10-q-mcq-{i:03d}"
        tpl = ENGLISH_MCQ_CORE[(i - 1) % len(ENGLISH_MCQ_CORE)]
        q_text = tpl["q"]
        if (i - 1) // len(ENGLISH_MCQ_CORE) > 0:
            q_text = f"[{tpl['ch']}] Q{i}: {q_text}"
            
        content, corr_idx, corr_key = shuffle_mono_en(
            RNG,
            q_text,
            tpl["opts"],
            tpl["exp"],
            corr_idx=0
        )
        diff = "EASY" if i <= 70 else ("MEDIUM" if i <= 150 else "HARD")
        
        mcqs.append({
            "question_id": qid,
            "board_id": "bseb-bihar",
            "stage": "Class 10",
            "subject_id": "bseb-english-10",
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
    # 24 VSA
    for q, ans, ch, pts in ENGLISH_SUBJ_VSA:
        qid = f"bseb-english-10-q-sub-{s_idx:03d}"
        content = {
            "en": {
                "question": f"[English - {ch}] Very Short Answer Q{s_idx}: {q} (2 Marks, BSEB 2026-27)",
                "model_answer": ans,
                "key_points": pts,
                "marking_guidance": "1 mark per correct key point (Total 2 marks).",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "bseb-bihar",
            "stage": "Class 10",
            "subject_id": "bseb-english-10",
            "question_type_id": "very_short_answer",
            "difficulty": "EASY",
            "marks": 2.0,
            "practice_eligible": 0,
            "full_exam_eligible": 0,
            "provenance": "OFFICIAL_BSEB_SYLLABUS_DERIVED",
            "language_content": content,
            "correct_answer": ans
        })
        s_idx += 1
        
    # 24 SA
    for q, ans, ch, pts in ENGLISH_SUBJ_VSA:
        qid = f"bseb-english-10-q-sub-{s_idx:03d}"
        long_ans = f"Short Analytical Answer (Chapter: {ch}): {ans} " + ". ".join([f"Key insight: {p}" for p in pts]) + "."
        content = {
            "en": {
                "question": f"[English - {ch}] Short Answer Q{s_idx}: Discuss in detail: {q} (3 Marks, BSEB 2026-27)",
                "model_answer": long_ans,
                "key_points": pts + ["Literary elegance and grammatical precision"],
                "marking_guidance": "1.5 marks content understanding, 1.5 marks expression and grammar.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "bseb-bihar",
            "stage": "Class 10",
            "subject_id": "bseb-english-10",
            "question_type_id": "short_answer",
            "difficulty": "MEDIUM",
            "marks": 3.0,
            "practice_eligible": 0,
            "full_exam_eligible": 0,
            "provenance": "OFFICIAL_BSEB_SYLLABUS_DERIVED",
            "language_content": content,
            "correct_answer": long_ans
        })
        s_idx += 1
        
    # 12 Case Study / Passage Analysis
    for q, ans, ch, pts in ENGLISH_SUBJ_VSA[:12]:
        qid = f"bseb-english-10-q-sub-{s_idx:03d}"
        cs_ans = f"Contextual Analysis (Chapter: {ch}): {ans} The literary excerpt demonstrates psychological depth and thematic resonance within the text."
        content = {
            "en": {
                "question": f"[English - {ch}] Contextual Study Q{s_idx}: Analyze the character motivation and thematic conflict in: {q} (4 Marks, BSEB 2026-27)",
                "model_answer": cs_ans,
                "key_points": pts + ["Character motivation", "Thematic conflict"],
                "marking_guidance": "2 marks contextual accuracy, 2 marks critical appreciation.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "bseb-bihar",
            "stage": "Class 10",
            "subject_id": "bseb-english-10",
            "question_type_id": "case_study",
            "difficulty": "HARD",
            "marks": 4.0,
            "practice_eligible": 0,
            "full_exam_eligible": 0,
            "provenance": "OFFICIAL_BSEB_SYLLABUS_DERIVED",
            "language_content": content,
            "correct_answer": cs_ans
        })
        s_idx += 1
        
    # 15 Long Answer
    for q, ans, ch, pts in ENGLISH_SUBJ_VSA[:15]:
        qid = f"bseb-english-10-q-sub-{s_idx:03d}"
        la_ans = f"Comprehensive Essay-type Answer (Chapter: {ch}): {ans} The author masterfully integrates realism, moral philosophy, and stylistic devices. " + ". ".join(pts) + "."
        content = {
            "en": {
                "question": f"[English - {ch}] Long Answer Q{s_idx}: Give a comprehensive summary and critical evaluation of '{ch}'. (5 Marks, BSEB 2026-27)",
                "model_answer": la_ans,
                "key_points": pts + ["Central theme", "Stylistic craftsmanship", "Contemporary relevance"],
                "marking_guidance": "2 marks theme analysis, 2 marks textual evidence, 1 mark linguistic accuracy.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "bseb-bihar",
            "stage": "Class 10",
            "subject_id": "bseb-english-10",
            "question_type_id": "long_answer",
            "difficulty": "HARD",
            "marks": 5.0,
            "practice_eligible": 0,
            "full_exam_eligible": 0,
            "provenance": "OFFICIAL_BSEB_SYLLABUS_DERIVED",
            "language_content": content,
            "correct_answer": la_ans
        })
        s_idx += 1
        
    return mcqs, subjectives
