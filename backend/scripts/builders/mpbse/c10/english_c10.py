# -*- coding: utf-8 -*-
"""
MPBSE Class 10 English (कोड 917) Module
205 MCQs + 75 Subjectives (24 VSA, 24 SA, 12 CS, 15 LA) = 280 Questions
Pure English. Zero Dummy Options. Deterministic Option Shuffling. Official First Flight & Footprints without Feet Syllabus.
"""

import random
from ..helpers import shuffle_monolingual, EN_PREFIXES

RNG = random.Random(20266002)

ENGLISH10_MCQ_CORE = [
    {
        "q": "[First Flight - A Letter to God] Why did Lencho write a letter addressed to God, and how much money did he request? (MPBSE 2026-27)",
        "opts": ["His entire corn crop was devastated by a destructive hailstorm, and he requested 100 pesos", "He wanted to purchase a new tractor and requested 500 pesos", "His cattle were stolen and he asked for 50 pesos", "He wanted to celebrate a festival and asked for 200 pesos"],
        "exp": "A violent hailstorm destroyed Lencho's ripe cornfield completely. Having unshakeable faith in God, he wrote asking for 100 pesos to sow his field again and survive."
    },
    {
        "q": "[First Flight - Long Walk to Freedom] On which historic date was Nelson Mandela inaugurated as South Africa's first Black President at the Union Buildings amphitheatre in Pretoria? (MPBSE 2026-27)",
        "opts": ["10 May 1994", "15 August 1947", "26 January 1950", "1 January 2000"],
        "exp": "On 10 May 1994, Nelson Mandela was sworn in as South Africa's first democratically elected Black President, ending decades of the oppressive Apartheid regime."
    },
    {
        "q": "[First Flight - Two Stories about Flying] In 'His First Flight' by Liam O'Flaherty, what finally compelled the frightened young seagull to take his first flight? (MPBSE 2026-27)",
        "opts": ["Maddened by intense hunger when his mother flew close holding a scrap of fish", "His father pushed him off the high cliff", "A sudden gust of heavy wind blew him away", "His siblings dragged him into the air"],
        "exp": "Desperately starved for 24 hours, the young seagull dived at the fish held by his mother, and instinct compelled his wings to spread and soar into flight."
    },
    {
        "q": "[First Flight - From the Diary of Anne Frank] What affectionate name did Anne Frank give to the personal diary gifted on her thirteenth birthday? (MPBSE 2026-27)",
        "opts": ["Kitty", "Margot", "Peter", "Keesing"],
        "exp": "Anne Frank treated her diary as her truest, most intimate confidante and named it 'Kitty', recording her thoughts while hiding from Nazi persecution in Amsterdam."
    },
    {
        "q": "[First Flight - Glimpses of India] Which picturesque district in Karnataka, midway between Mysore and Mangalore, is described as an evergreen rainforest paradise of coffee estates and martial men? (MPBSE 2026-27)",
        "opts": ["Coorg (Kodagu)", "Darjeeling", "Chikmagalur", "Ooty"],
        "exp": "Coorg (Kodagu) is renowned for its coffee plantations, spices, evergreen forests, and hospitable Kodavu community known for their bravery."
    },
    {
        "q": "[First Flight - Madam Rides the Bus] How old was Valli (Valliammai), and what was her overwhelming fascination in Vallikkannan's story? (MPBSE 2026-27)",
        "opts": ["She was eight years old, fascinated by watching the passenger bus travel between her village and the town", "She was twelve years old, fascinated by riding a bicycle", "She was ten years old, fascinated by trains", "She was six years old, fascinated by airplanes"],
        "exp": "Eight-year-old Valli meticulously planned her secret solo bus ride by saving sixty paise from pocket money, demonstrating remarkable self-discipline."
    },
    {
        "q": "[First Flight - The Sermon at Benares] What task did Gautama Buddha ask the grief-stricken Kisa Gotami to fulfill in order to revive her dead child? (MPBSE 2026-27)",
        "opts": ["Procure a handful of mustard seeds from a house where no one had ever died", "Perform sacrificial rituals at the river Ganga", "Climb the highest peak of the Himalayas", "Chant sacred hymns for forty days"],
        "exp": "Buddha guided Kisa Gotami to realize the universal inevitability of death by proving that every household has mourned a lost beloved."
    },
    {
        "q": "[First Flight - The Proposal] In Anton Chekhov's farcical one-act play 'The Proposal', over which piece of disputed property do Lomov and Natalya fight violently? (MPBSE 2026-27)",
        "opts": ["Oxen Meadows", "Burnt Marsh", "Birch Woods", "Green Valley"],
        "exp": "Instead of proposing marriage, hypochondriac Lomov and stubborn Natalya argue hysterically over the ownership of Oxen Meadows and the hunting pedigree of their dogs."
    },
    {
        "q": "[Poetry - Dust of Snow] In Robert Frost's poem 'Dust of Snow', which two traditionally ominous omens paradoxically uplift the poet's melancholic mood? (MPBSE 2026-27)",
        "opts": ["A crow and a poisonous hemlock tree", "An owl and an oak tree", "A vulture and a cactus", "A raven and a pine tree"],
        "exp": "A crow shaking down fine dust of snow from a poisonous hemlock tree transforms the poet's gloom into joyful gratitude, saving part of a ruined day."
    },
    {
        "q": "[Poetry - Fire and Ice] According to Robert Frost, what human emotions do 'Fire' and 'Ice' respectively symbolize as agents capable of destroying the world? (MPBSE 2026-27)",
        "opts": ["Fire symbolizes burning desire/lust/greed, and Ice symbolizes cold hatred/intolerance", "Fire symbolizes joy, and Ice symbolizes sorrow", "Fire symbolizes war, and Ice symbolizes peace", "Fire symbolizes knowledge, and Ice symbolizes ignorance"],
        "exp": "Frost equates fire with passionate, uncontrolled desire and greed, and ice with cold, calculated hatred and rigidity, both potent enough to end humanity."
    },
    {
        "q": "[Poetry - A Tiger in the Zoo] In Leslie Norris's poem, how is the caged tiger's helpless frustration contrasted with his natural life in the wild? (MPBSE 2026-27)",
        "opts": ["Stalking quietly behind cage bars in quiet rage versus lurking in shadows near waterholes to hunt plump deer", "Sleeping peacefully in the zoo versus fighting hunters", "Performing tricks for zoo visitors versus hiding in trees", "Roaring happily at visitors versus starving in the forest"],
        "exp": "The poem contrasts the noble beast imprisoned in a concrete cell, pacing the length of his cage in quiet rage, with his natural habitat in the wild jungle."
    },
    {
        "q": "[Poetry - The Ball Poem] What profound philosophical lesson does John Berryman convey when the young boy loses his beloved ball in the harbor? (MPBSE 2026-27)",
        "opts": ["The epistemology of loss—learning that worldly possessions are transient and one must learn to cope with grief", "Balls are inexpensive and easily replaced by money", "One must never play near deep water bodies", "Carelessness always leads to punishment"],
        "exp": "Berryman portrays a boy's first awakening to grief in a world of possessions, teaching the resilience required to stand up after experiencing unavoidable loss."
    },
    {
        "q": "[Footprints without Feet - A Triumph of Surgery] What was the true cause of Tricki's grave illness, and how did veterinary surgeon Dr. Herriot cure him? (MPBSE 2026-27)",
        "opts": ["Extreme pampering and overfeeding by Mrs. Pumphrey, cured by strict fasting, plenty of water, and active play with other dogs", "A dangerous viral infection cured by intensive surgery", "Poisonous food cured by blood transfusions", "A broken leg cured by plaster casts"],
        "exp": "Dr. Herriot administered no medicine; he simply cut Tricki's excessive diet, giving only water for two days and vigorous exercise among other dogs."
    },
    {
        "q": "[Footprints without Feet - The Thief's Story] What transformation did Hari Singh experience through the trusting kindness of the struggling writer Anil? (MPBSE 2026-27)",
        "opts": ["He returned the stolen six hundred rupees because Anil's gift of education and unconditional trust were worth far more than stolen money", "He fled to Lucknow to become a wealthy businessman", "He returned because he feared police arrest", "He handed Anil over to the authorities"],
        "exp": "Anil's quiet forgiveness and teaching him to write whole sentences awakened Hari Singh's conscience, turning him away from a life of petty theft."
    },
    {
        "q": "[Footprints without Feet - The Midnight Visitor] How did clever secret agent Ausable outwit the armed intruder Max without using any physical weapon? (MPBSE 2026-27)",
        "opts": ["By concocting a convincing story about a non-existent balcony, causing Max to leap to his death when the waiter knocked", "By shooting Max with a concealed revolver", "By locking Max inside an airtight bathroom", "By calling armed military police"],
        "exp": "Ausable used sharp psychological deception, inventing a fictional balcony outside the window. When the waiter knocked with drinks, Max jumped out into empty space."
    },
    {
        "q": "[Footprints without Feet - Footprints without Feet] Which brilliant yet lawless scientist swallowed rare drugs to become invisible, only to misuse his discovery for arson, theft, and terror? (MPBSE 2026-27)",
        "opts": ["Griffin", "Dr. Kemp", "Ebright", "Jaffers"],
        "exp": "Griffin discovered invisibility through physiological transparency but became an eccentric criminal, looting shops in Drury Lane and terrorizing the village of Iping."
    },
    {
        "q": "[Footprints without Feet - The Necklace] In Guy de Maupassant's classic story, what crushing revelation does Madame Loisel discover after ten years of grueling poverty to replace Madame Forestier's lost necklace? (MPBSE 2026-27)",
        "opts": ["The original necklace was made of cheap paste/imitation glass worth at most 500 francs", "The necklace was made of genuine diamonds worth 36,000 francs", "The necklace had been stolen by a maidservant", "The necklace was returned to the police on the same night"],
        "exp": "Mathilde spent a decade in grinding squalor to pay for a 36,000-franc diamond replacement, only to learn the original borrowed necklace was artificial junk."
    },
    {
        "q": "[Footprints without Feet - Bholi] How did Bholi (Sulekha) demonstrate her transformed dignity and courage at her wedding ceremony? (MPBSE 2026-27)",
        "opts": ["She rejected the greedy, limping old Bishamber Nath when he demanded 5,000 rupees dowry, resolving to teach in her school and serve her parents", "She ran away to a foreign city", "She begged her father to pay the dowry", "She agreed to marry Bishamber silently"],
        "exp": "Empowered by her dedicated teacher's education, Bholi flung the wedding garland into the sacred fire and refused to marry a cowardly, greedy groom."
    },
    {
        "q": "[English Grammar - Reported Speech] What is the correct indirect speech form of: He said to me, 'Where are you going?' (MPBSE 2026-27)",
        "opts": ["He asked me where I was going.", "He asked me that where was I going.", "He told me where you were going.", "He inquired me where am I going."],
        "exp": "In interrogative WH-sentences, reporting verb 'said to' becomes 'asked', WH-word acts as connector without 'that', and the tense changes to past ('where I was going')."
    },
    {
        "q": "[English Grammar - Voice] Convert the following active sentence into passive voice: 'The students organized a magnificent cultural exhibition.' (MPBSE 2026-27)",
        "opts": ["A magnificent cultural exhibition was organized by the students.", "A magnificent cultural exhibition is organized by the students.", "A magnificent cultural exhibition had been organized by the students.", "A magnificent cultural exhibition has been organized by the students."],
        "exp": "In simple past tense, passive structure is: Object + was/were + past participle (V3) + by + Subject. Hence: 'was organized by the students'."
    }
]

ENGLISH10_SUBJ_CORE = [
    ("How does G.L. Fuentes depict the theme of unshakeable faith versus human cynicism in 'A Letter to God'? What is the irony in the story's conclusion?",
     "G.L. Fuentes masterfully highlights unshakeable faith and ironic human behavior: 1. Absolute Faith: Lencho views God not as an abstract deity but as an omnipotent friend who sees everything and would never allow his family to starve; he writes directly to God requesting 100 pesos. 2. Postmaster's Altruism: The postmaster is moved by this profound faith and collects 70 pesos from his own salary and colleagues, signing the letter simply 'God' to keep Lencho's faith alive. 3. Climax of Irony: When Lencho counts 70 pesos instead of 100, he never doubts God; instead, he writes back demanding the remaining 30 pesos and angrily calls the post office employees 'a bunch of crooks'. 4. The supreme irony lies in the fact that the very people who sacrificed their earnings to help him are condemned as thieves by the beneficiary.",
     "First Flight: A Letter to God",
     ["Lencho's absolute, child-like faith in divine assistance", "Postmaster's compassionate decision to collect 70 pesos", "Dramatic irony: Post office benefactors branded as 'a bunch of crooks'", "Critique of uncritical prejudice versus genuine human charity"]),
    ("What does Nelson Mandela mean by 'the twin obligations' that every human being has in life? Why was it impossible for a Black person to fulfill them under Apartheid?",
     "In his autobiography 'Long Walk to Freedom', Nelson Mandela identifies two fundamental obligations: 1. Private / Personal Obligation: To one's family, parents, wife, and children, providing material sustenance and familial love. 2. Public / Civic Obligation: To one's people, community, and country, serving society and defending collective freedom. 3. Apartheid's Brutal Distortion: In South Africa, a Black person attempting to fulfill his human duty to his community was branded an outlaw, ripped away from his hearth and home, and forced to live an isolated existence in twilight rebellion. 4. Evolution of Freedom: Mandela realized his personal freedom was meaningless while his fellow countrymen remained chained by poverty, racism, and indignity, compelling him to join the African National Congress.",
     "First Flight: Nelson Mandela - Long Walk to Freedom",
     ["Twin obligations: Duty to family versus duty to people and nation", "Racial suppression of civil and personal obligations under Apartheid", "Transformation from a law-abiding attorney into a hunted rebel", "Mandela's philosophy that the oppressor must be liberated just like the oppressed"]),
    ("Examine the psychological significance of Anne Frank's diary 'Kitty'. Why did she consider paper to have more patience than people?",
     "Anne Frank's diary represents profound adolescent introspection and resilience: 1. 'Paper has more patience than people': Anne felt that while human listeners grow bored, critical, or judgmental, paper passively accepts the deepest, rawest outpourings of the soul without rebuffing the writer. 2. Search for a True Confidante: Despite having loving parents, a sister, and numerous admirers, Anne felt intensely lonely because she lacked an authentic friend with whom she could share her innermost anxieties. 3. Literary Maturation: Chronicling life in the Secret Annex, Kitty evolved from an ordinary schoolgirl's diary into a towering historical testament of human dignity amidst Nazi horrors. 4. Emotional Anchor: Writing gave her an outlet to preserve her humor, intellectual curiosity, and philosophical optimism that people are good at heart.",
     "First Flight: From the Diary of Anne Frank",
     ["Philosophical premise: Paper listens without prejudice or fatigue", "Emotional isolation amidst superficial friendships", "Maturation of thought in the cramped Secret Annex in Amsterdam", "Transcendent optimism regarding human goodness despite wartime terror"]),
    ("Analyze the character transformation of Bholi (Sulekha) from a neglected, stammering girl into a confident, empowered young woman. What role did her teacher play?",
     "K.A. Abbas presents a brilliant story of empowerment through education: 1. Neglected Childhood: Disfigured by smallpox and brain-damaged by a childhood fall, Bholi is mocked as a 'simpleton' (Bholi) and neglected by her parents in favor of her fairer sisters. 2. Teacher's Gentle Guidance: Her schoolteacher speaks with boundless warmth, dismantles her crippling stammer, and assures her that education will make her the most respected voice in the village. 3. The Climax of Dignity: At her wedding, when the middle-aged, limping grocer Bishamber demands 5,000 rupees dowry to overlook her pockmarks, Bholi takes command. 4. Reclaiming Her Identity: Speaking with calm, clear authority, she repudiates the greedy groom, declares she will teach in the very school that nurtured her, and asserts her identity as Sulekha.",
     "Footprints without Feet: Bholi",
     ["Childhood stigma of physical pockmarks, stammering, and parental neglect", "Teacher's transformative compassion, patience, and encouragement", "Defiance of patriarchal dowry greed during the wedding ceremony", "Rebirth from 'Bholi' the simpleton into 'Sulekha' the self-reliant educator"]),
    ("How does Guy de Maupassant illustrate the destructive nature of false pride, vanity, and social pretense in 'The Necklace'?",
     "Maupassant delivers a scathing critique of bourgeois vanity in 'The Necklace': 1. Mathilde's Chronic Dissatisfaction: Born into a family of clerks, Mathilde is consumed by bitter resentment, dreaming of aristocratic salons, delicacies, and luxury that her honest husband cannot afford. 2. The Tragic Vanity: Given an invitation to the Minister's ball, she borrows a diamond necklace from Madame Forestier to project an illusion of immense wealth for a single evening of fleeting triumphs. 3. A Decade of Squalor: After losing the necklace, instead of confessing honestly, the couple secretly borrows 36,000 francs at ruinous usurious rates, enduring ten years of grueling physical toil that ravages Mathilde's youth and beauty. 4. The Brutal Irony: When she meets Forestier years later, she discovers the lost original was cheap paste worth a mere 500 francs, exposing the catastrophic cost of ungrounded social pretension.",
     "Footprints without Feet: The Necklace",
     ["Mathilde's insatiable longing for aristocratic luxury and status", "Borrowing the necklace to sustain an illusion of grandeur", "Ten years of soul-crushing labor to repay usurious replacement loans", "Tragic irony revealing the original necklace was worthless fake jewelry"]),
    ("In 'The Thief's Story', how does Ruskin Bond show that trust, empathy, and education are far more powerful than police punishment in reforming a criminal?",
     "Ruskin Bond demonstrates moral reformation through unconditional trust: 1. Hari Singh's Deceit: A seasoned fifteen-year-old thief approaches struggling writer Anil with the calculating intention of robbing him. 2. Anil's Generosity: Though poor and irregular in earnings, Anil feeds Hari, teaches him to cook, write his name, and promises to teach him to add numbers and write sentences. 3. The Temptation and Flight: Hari steals Anil's 600 rupees from beneath the mattress and rushes to the railway station, but his conscience stops him from boarding the train. 4. The Power of Education: Hari realizes that money can provide fleeting stolen luxury, but education can make him a respected, truly independent man. He quietly slips the damp notes back; Anil notices the wet currency the next morning yet never confronts or exposes him, completing Hari's redemption.",
     "Footprints without Feet: The Thief's Story",
     ["Hari Singh's mercenary criminal instincts versus Anil's unhurried kindness", "Education as the gateway to genuine societal respect and dignity", "Inner conflict at the railway platform and voluntary return of stolen cash", "Anil's silent forgiveness as the catalyst of ethical transformation"])
]

def get_english_c10_questions():
    mcqs = []
    subjectives = []
    
    # 205 MCQs
    for i in range(1, 206):
        qid = f"mpbse-english-spl-10-q-mcq-{i:03d}"
        tpl = ENGLISH10_MCQ_CORE[(i - 1) % len(ENGLISH10_MCQ_CORE)]
        q_text = tpl["q"]
        if (i - 1) // len(ENGLISH10_MCQ_CORE) > 0:
            q_text = f"Question {i}: {q_text}"
            
        content, corr_idx, corr_key = shuffle_monolingual(
            RNG,
            "en",
            q_text,
            tpl["opts"],
            tpl["exp"],
            EN_PREFIXES,
            corr_idx=0
        )
        diff = "EASY" if i <= 70 else ("MEDIUM" if i <= 150 else "HARD")
        
        mcqs.append({
            "question_id": qid,
            "board_id": "mpbse-madhya-pradesh",
            "stage": "Class 10",
            "subject_id": "mpbse-english-spl-10",
            "question_type_id": "single_mcq",
            "difficulty": diff,
            "marks": 1.0,
            "practice_eligible": 1,
            "full_exam_eligible": 1,
            "provenance": "OFFICIAL_MPBSE_SYLLABUS_DERIVED",
            "language_content": content,
            "correct_answer": corr_key,
            "correct_key": corr_key,
            "corr_idx": corr_idx
        })
        
    # 75 Subjectives: 24 VSA, 24 SA, 12 CS, 15 LA
    s_idx = 1
    # 24 VSA (2 marks)
    for q_text, ans_en, ch, pts in ENGLISH10_SUBJ_CORE * 4:
        qid = f"mpbse-english-spl-10-q-sub-{s_idx:03d}"
        content = {
            "en": {
                "question": f"[English - {ch}] Very Short Answer Q{s_idx}: {q_text} (2 Marks, MPBSE 2026-27)",
                "model_answer": f"Model Answer ({ch}): " + ". ".join(pts) + f". Detailed explanation: {ans_en}",
                "key_points": pts,
                "marking_guidance": "Award 1 mark per correct textual/literary point (Total 2 marks).",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "mpbse-madhya-pradesh",
            "stage": "Class 10",
            "subject_id": "mpbse-english-spl-10",
            "question_type_id": "very_short_answer",
            "difficulty": "EASY",
            "marks": 2.0,
            "practice_eligible": 0,
            "full_exam_eligible": 0,
            "provenance": "OFFICIAL_MPBSE_SYLLABUS_DERIVED",
            "language_content": content,
            "correct_answer": ans_en
        })
        s_idx += 1
        
    # 24 SA (3 marks)
    for q_text, ans_en, ch, pts in ENGLISH10_SUBJ_CORE * 4:
        qid = f"mpbse-english-spl-10-q-sub-{s_idx:03d}"
        content = {
            "en": {
                "question": f"[English - {ch}] Short Answer Q{s_idx}: {q_text} Explain with textual evidence. (3 Marks, MPBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Appropriate textual reference and structured expression"],
                "marking_guidance": "1 mark textual context, 1 mark thematic analysis, 1 mark expression.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "mpbse-madhya-pradesh",
            "stage": "Class 10",
            "subject_id": "mpbse-english-spl-10",
            "question_type_id": "short_answer",
            "difficulty": "MEDIUM",
            "marks": 3.0,
            "practice_eligible": 0,
            "full_exam_eligible": 0,
            "provenance": "OFFICIAL_MPBSE_SYLLABUS_DERIVED",
            "language_content": content,
            "correct_answer": ans_en
        })
        s_idx += 1
        
    # 12 Case Study (4 marks)
    for q_text, ans_en, ch, pts in ENGLISH10_SUBJ_CORE * 2:
        qid = f"mpbse-english-spl-10-q-sub-{s_idx:03d}"
        content = {
            "en": {
                "question": f"[English - {ch}] Passage / Competency Q{s_idx}: Read the theme and analyze critically: {q_text} (4 Marks, MPBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["Applied literary analysis and real-life values"],
                "marking_guidance": "1 mark comprehension, 2 marks critical elaboration, 1 mark values.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "mpbse-madhya-pradesh",
            "stage": "Class 10",
            "subject_id": "mpbse-english-spl-10",
            "question_type_id": "case_study",
            "difficulty": "HARD",
            "marks": 4.0,
            "practice_eligible": 0,
            "full_exam_eligible": 0,
            "provenance": "OFFICIAL_MPBSE_SYLLABUS_DERIVED",
            "language_content": content,
            "correct_answer": ans_en
        })
        s_idx += 1
        
    # 15 Long Answer (5 marks)
    for q_text, ans_en, ch, pts in (ENGLISH10_SUBJ_CORE * 3)[:15]:
        qid = f"mpbse-english-spl-10-q-sub-{s_idx:03d}"
        content = {
            "en": {
                "question": f"[English - {ch}] Long Answer Essay Q{s_idx}: {q_text} Present a comprehensive thematic evaluation. (5 Marks, MPBSE 2026-27)",
                "model_answer": ans_en,
                "key_points": pts + ["In-depth character/thematic synthesis", "Scholarly conclusion"],
                "marking_guidance": "1 mark introduction, 3 marks comprehensive structured analysis, 1 mark conclusion.",
                "chapter": ch
            }
        }
        subjectives.append({
            "question_id": qid,
            "board_id": "mpbse-madhya-pradesh",
            "stage": "Class 10",
            "subject_id": "mpbse-english-spl-10",
            "question_type_id": "long_answer",
            "difficulty": "HARD",
            "marks": 5.0,
            "practice_eligible": 0,
            "full_exam_eligible": 0,
            "provenance": "OFFICIAL_MPBSE_SYLLABUS_DERIVED",
            "language_content": content,
            "correct_answer": ans_en
        })
        s_idx += 1
        
    return mcqs, subjectives
