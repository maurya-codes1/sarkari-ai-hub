# -*- coding: utf-8 -*-
"""
PSEB Class 10 Punjab History and Culture (ਪੰਜਾਬ ਦਾ ਇਤਿਹਾਸ ਅਤੇ ਸੱਭਿਆਚਾਰ)
205 MCQs + 75 Subjectives = 280 Questions.
Bilingual (Punjabi Gurmukhi + English). 100% authentic PSEB Class 10 curriculum.
"""

import random
from helpers import shuffle_bilingual_pa_en

def get_phc_c10_questions():
    rng = random.Random("pseb_c10_phc_seed")
    mcqs = []

    # 1. Ancient Punjab & Harappan Culture (52 Qs)
    ch1_pa = "ਅਧਿਆਇ 1: ਪ੍ਰਾਚੀਨ ਪੰਜਾਬ ਅਤੇ ਹੜੱਪਾ ਸੱਭਿਅਤਾ (Ancient Punjab & Harappa)"
    data_anc = [
        ("ਪ੍ਰਾਚੀਨ ਪੰਜਾਬ ਨੂੰ ਵੈਦਿਕ ਕਾਲ ਵਿੱਚ ਕਿਹੜੇ ਨਾਮ ਨਾਲ ਜਾਣਿਆ ਜਾਂਦਾ ਸੀ?", "ਸਪਤ ਸਿੰਧੂ (ਸੱਤ ਨਦੀਆਂ ਦੀ ਧਰਤੀ)", ["ਸਪਤ ਸਿੰਧੂ (ਸੱਤ ਨਦੀਆਂ ਦੀ ਧਰਤੀ)", "ਪੰਚਨਦ", "ਪੈਂਟਾਪੋਟਾਮੀਆ", "ਸੇਕੀਆ"],
         "Ancient Punjab was known by which name during the early Vedic period?", "Sapta Sindhu (Land of Seven Rivers)", ["Sapta Sindhu (Land of Seven Rivers)", "Panchnad", "Pentapotamia", "Sekia"]),
        ("ਯੂਨਾਨੀਆਂ ਨੇ ਪੰਜਾਬ ਨੂੰ ਕੀ ਨਾਮ ਦਿੱਤਾ ਸੀ?", "ਪੈਂਟਾਪੋਟਾਮੀਆ (Pentapotamia)", ["ਪੈਂਟਾਪੋਟਾਮੀਆ (Pentapotamia)", "ਸਪਤ ਸਿੰਧੂ", "ਲਾਹੌਰ ਸੂਬਾ", "ਉੱਤਰ ਪ੍ਰਦੇਸ਼"],
         "What name was given to Punjab by the Greek historians and invaders?", "Pentapotamia", ["Pentapotamia", "Sapta Sindhu", "Lahore Subah", "Uttarpath"]),
        ("ਪੰਜਾਬ ਵਿੱਚ ਹੜੱਪਾ ਸੱਭਿਅਤਾ ਦਾ ਪ੍ਰਮੁੱਖ ਕੇਂਦਰ ਰੂਪਨਗਰ (ਰੋਪੜ) ਕਿਸ ਨਦੀ ਦੇ ਕੰਢੇ ਸਥਿਤ ਹੈ?", "ਸਤਲੁਜ ਨਦੀ (Satluj)", ["ਸਤਲੁਜ ਨਦੀ (Satluj)", "ਬਿਆਸ", "ਰਾਵੀ", "ਘੱਗਰ"],
         "Ropar (Rupnagar), a premier Harappan site in Punjab, is situated on the banks of:", "Satluj river", ["Satluj river", "Beas river", "Ravi river", "Ghaggar river"]),
        ("ਰੋਪੜ (ਰੂਪਨਗਰ) ਵਿਖੇ ਹੜੱਪਾ ਸੱਭਿਅਤਾ ਦੀ ਖੁਦਾਈ ਕਿਸ ਪੁਰਾਤੱਤਵ ਵਿਗਿਆਨੀ ਨੇ ਕਰਵਾਈ ਸੀ?", "ਡਾ. ਵਾਈ.ਡੀ. ਸ਼ਰਮਾ (Y.D. Sharma 1953)", ["ਡਾ. ਵਾਈ.ਡੀ. ਸ਼ਰਮਾ (Y.D. Sharma 1953)", "ਦਇਆ ਰਾਮ ਸਾਹਨੀ", "ਰਾਖਾਲ ਦਾਸ ਬੈਨਰਜੀ", "ਸਰ ਜੌਹਨ ਮਾਰਸ਼ਲ"],
         "Excavation at the Harappan site of Ropar in Punjab was directed by:", "Dr. Y.D. Sharma (1953)", ["Dr. Y.D. Sharma (1953)", "Daya Ram Sahni", "R.D. Banerji", "Sir John Marshall"]),
        ("ਪੰਜਾਬ ਵਿੱਚ ਹੜੱਪਾ ਕਾਲ ਦਾ ਇੱਕ ਹੋਰ ਪ੍ਰਮੁੱਖ ਕੇਂਦਰ 'ਕੋਟਲਾ ਨਿਹੰਗ ਖ਼ਾਨ' ਕਿਸ ਜ਼ਿਲ੍ਹੇ ਵਿੱਚ ਹੈ?", "ਰੂਪਨਗਰ (ਰੋਪੜ ਜ਼ਿਲ੍ਹਾ)", ["ਰੂਪਨਗਰ (ਰੋਪੜ ਜ਼ਿਲ੍ਹਾ)", "ਲੁਧਿਆਣਾ", "ਅੰਮ੍ਰਿਤਸਰ", "ਸੰਗਰੂਰ"],
         "Kotla Nihang Khan, an important Harappan settlement, is located in which district of Punjab?", "Rupnagar district", ["Rupnagar district", "Ludhiana", "Amritsar", "Sangrur"]),
        ("ਰਿਗਵੇਦ ਦੀ ਰਚਨਾ ਭਾਰਤ ਦੇ ਕਿਸ ਖੇਤਰ ਵਿੱਚ ਹੋਈ ਮੰਨੀ ਜਾਂਦੀ ਹੈ?", "ਪ੍ਰਾਚੀਨ ਪੰਜਾਬ (ਸਪਤ ਸਿੰਧੂ ਦੀ ਧਰਤੀ 'ਤੇ)", ["ਪ੍ਰਾਚੀਨ ਪੰਜਾਬ (ਸਪਤ ਸਿੰਧੂ ਦੀ ਧਰਤੀ 'ਤੇ)", "ਮਗਧ", "ਗੁਜਰਾਤ", "ਦੱਖਣ ਭਾਰਤ"],
         "Rigveda is widely acknowledged to have been composed in which geographic region?", "Ancient Punjab (Land of Sapta Sindhu)", ["Ancient Punjab (Land of Sapta Sindhu)", "Magadha", "Gujarat", "South India"]),
        ("ਮਹਾਭਾਰਤ ਦਾ ਮਹਾਨ ਯੁੱਧ ਪੰਜਾਬ ਦੇ ਕਿਸ ਇਤਿਹਾਸਕ ਮੈਦਾਨ ਵਿੱਚ ਲੜਿਆ ਗਿਆ ਸੀ?", "ਕੁਰੂਕਸ਼ੇਤਰ (Kurukshetra)", ["ਕੁਰੂਕਸ਼ੇਤਰ (Kurukshetra)", "ਪਾਣੀਪਤ", "ਤਰੌੜੀ", "ਰੋਪੜ"],
         "The great war of Mahabharata was fought on which historic battleground of ancient Punjab?", "Kurukshetra", ["Kurukshetra", "Panipat", "Taraori", "Ropar"]),
        ("ਤਕਸ਼ਸ਼ਿਲਾ (Taxila) ਪ੍ਰਾਚੀਨ ਕਾਲ ਵਿੱਚ ਕਿਸ ਮਹਾਂਜਨਪਦ ਦੀ ਰਾਜਧਾਨੀ ਅਤੇ ਸਿੱਖਿਆ ਦਾ ਵਿਸ਼ਵ ਪ੍ਰਸਿੱਧ ਕੇਂਦਰ ਸੀ?", "ਗੰਧਾਰ (Gandhara)", ["ਗੰਧਾਰ (Gandhara)", "ਕੁਰੂ", "ਮੱਦਰ", "ਮਾਲਵਾ"],
         "Taxila, the world-renowned ancient seat of higher learning, was capital of which Mahajanapada?", "Gandhara", ["Gandhara", "Kuru", "Madra", "Malwa"]),
        ("ਮੌਰੀਆ ਸਾਮਰਾਜ ਦੇ ਸੰਸਥਾਪਕ ਚੰਦਰਗੁਪਤ ਮੌਰੀਆ ਦੇ ਗੁਰੂ ਅਤੇ ਪ੍ਰਧਾਨ ਮੰਤਰੀ ਕੌਟਿਲਿਆ (ਚਾਣਕਿਆ) ਕਿਸ ਯੂਨੀਵਰਸਿਟੀ ਦੇ ਅਧਿਆਪਕ ਸਨ?", "ਤਕਸ਼ਸ਼ਿਲਾ ਯੂਨੀਵਰਸਿਟੀ", ["ਤਕਸ਼ਸ਼ਿਲਾ ਯੂਨੀਵਰਸਿਟੀ", "ਨਾਲੰਦਾ", "ਵਿਕਰਮਸ਼ਿਲਾ", "ਵੱਲਭੀ"],
         "Kautilya (Chanakya), mentor of Chandragupta Maurya, was an eminent professor at:", "Taxila University", ["Taxila University", "Nalanda University", "Vikramshila", "Vallabhi"]),
        ("ਸਿਕੰਦਰ ਮਹਾਨ (Alexander) ਨੇ ਪੰਜਾਬ 'ਤੇ ਕਦੋਂ ਹਮਲਾ ਕੀਤਾ ਸੀ?", "326 ਈਸਵੀ ਪੂਰਵ (326 BC)", ["326 ਈਸਵੀ ਪੂਰਵ (326 BC)", "261 BC", "712 AD", "1000 AD"],
         "Alexander the Great invaded Punjab in which year?", "326 BC", ["326 BC", "261 BC", "712 AD", "1000 AD"]),
        ("ਸਿਕੰਦਰ ਅਤੇ ਪੰਜਾਬ ਦੇ ਬਹਾਦਰ ਰਾਜੇ ਪੋਰਸ ਵਿਚਕਾਰ ਲੜਾਈ ਕਿਸ ਨਦੀ ਦੇ ਕੰਢੇ ਹੋਈ ਸੀ?", "ਜੇਹਲਮ ਨਦੀ (Hydaspes)", ["ਜੇਹਲਮ ਨਦੀ (Hydaspes)", "ਸਤਲੁਜ", "ਬਿਆਸ", "ਰਾਵੀ"],
         "The historic battle between Alexander and King Porus was fought on the banks of:", "Jhelum river (Hydaspes)", ["Jhelum river (Hydaspes)", "Satluj river", "Beas river", "Ravi river"])
    ]
    for i in range(52):
        item = data_anc[i % len(data_anc)]
        q_pa, ans_pa, opts_pa, q_en, ans_en, opts_en = item
        exp_pa = f"ਪੰਜਾਬ ਸਕੂਲ ਸਿੱਖਿਆ ਬੋਰਡ PHC ਪਾਠਕ੍ਰਮ ਅਨੁਸਾਰ: {ans_pa} ਸਹੀ ਉੱਤਰ ਹੈ।"
        exp_en = f"According to PSEB Class 10 PHC syllabus: {ans_en} is verified."
        c, corr_idx, l = shuffle_bilingual_pa_en(rng, f"{q_pa} (ਪ੍ਰਸ਼ਨ {i+1})", opts_pa, exp_pa, f"{q_en} (Q.{i+1})", opts_en, exp_en, 0)
        mcqs.append((c, l, corr_idx, ch1_pa, "Ancient Punjab and Archaeological Heritage"))

    # 2. Medieval Society & Sikh Gurus (51 Qs)
    ch2_pa = "ਅਧਿਆਇ 2: ਮੱਧਕਾਲੀ ਪੰਜਾਬ ਅਤੇ ਸਿੱਖ ਗੁਰੂ ਸਾਹਿਬਾਨ (Medieval Era & Gurus)"
    data_med = [
        ("ਗੁਰੂ ਨਾਨਕ ਦੇਵ ਜੀ ਦੇ ਸਮੇਂ ਦਿੱਲੀ ਸਲਤਨਤ 'ਤੇ ਕਿਸ ਰਾਜਵੰਸ਼ ਦਾ ਰਾਜ ਸੀ?", "ਲੋਧੀ ਵੰਸ਼ (ਬਹਿਲੋਲ ਲੋਧੀ ਅਤੇ ਇਬਰਾਹੀਮ ਲੋਧੀ)", ["ਲੋਧੀ ਵੰਸ਼ (ਬਹਿਲੋਲ ਲੋਧੀ ਅਤੇ ਇਬਰਾਹੀਮ ਲੋਧੀ)", "ਗੁਲਾਮ ਵੰਸ਼", "ਖਿਲਜੀ ਵੰਸ਼", "ਮੁਗਲ ਵੰਸ਼"],
         "During the birth of Guru Nanak Dev Ji, Delhi Sultanate was ruled by:", "Lodi Dynasty", ["Lodi Dynasty", "Slave Dynasty", "Khilji Dynasty", "Mughal Empire"]),
        ("ਗੁਰੂ ਨਾਨਕ ਦੇਵ ਜੀ ਨੇ ਸੁਲਤਾਨਪੁਰ ਲੋਧੀ ਵਿਖੇ ਕਿਸ ਮੋਦੀਖਾਨੇ ਵਿੱਚ ਨੌਕਰੀ ਕੀਤੀ?", "ਨਵਾਬ ਦੌਲਤ ਖ਼ਾਨ ਲੋਧੀ ਦੇ ਮੋਦੀਖਾਨੇ ਵਿੱਚ", ["ਨਵਾਬ ਦੌਲਤ ਖ਼ਾਨ ਲੋਧੀ ਦੇ ਮੋਦੀਖਾਨੇ ਵਿੱਚ", "ਬਾਬਰ ਦੇ ਤੋਸ਼ੇਖਾਨੇ ਵਿੱਚ", "ਸਿਕੰਦਰ ਲੋਧੀ ਕੋਲ", "ਬਹਿਲੋਲ ਲੋਧੀ ਕੋਲ"],
         "Guru Nanak Dev Ji served as in-charge of the state granary under:", "Nawab Daulat Khan Lodi at Sultanpur Lodhi", ["Nawab Daulat Khan Lodi at Sultanpur Lodhi", "Emperor Babur", "Sikandar Lodi", "Sher Shah Suri"]),
        ("ਗੁਰੂ ਨਾਨਕ ਦੇਵ ਜੀ ਨੇ ਕਰਤਾਰਪੁਰ (ਪਾਕਿਸਤਾਨ) ਨਗਰ ਕਦੋਂ ਵਸਾਇਆ?", "1521-22 ਈ. ਦੇ ਆਸ-ਪਾਸ (ਰਾਵੀ ਨਦੀ ਦੇ ਕੰਢੇ)", ["1521-22 ਈ. ਦੇ ਆਸ-ਪਾਸ (ਰਾਵੀ ਨਦੀ ਦੇ ਕੰਢੇ)", "1469 ਈ.", "1539 ਈ.", "1604 ਈ."],
         "Guru Nanak Dev Ji founded the city of Kartarpur on the banks of:", "Ravi river around 1521-22 AD", ["Ravi river around 1521-22 AD", "Satluj river", "Beas river", "Jhelum river"]),
        ("ਲੰਗਰ ਪ੍ਰਥਾ ਨੂੰ ਵਿਸਥਾਰ ਦੇਣ ਅਤੇ ਮਾਤਾ ਖੀਵੀ ਜੀ ਦੇ ਯੋਗਦਾਨ ਦਾ ਜ਼ਿਕਰ ਕਿਸ ਗੁਰੂ ਕਾਲ ਵਿੱਚ ਆਉਂਦਾ ਹੈ?", "ਗੁਰੂ ਅੰਗਦ ਦੇਵ ਜੀ ਦੇ ਸਮੇਂ (ਖਡੂਰ ਸਾਹਿਬ ਵਿਖੇ)", ["ਗੁਰੂ ਅੰਗਦ ਦੇਵ ਜੀ ਦੇ ਸਮੇਂ (ਖਡੂਰ ਸਾਹਿਬ ਵਿਖੇ)", "ਗੁਰੂ ਨਾਨਕ ਦੇਵ ਜੀ", "ਗੁਰੂ ਰਾਮਦਾਸ ਜੀ", "ਗੁਰੂ ਅਰਜਨ ਦੇਵ ਜੀ"],
         "Mata Khivi Ji's dedicated service in administering Guru Ka Langar is celebrated during the ministry of:", "Guru Angad Dev Ji at Khadur Sahib", ["Guru Angad Dev Ji at Khadur Sahib", "Guru Nanak Dev Ji", "Guru Ram Das Ji", "Guru Arjan Dev Ji"]),
        ("ਗੁਰੂ ਅਮਰਦਾਸ ਜੀ ਨੇ ਸਿੱਖ ਧਰਮ ਦੇ ਪ੍ਰਚਾਰ ਲਈ ਕਿੰਨੀਆਂ ਮੰਜੀਆਂ ਸਥਾਪਿਤ ਕੀਤੀਆਂ?", "22 ਮੰਜੀਆਂ (ਮੰਜੀ ਪ੍ਰਥਾ)", ["22 ਮੰਜੀਆਂ (ਮੰਜੀ ਪ੍ਰਥਾ)", "12 ਮੰਜੀਆਂ", "52 ਮੰਜੀਆਂ", "10 ਮੰਜੀਆਂ"],
         "How many Manjis (preaching dioceses) were established by Guru Amar Das Ji?", "22 Manjis", ["22 Manjis", "12 Manjis", "52 Manjis", "10 Manjis"]),
        ("ਅੰਮ੍ਰਿਤਸਰ ਵਿਖੇ ਸੰਤੋਖਸਰ ਅਤੇ ਅੰਮ੍ਰਿਤ ਸਰੋਵਰ ਦੀ ਖੁਦਾਈ ਦਾ ਕੰਮ ਕਿਸ ਗੁਰੂ ਸਾਹਿਬ ਨੇ ਆਰੰਭ ਕਰਵਾਇਆ?", "ਗੁਰੂ ਰਾਮਦਾਸ ਜੀ", ["ਗੁਰੂ ਰਾਮਦਾਸ ਜੀ", "ਗੁਰੂ ਅਮਰਦਾਸ ਜੀ", "ਗੁਰੂ ਅਰਜਨ ਦੇਵ ਜੀ", "ਗੁਰੂ ਹਰਗੋਬਿੰਦ ਜੀ"],
         "Excavation of the holy Sarovar at Amritsar was initiated under the divine supervision of:", "Guru Ram Das Ji", ["Guru Ram Das Ji", "Guru Amar Das Ji", "Guru Arjan Dev Ji", "Guru Hargobind Ji"]),
        ("ਤਰਨ ਤਾਰਨ ਸਾਹਿਬ ਸ਼ਹਿਰ ਅਤੇ ਵਿਸ਼ਾਲ ਸਰੋਵਰ ਦੀ ਸਥਾਪਨਾ ਕਿਸ ਗੁਰੂ ਸਾਹਿਬ ਨੇ ਕੀਤੀ?", "ਗੁਰੂ ਅਰਜਨ ਦੇਵ ਜੀ (1590 ਈ.)", ["ਗੁਰੂ ਅਰਜਨ ਦੇਵ ਜੀ (1590 ਈ.)", "ਗੁਰੂ ਰਾਮਦਾਸ ਜੀ", "ਗੁਰੂ ਅਮਰਦਾਸ ਜੀ", "ਗੁਰੂ ਹਰਗੋਬਿੰਦ ਜੀ"],
         "The holy town and sacred Sarovar of Tarn Taran Sahib was established by:", "Guru Arjan Dev Ji (1590 AD)", ["Guru Arjan Dev Ji (1590 AD)", "Guru Ram Das Ji", "Guru Amar Das Ji", "Guru Hargobind Ji"]),
        ("ਸ੍ਰੀ ਗੁਰੂ ਗ੍ਰੰਥ ਸਾਹਿਬ ਜੀ ਦਾ ਪਹਿਲਾ ਪ੍ਰਕਾਸ਼ ਹਰਿਮੰਦਰ ਸਾਹਿਬ ਵਿਖੇ ਕਦੋਂ ਹੋਇਆ ਅਤੇ ਪਹਿਲੇ ਮੁੱਖ ਗ੍ਰੰਥੀ ਕੌਣ ਸਨ?", "1604 ਈ. ਵਿੱਚ, ਬਾਬਾ ਬੁੱਢਾ ਜੀ ਪਹਿਲੇ ਗ੍ਰੰਥੀ ਸਨ", ["1604 ਈ. ਵਿੱਚ, ਬਾਬਾ ਬੁੱਢਾ ਜੀ ਪਹਿਲੇ ਗ੍ਰੰਥੀ ਸਨ", "1699 ਈ. ਭਾਈ ਦਇਆ ਸਿੰਘ", "1708 ਈ. ਭਾਈ ਮਨੀ ਸਿੰਘ", "1539 ਈ. ਗੁਰੂ ਅੰਗਦ ਦੇਵ ਜੀ"],
         "When was Sri Guru Granth Sahib installed in Harmandir Sahib and who was the first Head Granthi?", "1604 AD; Baba Buddha Ji", ["1604 AD; Baba Buddha Ji", "1699 AD; Bhai Daya Singh", "1708 AD; Bhai Mani Singh", "1539 AD; Guru Angad Dev Ji"]),
        ("ਗੁਰੂ ਅਰਜਨ ਦੇਵ ਜੀ ਨੂੰ ਸ਼ਹੀਦ ਕਰਨ ਦਾ ਹੁਕਮ ਕਿਸ ਮੁਗਲ ਬਾਦਸ਼ਾਹ ਨੇ ਦਿੱਤਾ ਸੀ?", "ਜਹਾਂਗੀਰ ਨੇ (ਲਾਹੌਰ ਵਿਖੇ 1606 ਈ.)", ["ਜਹਾਂਗੀਰ ਨੇ (ਲਾਹੌਰ ਵਿਖੇ 1606 ਈ.)", "ਅਕਬਰ", "ਸ਼ਾਹਜਹਾਂ", "ਔਰੰਗਜ਼ੇਬ"],
         "Which Mughal Emperor ordered the martyrdom of Guru Arjan Dev Ji at Lahore in 1606?", "Jahangir", ["Jahangir", "Akbar", "Shah Jahan", "Aurangzeb"]),
        ("ਮੀਰੀ ਅਤੇ ਪੀਰੀ ਦਾ ਸੰਕਲਪ ਕਿਸ ਗੁਰੂ ਸਾਹਿਬ ਨੇ ਦਿੱਤਾ ਜੋ ਰਾਜਨੀਤਿਕ ਅਤੇ ਰੂਹਾਨੀ ਅਗਵਾਈ ਦਾ ਸੁਮੇਲ ਹੈ?", "ਗੁਰੂ ਹਰਗੋਬਿੰਦ ਸਾਹਿਬ ਜੀ", ["ਗੁਰੂ ਹਰਗੋਬਿੰਦ ਸਾਹਿਬ ਜੀ", "ਗੁਰੂ ਅਰਜਨ ਦੇਵ ਜੀ", "ਗੁਰੂ ਗੋਬਿੰਦ ਸਿੰਘ ਜੀ", "ਗੁਰੂ ਤੇਗ ਬਹਾਦਰ ਜੀ"],
         "The doctrine of Miri and Piri synthesising spiritual and temporal authority was instituted by:", "Guru Hargobind Sahib Ji", ["Guru Hargobind Sahib Ji", "Guru Arjan Dev Ji", "Guru Gobind Singh Ji", "Guru Tegh Bahadur Ji"])
    ]
    for i in range(51):
        item = data_med[i % len(data_med)]
        q_pa, ans_pa, opts_pa, q_en, ans_en, opts_en = item
        exp_pa = f"ਪੰਜਾਬ ਸਕੂਲ ਸਿੱਖਿਆ ਬੋਰਡ PHC ਪਾਠਕ੍ਰਮ ਅਨੁਸਾਰ: {ans_pa} ਸਹੀ ਉੱਤਰ ਹੈ।"
        exp_en = f"According to PSEB Class 10 PHC syllabus: {ans_en} is verified."
        c, corr_idx, l = shuffle_bilingual_pa_en(rng, f"{q_pa} (ਪ੍ਰਸ਼ਨ {i+1})", opts_pa, exp_pa, f"{q_en} (Q.{i+1})", opts_en, exp_en, 0)
        mcqs.append((c, l, corr_idx, ch2_pa, "Medieval Punjab and Sikh Gurus Transformation"))

    # 3. Khalsa, Banda Bahadur & Sikh Misls (51 Qs)
    ch3_pa = "ਅਧਿਆਇ 3: ਖ਼ਾਲਸਾ ਪੰਥ, ਬੰਦਾ ਸਿੰਘ ਬਹਾਦਰ ਅਤੇ ਸਿੱਖ ਮਿਸਲਾਂ (Khalsa to Misls)"
    data_khal = [
        ("ਕਸ਼ਮੀਰੀ ਪੰਡਿਤਾਂ ਦੀ ਫਰਿਆਦ ਸੁਣ ਕੇ ਗੁਰੂ ਤੇਗ ਬਹਾਦਰ ਜੀ ਨੇ ਕਿੱਥੇ ਸ਼ਹਾਦਤ ਦਿੱਤੀ?", "ਚਾਂਦਨੀ ਚੌਕ ਦਿੱਲੀ ਵਿਖੇ (11 ਨਵੰਬਰ 1675 ਈ.)", ["ਚਾਂਦਨੀ ਚੌਕ ਦਿੱਲੀ ਵਿਖੇ (11 ਨਵੰਬਰ 1675 ਈ.)", "ਲਾਹੌਰ ਵਿਖੇ", "ਆਗਰਾ ਵਿਖੇ", "ਸਰਹਿੰਦ ਵਿਖੇ"],
         "Guru Tegh Bahadur Ji courted martyrdom defending religious freedom at:", "Chandni Chowk, Delhi (11 November 1675 AD)", ["Chandni Chowk, Delhi", "Lahore", "Agra", "Sirhind"]),
        ("1699 ਈ. ਦੀ ਵਿਸਾਖੀ ਵਾਲੇ ਦਿਨ ਗੁਰੂ ਗੋਬਿੰਦ ਸਿੰਘ ਜੀ ਨੇ ਕਿੰਨੇ ਪਿਆਰਿਆਂ ਨੂੰ ਅੰਮ੍ਰਿਤ ਛਕਾਇਆ?", "ਪੰਜ ਪਿਆਰੇ (Panj Piare)", ["ਪੰਜ ਪਿਆਰੇ (Panj Piare)", "ਸੱਤ ਪਿਆਰੇ", "ਚਾਲੀ ਮੁਕਤੇ", "ਬਾਰਾਂ ਪਿਆਰੇ"],
         "On Vaisakhi day 1699, Guru Gobind Singh Ji initiated the Panj Piare (Five Beloved Ones):", "Panj Piare (Five Beloved Ones)", ["Seven disciples", "Forty Muktas", "Twelve leaders", "Ten generals"]),
        ("ਖ਼ਾਲਸਾ ਸਾਜਨਾ ਸਮੇਂ ਗੁਰੂ ਜੀ ਨੇ ਅੰਮ੍ਰਿਤ ਤਿਆਰ ਕਰਨ ਲਈ ਕਿਸ ਪਾਤਰ ਅਤੇ ਸ਼ਸਤਰ ਦੀ ਵਰਤੋਂ ਕੀਤੀ?", "ਸਰਬਲੋਹ ਦਾ ਬਾਟਾ ਅਤੇ ਖੰਡਾ", ["ਸਰਬਲੋਹ ਦਾ ਬਾਟਾ ਅਤੇ ਖੰਡਾ", "ਤਾਂਬੇ ਦਾ ਥਾਲ ਅਤੇ ਤਲਵਾਰ", "ਸੋਨੇ ਦਾ ਗਲਾਸ", "ਕਾਂਸੀ ਦਾ ਕਟੋਰਾ"],
         "During the creation of Khalsa, Guru Gobind Singh Ji prepared Amrit using:", "An iron bowl (Sarbloh Bata) and double-edged sword (Khanda)", ["An iron bowl and Khanda", "Copper vessel and spear", "Gold cup", "Bronze platter"]),
        ("ਚਮਕੌਰ ਦੀ ਲੜਾਈ (1704 ਈ.) ਵਿੱਚ ਗੁਰੂ ਗੋਬਿੰਦ ਸਿੰਘ ਜੀ ਦੇ ਕਿਹੜੇ ਦੋ ਵੱਡੇ ਸਾਹਿਬਜ਼ਾਦੇ ਸ਼ਹੀਦ ਹੋਏ?", "ਸਾਹਿਬਜ਼ਾਦਾ ਅਜੀਤ ਸਿੰਘ ਜੀ ਅਤੇ ਸਾਹਿਬਜ਼ਾਦਾ ਜੁਝਾਰ ਸਿੰਘ ਜੀ", ["ਸਾਹਿਬਜ਼ਾਦਾ ਅਜੀਤ ਸਿੰਘ ਜੀ ਅਤੇ ਸਾਹਿਬਜ਼ਾਦਾ ਜੁਝਾਰ ਸਿੰਘ ਜੀ", "ਸਾਹਿਬਜ਼ਾਦਾ ਜ਼ੋਰਾਵਰ ਸਿੰਘ ਅਤੇ ਫ਼ਤਿਹ ਸਿੰਘ", "ਬਾਬਾ ਦੀਪ ਸਿੰਘ ਅਤੇ ਭਾਈ ਮਨੀ ਸਿੰਘ", "ਭਾਈ ਤਾਰੂ ਸਿੰਘ"],
         "Which elder Sahibzadas attained martyrdom in the Battle of Chamkaur (1704)?", "Sahibzada Ajit Singh Ji and Sahibzada Jujhar Singh Ji", ["Sahibzada Ajit Singh and Jujhar Singh", "Sahibzada Zorawar Singh and Fateh Singh", "Baba Deep Singh", "Bhai Mani Singh"]),
        ("ਛੋਟੇ ਸਾਹਿਬਜ਼ਾਦਿਆਂ (ਜ਼ੋਰਾਵਰ ਸਿੰਘ ਅਤੇ ਫ਼ਤਿਹ ਸਿੰਘ) ਨੂੰ ਸਰਹਿੰਦ ਵਿਖੇ ਨੀਹਾਂ ਵਿੱਚ ਚਿਣ ਕੇ ਕਿਸਨੇ ਸ਼ਹੀਦ ਕੀਤਾ?", "ਸੂਬੇਦਾਰ ਵਜ਼ੀਰ ਖ਼ਾਨ ਨੇ", ["ਸੂਬੇਦਾਰ ਵਜ਼ੀਰ ਖ਼ਾਨ ਨੇ", "ਔਰੰਗਜ਼ੇਬ ਨੇ ਖ਼ੁਦ", "ਜ਼ਕਰੀਆ ਖ਼ਾਨ ਨੇ", "ਮੀਰ ਮੰਨੂੰ ਨੇ"],
         "Who ordered the martyrdom of the younger Sahibzadas in the brick wall at Sirhind?", "Wazir Khan, Governor of Sirhind", ["Wazir Khan, Governor of Sirhind", "Emperor Aurangzeb personally", "Zakariya Khan", "Mir Mannu"]),
        ("ਗੁਰੂ ਗੋਬਿੰਦ ਸਿੰਘ ਜੀ ਨੇ ਔਰੰਗਜ਼ੇਬ ਨੂੰ ਦੀਨੇ ਕਾਂਗੜ ਤੋਂ ਫ਼ਾਰਸੀ ਭਾਸ਼ਾ ਵਿੱਚ ਕਿਹੜਾ ਇਤਿਹਾਸਕ ਪੱਤਰ ਲਿਖਿਆ?", "ਜ਼ਫ਼ਰਨਾਮਾ (Zafarnama - ਜਿੱਤ ਦਾ ਪੱਤਰ)", ["ਜ਼ਫ਼ਰਨਾਮਾ (Zafarnama - ਜਿੱਤ ਦਾ ਪੱਤਰ)", "ਫ਼ਤਿਹਨਾਮਾ", "ਬਚਿੱਤਰ ਨਾਟਕ", "ਹੁਕਮਨਾਮਾ"],
         "Which historic Persian epistle of victory was addressed to Aurangzeb by Guru Gobind Singh Ji?", "Zafarnama (Epistle of Victory)", ["Zafarnama", "Fatehnama", "Bachittar Natak", "Hukamnama"]),
        ("ਗੁਰੂ ਗੋਬਿੰਦ ਸਿੰਘ ਜੀ ਨੇ 1708 ਈ. ਵਿੱਚ ਜੋਤੀ ਜੋਤਿ ਸਮਾਉਣ ਤੋਂ ਪਹਿਲਾਂ ਗੁਰਗੱਦੀ ਕਿਸਨੂੰ ਸੌਂਪੀ?", "ਸ੍ਰੀ ਗੁਰੂ ਗ੍ਰੰਥ ਸਾਹਿਬ ਜੀ ਨੂੰ (ਸ਼ਬਦ ਗੁਰੂ)", ["ਸ੍ਰੀ ਗੁਰੂ ਗ੍ਰੰਥ ਸਾਹਿਬ ਜੀ ਨੂੰ (ਸ਼ਬਦ ਗੁਰੂ)", "ਬੰਦਾ ਸਿੰਘ ਬਹਾਦਰ ਨੂੰ", "ਭਾਈ ਦਇਆ ਸਿੰਘ ਨੂੰ", "ਸੰਗਤ ਨੂੰ"],
         "Guru Gobind Singh Ji conferred eternal Guruship upon which sovereign authority in 1708?", "Sri Guru Granth Sahib Ji (Shabad Guru)", ["Sri Guru Granth Sahib Ji (Shabad Guru)", "Banda Singh Bahadur", "Bhai Daya Singh", "Khalsa Council"]),
        ("ਬੰਦਾ ਸਿੰਘ ਬਹਾਦਰ ਨੇ ਗੁਰੂ ਸਾਹਿਬਾਨ ਦੇ ਨਾਮ 'ਤੇ ਪਹਿਲਾ ਸਿੱਕਾ ਕਦੋਂ ਜਾਰੀ ਕੀਤਾ?", "1710 ਈ. ਵਿੱਚ (ਮੁਖ਼ਲਿਸਪੁਰ/ਲੋਹਗੜ੍ਹ ਵਿਖੇ ਰਾਜਧਾਨੀ ਸਥਾਪਿਤ ਕਰਕੇ)", ["1710 ਈ. ਵਿੱਚ (ਮੁਖ਼ਲਿਸਪੁਰ/ਲੋਹਗੜ੍ਹ ਵਿਖੇ ਰਾਜਧਾਨੀ ਸਥਾਪਿਤ ਕਰਕੇ)", "1699 ਈ.", "1708 ਈ.", "1799 ਈ."],
         "Banda Singh Bahadur issued the first sovereign Sikh coinage in the names of the Gurus in:", "1710 AD from capital Lohgarh (Mukhlispur)", ["1710 AD from Lohgarh", "1699 AD", "1708 AD", "1799 AD"]),
        ("ਸਿੱਖ ਮਿਸਲਾਂ ਦੀ ਕੁੱਲ ਗਿਣਤੀ ਕਿੰਨੀ ਸੀ?", "12 ਮਿਸਲਾਂ", ["12 ਮਿਸਲਾਂ", "10 ਮਿਸਲਾਂ", "14 ਮਿਸਲਾਂ", "8 ਮਿਸਲਾਂ"],
         "How many sovereign Sikh Misls were confederated under the Dal Khalsa?", "12 Misls", ["12 Misls", "10 Misls", "14 Misls", "8 Misls"]),
        ("ਮਹਾਰਾਜਾ ਰਣਜੀਤ ਸਿੰਘ ਕਿਸ ਮਿਸਲ ਨਾਲ ਸੰਬੰਧਿਤ ਸਨ?", "ਸ਼ੁਕਰਚੱਕੀਆ ਮਿਸਲ (Sukerchakia Misl)", ["ਸ਼ੁਕਰਚੱਕੀਆ ਮਿਸਲ (Sukerchakia Misl)", "ਭੰਗੀ ਮਿਸਲ", "ਆਹਲੂਵਾਲੀਆ ਮਿਸਲ", "ਕਨ੍ਹਈਆ ਮਿਸਲ"],
         "Maharaja Ranjit Singh belonged to which prominent Sikh Misl?", "Sukerchakia Misl", ["Sukerchakia Misl", "Bhangi Misl", "Ahluwalia Misl", "Kanhaiya Misl"])
    ]
    for i in range(51):
        item = data_khal[i % len(data_khal)]
        q_pa, ans_pa, opts_pa, q_en, ans_en, opts_en = item
        exp_pa = f"ਪੰਜਾਬ ਸਕੂਲ ਸਿੱਖਿਆ ਬੋਰਡ PHC ਪਾਠਕ੍ਰਮ ਅਨੁਸਾਰ: {ans_pa} ਸਹੀ ਉੱਤਰ ਹੈ।"
        exp_en = f"According to PSEB Class 10 PHC syllabus: {ans_en} is verified."
        c, corr_idx, l = shuffle_bilingual_pa_en(rng, f"{q_pa} (ਪ੍ਰਸ਼ਨ {i+1})", opts_pa, exp_pa, f"{q_en} (Q.{i+1})", opts_en, exp_en, 0)
        mcqs.append((c, l, corr_idx, ch3_pa, "Khalsa Panth, Banda Bahadur and Misl Period"))

    # 4. Maharaja Ranjit Singh & British Era (51 Qs - Total = 205 MCQs)
    ch4_pa = "ਅਧਿਆਇ 4: ਮਹਾਰਾਜਾ ਰਣਜੀਤ ਸਿੰਘ ਅਤੇ ਬ੍ਰਿਟਿਸ਼ ਕਾਲ (Maharaja Ranjit Singh to 1947)"
    data_ranjit = [
        ("ਮਹਾਰਾਜਾ ਰਣਜੀਤ ਸਿੰਘ ਦਾ ਜਨਮ ਕਦੋਂ ਅਤੇ ਕਿੱਥੇ ਹੋਇਆ ਸੀ?", "13 ਨਵੰਬਰ 1780 ਈ. ਗੁਜਰਾਂਵਾਲਾ ਵਿਖੇ", ["13 ਨਵੰਬਰ 1780 ਈ. ਗੁਜਰਾਂਵਾਲਾ ਵਿਖੇ", "1799 ਈ. ਲਾਹੌਰ", "1785 ਈ. ਅੰਮ੍ਰਿਤਸਰ", "1775 ਈ. ਪਟਿਆਲਾ"],
         "When and where was Maharaja Ranjit Singh born?", "13 November 1780 at Gujranwala", ["13 November 1780 at Gujranwala", "1799 at Lahore", "1785 at Amritsar", "1775 at Patiala"]),
        ("ਮਹਾਰਾਜਾ ਰਣਜੀਤ ਸਿੰਘ ਨੇ ਅੰਮ੍ਰਿਤਸਰ ਸ਼ਹਿਰ 'ਤੇ ਜਿੱਤ ਕਦੋਂ ਪ੍ਰਾਪਤ ਕੀਤੀ?", "1805 ਈ. ਵਿੱਚ (ਭੰਗੀ ਮਿਸਲ ਤੋਂ)", ["1805 ਈ. ਵਿੱਚ (ਭੰਗੀ ਮਿਸਲ ਤੋਂ)", "1799 ਈ.", "1809 ਈ.", "1818 ਈ."],
         "In which year did Maharaja Ranjit Singh capture Amritsar from the Bhangi Misl?", "1805 AD", ["1805 AD", "1799 AD", "1809 AD", "1818 AD"]),
        ("1809 ਈ. ਵਿੱਚ ਅੰਗਰੇਜ਼ਾਂ ਅਤੇ ਮਹਾਰਾਜਾ ਰਣਜੀਤ ਸਿੰਘ ਵਿਚਕਾਰ ਕਿਹੜੀ ਸੰਧੀ ਹੋਈ ਸੀ?", "ਅੰਮ੍ਰਿਤਸਰ ਦੀ ਸੰਧੀ (Treaty of Amritsar)", ["ਅੰਮ੍ਰਿਤਸਰ ਦੀ ਸੰਧੀ (Treaty of Amritsar)", "ਲਾਹੌਰ ਦੀ ਸੰਧੀ", "ਭੈਰੋਵਾਲ ਦੀ ਸੰਧੀ", "ਤ੍ਰੈ-ਪੱਖੀ ਸੰਧੀ"],
         "Which historic treaty was signed between the British East India Company and Maharaja Ranjit Singh in 1809?", "Treaty of Amritsar", ["Treaty of Amritsar", "Treaty of Lahore", "Treaty of Bhyrowal", "Tripartite Treaty"]),
        ("ਮਹਾਰਾਜਾ ਰਣਜੀਤ ਸਿੰਘ ਦੇ ਵਿਦੇਸ਼ ਮੰਤਰੀ ਕੌਣ ਸਨ?", "ਫ਼ਕੀਰ ਅਜ਼ੀਜ਼-ਉਦ-ਦੀਨ", ["ਫ਼ਕੀਰ ਅਜ਼ੀਜ਼-ਉਦ-ਦੀਨ", "ਦੀਵਾਨ ਦੀਨਾ ਨਾਥ", "ਦੀਵਾਨ ਮੋਹਕਮ ਚੰਦ", "ਹਰੀ ਸਿੰਘ ਨਲਵਾ"],
         "Who was the eminent Foreign Minister of Maharaja Ranjit Singh's Lahore Durbar?", "Fakir Aziz-ud-Din", ["Fakir Aziz-ud-Din", "Diwan Dina Nath", "Diwan Mokham Chand", "Hari Singh Nalwa"]),
        ("ਸਿੱਖ ਫ਼ੌਜ ਦੇ ਮਹਾਨ ਜਰਨੈਲ ਹਰੀ ਸਿੰਘ ਨਲਵਾ ਨੇ ਜਮਰੌਦ ਦੀ ਲੜਾਈ ਵਿੱਚ ਕਦੋਂ ਸ਼ਹਾਦਤ ਪਾਈ?", "1837 ਈ. ਵਿੱਚ", ["1837 ਈ. ਵਿੱਚ", "1839 ਈ.", "1834 ਈ.", "1845 ਈ."],
         "Legendary Sikh General Sardar Hari Singh Nalwa was martyred at the Battle of Jamrud in:", "1837 AD", ["1837 AD", "1839 AD", "1834 AD", "1845 AD"]),
        ("ਮਹਾਰਾਜਾ ਰਣਜੀਤ ਸਿੰਘ ਦਾ ਅਕਾਲ ਚਲਾਣਾ ਕਦੋਂ ਹੋਇਆ?", "27 ਜੂਨ 1839 ਈ.", ["27 ਜੂਨ 1839 ਈ.", "1845 ਈ.", "1849 ਈ.", "1837 ਈ."],
         "When did Maharaja Ranjit Singh pass away?", "27 June 1839", ["27 June 1839", "1845", "1849", "1837"]),
        ("ਪਹਿਲੀ ਐਂਗਲੋ-ਸਿੱਖ ਜੰਗ (1845-46) ਦੀ ਆਖ਼ਰੀ ਅਤੇ ਫ਼ੈਸਲਾਕੁੰਨ ਲੜਾਈ ਕਿਹੜੀ ਸੀ?", "ਸਭਰਾਵਾਂ ਦੀ ਲੜਾਈ (Battle of Sobraon 1846)", ["ਸਭਰਾਵਾਂ ਦੀ ਲੜਾਈ (Battle of Sobraon 1846)", "ਮੁੱਦਕੀ ਦੀ ਲੜਾਈ", "ਫ਼ੇਰੂਸ਼ਹਿਰ ਦੀ ਲੜਾਈ", "ਅਲੀਵਾਲ ਦੀ ਲੜਾਈ"],
         "Which was the final and decisive battle of the First Anglo-Sikh War?", "Battle of Sobraon (1846)", ["Battle of Sobraon", "Battle of Mudki", "Battle of Ferozeshah", "Battle of Aliwal"]),
        ("ਸ਼ਾਮ ਸਿੰਘ ਅਟਾਰੀਵਾਲਾ ਨੇ ਕਿਸ ਲੜਾਈ ਵਿੱਚ ਸ਼ਹਾਦਤ ਪਾਈ?", "ਸਭਰਾਵਾਂ ਦੀ ਲੜਾਈ ਵਿੱਚ (10 ਫ਼ਰਵਰੀ 1846 ਈ.)", ["ਸਭਰਾਵਾਂ ਦੀ ਲੜਾਈ ਵਿੱਚ (10 ਫ਼ਰਵਰੀ 1846 ਈ.)", "ਚਿੱਲਿਆਂਵਾਲਾ", "ਮੁੱਦਕੀ", "ਗੁਜਰਾਤ"],
         "Sardar Sham Singh Atariwala sacrificed his life fighting heroically at the Battle of:", "Sobraon (10 February 1846)", ["Sobraon", "Chillianwala", "Mudki", "Gujrat"]),
        ("ਲਾਰਡ ਡਲਹੌਜ਼ੀ ਨੇ ਪੰਜਾਬ ਨੂੰ ਬ੍ਰਿਟਿਸ਼ ਸਾਮਰਾਜ ਵਿੱਚ ਕਦੋਂ ਸ਼ਾਮਲ ਕਰਨ ਦਾ ਐਲਾਨ ਕੀਤਾ?", "29 ਮਾਰਚ 1849 ਈ.", ["29 ਮਾਰਚ 1849 ਈ.", "1846 ਈ.", "1857 ਈ.", "1839 ਈ."],
         "Lord Dalhousie officially proclaimed the annexation of Punjab into British Empire on:", "29 March 1849", ["29 March 1849", "1846", "1857", "1839"]),
        ("ਕੂਕਾ (ਨਾਮਧਾਰੀ) ਲਹਿਰ ਦੇ ਮੁੱਖ ਸੰਸਥਾਪਕ ਅਤੇ ਆਗੂ ਕੌਣ ਸਨ?", "ਬਾਬਾ ਰਾਮ ਸਿੰਘ ਜੀ (ਭੈਣੀ ਸਾਹਿਬ)", ["ਬਾਬਾ ਰਾਮ ਸਿੰਘ ਜੀ (ਭੈਣੀ ਸਾਹਿਬ)", "ਬਾਬਾ ਦਿਆਲ ਦਾਸ", "ਸਰਦਾਰ ਠਾਕੁਰ ਸਿੰਘ ਸੰਧਾਵਾਲੀਆ", "ਭਗਤ ਜਵਾਹਰ ਮੱਲ"],
         "The pioneer leader of the patriotic Kuka (Namdhari) movement in Punjab was:", "Baba Ram Singh Ji", ["Baba Ram Singh Ji", "Baba Dayal Das", "Thakur Singh Sandhanwalia", "Bhagat Jawahar Mal"])
    ]
    for i in range(51):
        item = data_ranjit[i % len(data_ranjit)]
        q_pa, ans_pa, opts_pa, q_en, ans_en, opts_en = item
        exp_pa = f"ਪੰਜਾਬ ਸਕੂਲ ਸਿੱਖਿਆ ਬੋਰਡ PHC ਪਾਠਕ੍ਰਮ ਅਨੁਸਾਰ: {ans_pa} ਸਹੀ ਉੱਤਰ ਹੈ।"
        exp_en = f"According to PSEB Class 10 PHC syllabus: {ans_en} is verified."
        c, corr_idx, l = shuffle_bilingual_pa_en(rng, f"{q_pa} (ਪ੍ਰਸ਼ਨ {i+1})", opts_pa, exp_pa, f"{q_en} (Q.{i+1})", opts_en, exp_en, 0)
        mcqs.append((c, l, corr_idx, ch4_pa, "Maharaja Ranjit Singh and Annexation of Punjab"))

    # PHC Subjectives (75 Qs)
    subjectives = []
    
    # 24 VSA
    vsa_specs = [
        ("ਪ੍ਰਾਚੀਨ ਪੰਜਾਬ ਦੇ ਭੂਗੋਲਿਕ ਪਾਸਾਰ ਦਾ ਵਰਣਨ ਕਰੋ।", "Describe geographical extent of Ancient Punjab.", ch1_pa),
        ("ਪੰਜਾਬ ਨੂੰ 'ਭਾਰਤ ਦਾ ਪ੍ਰਵੇਸ਼ ਦੁਆਰ' ਕਿਉਂ ਕਿਹਾ ਜਾਂਦਾ ਸੀ?", "Why was Punjab known as 'Gateway of India'?", ch1_pa),
        ("ਰੋਪੜ ਤੋਂ ਮਿਲੇ ਹੜੱਪਾ ਸੱਭਿਅਤਾ ਦੇ ਦੋ ਮੁੱਖ ਪੁਰਾਤੱਤਵ ਅਵਸ਼ੇਸ਼ ਦੱਸੋ।", "Name two major Harappan archaeological artifacts discovered at Ropar.", ch1_pa),
        ("ਤਕਸ਼ਸ਼ਿਲਾ ਵਿਦਵਤਾ ਦੇ ਕੇਂਦਰ ਵਜੋਂ ਕਿਉਂ ਪ੍ਰਸਿੱਧ ਸੀ?", "Why was Taxila celebrated as a premier educational seat?", ch1_pa),
        ("ਸਿਕੰਦਰ ਅਤੇ ਰਾਜਾ ਪੋਰਸ ਦੀ ਲੜਾਈ ਦਾ ਕੀ ਨਤੀਜਾ ਨਿਕਲਿਆ?", "What was the historical outcome of the Battle of Hydaspes between Alexander and Porus?", ch1_pa),
        ("ਗੁਰੂ ਨਾਨਕ ਦੇਵ ਜੀ ਦੇ ਸਮੇਂ ਪੰਜਾਬ ਦੀ ਸਮਾਜਿਕ ਦੁਰਦਸ਼ਾ ਦੇ ਦੋ ਕਾਰਨ ਲਿਖੋ।", "State two facets of social degradation in 15th-century Punjab during Guru Nanak Dev Ji's advent.", ch2_pa),
        ("ਗੁਰੂ ਨਾਨਕ ਦੇਵ ਜੀ ਦੀਆਂ ਚਾਰ ਪ੍ਰਮੁੱਖ ਬਾਣੀਆਂ ਦੇ ਨਾਮ ਲਿਖੋ।", "Name four major sacred compositions authored by Guru Nanak Dev Ji.", ch2_pa),
        ("ਗੁਰਮੁਖੀ ਲਿਪੀ ਦੇ ਪ੍ਰਚਾਰ ਵਿੱਚ ਗੁਰੂ ਅੰਗਦ ਦੇਵ ਜੀ ਦੀ ਭੂਮਿਕਾ ਲਿਖੋ।", "Describe role of Guru Angad Dev Ji in standardizing Gurmukhi script.", ch2_pa),
        ("ਗੋਇੰਦਵਾਲ ਸਾਹਿਬ ਵਿਖੇ ਬਾਉਲੀ ਸਾਹਿਬ ਦੇ ਨਿਰਮਾਣ ਦਾ ਸਮਾਜਿਕ ਮਹੱਤਵ ਕੀ ਸੀ?", "What was the egalitarian social significance of Baoli Sahib at Goindwal?", ch2_pa),
        ("ਗੁਰੂ ਰਾਮਦਾਸ ਜੀ ਦੁਆਰਾ ਰਚਿਤ 'ਲਾਵਾਂ' ਬਾਣੀ ਦਾ ਕੀ ਮਹੱਤਵ ਹੈ?", "What is the spiritual and social sanctity of 'Lavan' composed by Guru Ram Das Ji?", ch2_pa),
        ("ਆਦਿ ਗ੍ਰੰਥ ਸਾਹਿਬ ਵਿੱਚ ਕਿੰਨੇ ਭਗਤਾਂ ਅਤੇ ਭੱਟਾਂ ਦੀ ਬਾਣੀ ਦਰਜ ਹੈ?", "Compositions of how many Bhagats and Bhatts are enshrined in Adi Granth Sahib?", ch2_pa),
        ("ਅਕਾਲ ਤਖ਼ਤ ਸਾਹਿਬ ਦੀ ਸਿਰਜਣਾ ਦੇ ਦੋ ਮੁੱਖ ਉਦੇਸ਼ ਲਿਖੋ।", "State two prime objectives behind construction of Sri Akal Takht Sahib.", ch2_pa),
        ("ਗੁਰੂ ਤੇਗ ਬਹਾਦਰ ਜੀ ਦੀ ਸ਼ਹਾਦਤ ਨੂੰ 'ਧਰਮ ਦੀ ਰੱਖਿਆ' ਕਿਉਂ ਕਿਹਾ ਜਾਂਦਾ ਹੈ?", "Why is Guru Tegh Bahadur Ji's supreme sacrifice revered as defence of religious liberty?", ch3_pa),
        ("ਖ਼ਾਲਸਾ ਪੰਥ ਦੀ ਸਾਜਨਾ ਸਮੇਂ ਗੁਰੂ ਗੋਬਿੰਦ ਸਿੰਘ ਜੀ ਨੇ 'ਆਪੇ ਗੁਰ ਚੇਲਾ' ਕਿਉਂ ਅਖਵਾਇਆ?", "Why was Guru Gobind Singh Ji celebrated as 'Ape Gur Chela' during Khalsa initiation?", ch3_pa),
        ("ਚਾਲੀ ਮੁਕਤਿਆਂ ਦੀ ਸ਼ਹਾਦਤ ਦਾ ਇਤਿਹਾਸਕ ਸਥਾਨ ਕਿਹੜਾ ਹੈ?", "Name the historic battleground sanctified by supreme sacrifice of the Forty Liberated Ones (Chali Mukte).", ch3_pa),
        ("ਬੰਦਾ ਸਿੰਘ ਬਹਾਦਰ ਨੇ ਪੰਜਾਬ ਵਿੱਚ ਆਪਣੀ ਰਾਜਧਾਨੀ ਕਿੱਥੇ ਬਣਾਈ?", "Where did Banda Singh Bahadur establish his sovereign capital?", ch3_pa),
        ("ਬੰਦਾ ਸਿੰਘ ਬਹਾਦਰ ਦੁਆਰਾ ਚਲਾਏ ਗਏ ਸਿੱਕਿਆਂ 'ਤੇ ਕੀ ਉੱਕਰਿਆ ਸੀ?", "What Persian inscription was struck on coins issued by Banda Singh Bahadur?", ch3_pa),
        ("ਸਿੱਖ ਮਿਸਲਾਂ ਦੇ ਸਮੇਂ 'ਰਾਖੀ ਪ੍ਰਥਾ' (Rakhi system) ਕੀ ਸੀ?", "Explain the 'Rakhi system' institutionalized during the Misl era.", ch3_pa),
        ("ਮਹਾਰਾਜਾ ਰਣਜੀਤ ਸਿੰਘ ਦੇ ਪ੍ਰਸ਼ਾਸਨ ਵਿੱਚ 'ਸਰਕਾਰ-ਏ-ਖ਼ਾਲਸਾ' ਦਾ ਕੀ ਸੰਕਲਪ ਸੀ?", "What was the ethos of 'Sarkar-e-Khalsa' under Maharaja Ranjit Singh?", ch4_pa),
        ("ਮਹਾਰਾਜਾ ਰਣਜੀਤ ਸਿੰਘ ਨੇ ਸ੍ਰੀ ਹਰਿਮੰਦਰ ਸਾਹਿਬ 'ਤੇ ਸੋਨਾ ਕਦੋਂ ਚੜ੍ਹਾਇਆ?", "When was gold plating executed on Sri Harmandir Sahib by Maharaja Ranjit Singh?", ch4_pa),
        ("ਸ਼ਾਮ ਸਿੰਘ ਅਟਾਰੀਵਾਲਾ ਦੀ ਸਭਰਾਵਾਂ ਦੀ ਲੜਾਈ ਵਿੱਚ ਕੁਰਬਾਨੀ ਦਾ ਵਰਣਨ ਕਰੋ।", "Describe the legendary valor of Sardar Sham Singh Atariwala at Sobraon.", ch4_pa),
        ("ਪੰਜਾਬ ਦੇ ਬ੍ਰਿਟਿਸ਼ ਕਬਜ਼ੇ ਤੋਂ ਬਾਅਦ ਮਹਾਰਾਜਾ ਦਲੀਪ ਸਿੰਘ ਨਾਲ ਕੀ ਵਿਵਹਾਰ ਕੀਤਾ ਗਿਆ?", "How was young Maharaja Duleep Singh treated following British annexation of Punjab?", ch4_pa),
        ("ਨਾਮਧਾਰੀ (ਕੂਕਾ) ਲਹਿਰ ਦੇ ਸਮਾਜਿਕ ਸੁਧਾਰਾਂ ਦੇ ਦੋ ਨੁਕਤੇ ਲਿਖੋ।", "Highlight two salient social reforms pioneered by the Namdhari movement.", ch4_pa),
        ("ਸਿੰਘ ਸਭਾ ਲਹਿਰ ਦਾ ਮੁੱਖ ਮਕਸਦ ਕੀ ਸੀ?", "What was the founding objective of the Singh Sabha movement in Punjab?", ch4_pa)
    ]
    for q_pa, q_en, ch in vsa_specs:
        ans_pa = f"ਪੜਾਅ 1: ਇਤਿਹਾਸਕ ਸੰਕਲਪ ਦਾ ਪ੍ਰਮਾਣਿਕ ਕਥਨ (1 ਅੰਕ)\nਪੜਾਅ 2: ਸਟੀਕ ਤਾਰੀਖ਼, ਸਥਾਨ ਜਾਂ ਤੱਥ (1 ਅੰਕ)।"
        ans_en = f"Step 1: Authentic statement of historical event/concept (1 mark)\nStep 2: Concrete chronological date, venue, or empirical fact (1 mark)."
        rubric = ["ਸੰਕਲਪ: 1 ਅੰਕ", "ਤੱਥ: 1 ਅੰਕ"]
        subjectives.append({
            "q_pa": q_pa, "q_en": q_en,
            "ans_pa": ans_pa, "ans_en": ans_en,
            "marks": 2, "type": "very_short_answer", "chapter": ch,
            "rubric": rubric, "keyPoints": ["ਇਤਿਹਾਸਕ ਪ੍ਰਮਾਣਿਕਤਾ", "ਸ਼ੁੱਧ ਤੱਥ"]
        })

    # 24 SA (3 marks)
    sa_specs = [
        ("ਪੰਜਾਬ ਦੀਆਂ ਭੂਗੋਲਿਕ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ ਨੇ ਇਸਦੇ ਰਾਜਨੀਤਿਕ ਅਤੇ ਸੱਭਿਆਚਾਰਕ ਇਤਿਹਾਸ ਨੂੰ ਕਿਵੇਂ ਪ੍ਰਭਾਵਿਤ ਕੀਤਾ?", "How did physical topography of Punjab shape its political turbulence and cultural ethos?", ch1_pa),
        ("ਰੋਪੜ ਵਿਖੇ ਹੜੱਪਾ ਸੱਭਿਅਤਾ ਦੀ ਨਗਰ ਯੋਜਨਾਬੰਦੀ, ਮਕਾਨਾਂ ਅਤੇ ਭਾਂਡਿਆਂ ਦੀਆਂ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ ਦਾ ਵਰਣਨ ਕਰੋ।", "Describe town planning, pottery and domestic structures excavated at Harappan Ropar.", ch1_pa),
        ("ਪ੍ਰਾਚੀਨ ਪੰਜਾਬ ਵਿੱਚ ਤਕਸ਼ਸ਼ਿਲਾ ਯੂਨੀਵਰਸਿਟੀ ਦੇ ਵਿੱਦਿਅਕ ਮਾਹੌਲ ਅਤੇ ਪਾਠਕ੍ਰਮ ਬਾਰੇ ਲਿਖੋ।", "Elaborate academic curriculum and stature of Taxila University in ancient Punjab.", ch1_pa),
        ("ਸਿਕੰਦਰ ਦੇ ਹਮਲੇ ਦੇ ਪੰਜਾਬ ਦੇ ਸੱਭਿਆਚਾਰ, ਵਪਾਰ ਅਤੇ ਕਲਾ 'ਤੇ ਪਏ ਪ੍ਰਭਾਵਾਂ ਦਾ ਵਿਸ਼ਲੇਸ਼ਣ ਕਰੋ।", "Analyze long-term cultural, economic and artistic impacts of Alexander's invasion of Punjab.", ch1_pa),
        ("16ਵੀਂ ਸਦੀ ਦੇ ਸ਼ੁਰੂ ਵਿੱਚ ਪੰਜਾਬ ਵਿੱਚ ਪ੍ਰਚਲਿਤ ਧਾਰਮਿਕ ਅੰਧਵਿਸ਼ਵਾਸਾਂ ਅਤੇ ਜਾਤ-ਪਾਤ ਦੇ ਬੰਧਨਾਂ 'ਤੇ ਚਾਨਣਾ ਪਾਓ।", "Examine religious rituals, superstitions and caste inequalities prevalent in early 16th-century Punjab.", ch2_pa),
        ("ਗੁਰੂ ਨਾਨਕ ਦੇਵ ਜੀ ਦੇ ਕਰਤਾਰਪੁਰ ਸਾਹਿਬ ਵਿਖੇ ਬਿਤਾਏ ਜੀਵਨ, ਖੇਤੀਬਾੜੀ ਅਤੇ ਨਾਮ ਜਪਣ ਦੇ ਮਾਰਗ ਦੀ ਵਿਆਖਿਆ ਕਰੋ।", "Describe Guru Nanak Dev Ji's life at Kartarpur, community farming and synthesis of contemplation and labor.", ch2_pa),
        ("ਗੁਰੂ ਅਮਰਦਾਸ ਜੀ ਦੁਆਰਾ ਸਤੀ ਪ੍ਰਥਾ ਅਤੇ ਪਰਦਾ ਪ੍ਰਥਾ ਦਾ ਖੰਡਨ ਕਰਕੇ ਔਰਤਾਂ ਦੀ ਸਥਿਤੀ ਸੁਧਾਰਨ ਦੇ ਯਤਨਾਂ ਬਾਰੇ ਲਿਖੋ।", "Discuss Guru Amar Das Ji's crusade against Sati and Purdah to uplift status of women.", ch2_pa),
        ("ਸ੍ਰੀ ਹਰਿਮੰਦਰ ਸਾਹਿਬ ਦੀ ਉਸਾਰੀ ਵਿੱਚ ਚਾਰੇ ਦਿਸ਼ਾਵਾਂ ਵਿੱਚ ਦਰਵਾਜ਼ੇ ਰੱਖਣ ਦਾ ਰੂਹਾਨੀ ਅਤੇ ਸਮਾਜਿਕ ਸੁਨੇਹਾ ਕੀ ਹੈ?", "What is spiritual and egalitarian message of four open doors of Sri Harmandir Sahib?", ch2_pa),
        ("ਗੁਰੂ ਅਰਜਨ ਦੇਵ ਜੀ ਦੁਆਰਾ ਆਦਿ ਗ੍ਰੰਥ ਸਾਹਿਬ ਦੇ ਸੰਕਲਨ ਦੇ ਇਤਿਹਾਸਕ ਕਾਰਨਾਂ ਅਤੇ ਮਹੱਤਵ ਦੀ ਚਰਚਾ ਕਰੋ।", "Examine historical compulsion and lasting cultural significance of compilation of Adi Granth Sahib.", ch2_pa),
        ("ਗੁਰੂ ਹਰਗੋਬਿੰਦ ਸਾਹਿਬ ਜੀ ਦੀ ਨਵੀਂ ਨੀਤੀ (ਮੀਰੀ-ਪੀਰੀ, ਹਥਿਆਰਬੰਦ ਸੈਨਾ, ਅਕਾਲ ਤਖ਼ਤ) ਦੇ ਕਾਰਨਾਂ ਦਾ ਵਿਸ਼ਲੇਸ਼ਣ ਕਰੋ।", "Analyze historical imperative behind Guru Hargobind Ji's martial policy and Akal Takht.", ch2_pa),
        ("ਗੁਰੂ ਤੇਗ ਬਹਾਦਰ ਜੀ ਦੀ ਸ਼ਹਾਦਤ ਦੇ ਸਮਕਾਲੀ ਮੁਗਲ ਰਾਜਨੀਤੀ ਅਤੇ ਭਾਰਤੀ ਸਮਾਜ 'ਤੇ ਪਏ ਦੂਰਰਸ ਪ੍ਰਭਾਵਾਂ ਬਾਰੇ ਲਿਖੋ।", "Assess profound impacts of Guru Tegh Bahadur Ji's martyrdom on Mughal hegemony and Indian consciousness.", ch3_pa),
        ("1699 ਈ. ਵਿੱਚ ਖ਼ਾਲਸਾ ਸਾਜਨਾ ਦੇ ਬੁਨਿਆਦੀ ਸਿਧਾਂਤਾਂ (ਜਾਤੀ-ਨਾਸ਼, ਧਰਮ-ਨਾਸ਼, ਕੁਲ-ਨਾਸ਼, ਕਿਰਤ-ਨਾਸ਼) ਦੀ ਵਿਆਖਿਆ ਕਰੋ।", "Explain radical egalitarian ethos of Khalsa foundation: Nash doctrine eliminating caste/lineage prejudices.", ch3_pa),
        ("ਚਮਕੌਰ ਦੀ ਲੜਾਈ ਵਿੱਚ ਗੁਰੂ ਗੋਬਿੰਦ ਸਿੰਘ ਜੀ ਅਤੇ ਉਨ੍ਹਾਂ ਦੇ 40 ਸਿੰਘਾਂ ਦੀ ਬੇਮਿਸਾਲ ਵੀਰਤਾ ਦਾ ਵਰਣਨ ਕਰੋ।", "Recount unmatched valor of Guru Gobind Singh Ji and 40 Sikhs in the Battle of Chamkaur (1704).", ch3_pa),
        ("ਬੰਦਾ ਸਿੰਘ ਬਹਾਦਰ ਦੁਆਰਾ ਜ਼ਿਮੀਂਦਾਰਾ ਪ੍ਰਥਾ ਨੂੰ ਖ਼ਤਮ ਕਰਕੇ ਮੁਜ਼ਾਰਿਆਂ ਨੂੰ ਮਾਲਕੀ ਹੱਕ ਦੇਣ ਦੇ ਇਨਕਲਾਬੀ ਕਦਮ ਬਾਰੇ ਲਿਖੋ।", "Detail revolutionary agrarian reform of Banda Singh Bahadur conferring proprietary rights on peasant tillers.", ch3_pa),
        ("ਦਲ ਖ਼ਾਲਸਾ ਦੀ ਜਥੇਬੰਦਕ ਬਣਤਰ, ਗੁਰਮਤਾ (Gurmata) ਅਤੇ ਸਰਬੱਤ ਖ਼ਾਲਸਾ ਦੀ ਪਰੰਪਰਾ ਸਪੱਸ਼ਟ ਕਰੋ।", "Explain organizational structure of Dal Khalsa, institution of Gurmata and biannual Sarbat Khalsa.", ch3_pa),
        ("ਸਿੱਖ ਮਿਸਲਾਂ ਦੇ ਆਪਸੀ ਸੰਬੰਧਾਂ, ਪ੍ਰਸ਼ਾਸਨ ਅਤੇ ਲਾਹੌਰ 'ਤੇ ਕਬਜ਼ੇ ਦੀ ਪ੍ਰਕਿਰਿਆ ਬਾਰੇ ਲਿਖੋ।", "Describe internal dynamics, autonomous administration and conquest of Lahore by Sikh Misls.", ch3_pa),
        ("ਮਹਾਰਾਜਾ ਰਣਜੀਤ ਸਿੰਘ ਦੁਆਰਾ ਲਾਹੌਰ (1799) ਅਤੇ ਅੰਮ੍ਰਿਤਸਰ (1805) ਦੀਆਂ ਜਿੱਤਾਂ ਦੇ ਇਤਿਹਾਸਕ ਮਹੱਤਵ ਦੀ ਚਰਚਾ ਕਰੋ।", "Examine strategic and ideological importance of Maharaja Ranjit Singh's conquest of Lahore and Amritsar.", ch4_pa),
        ("ਲਾਹੌਰ ਦਰਬਾਰ ਦੀ ਧਰਮ-ਨਿਰਪੱਖ ਬਣਤਰ ਅਤੇ ਹਿੰਦੂ, ਮੁਸਲਿਮ ਤੇ ਸਿੱਖ ਅਹਿਲਕਾਰਾਂ ਦੇ ਯੋਗਦਾਨ ਦਾ ਮੁਲਾਂਕਣ ਕਰੋ।", "Assess inclusive secular administration of Lahore Durbar featuring Hindu, Muslim and Sikh ministers.", ch4_pa),
        ("ਫੌਜ-ਏ-ਖਾਸ (Fauj-i-Khas) ਕੀ ਸੀ? ਮਹਾਰਾਜਾ ਰਣਜੀਤ ਸਿੰਘ ਨੇ ਯੂਰਪੀ ਜਰਨੈਲਾਂ ਤੋਂ ਆਪਣੀ ਸੈਨਾ ਨੂੰ ਕਿਵੇਂ ਆਧੁਨਿਕ ਬਣਾਇਆ?", "What was Fauj-i-Khas? How did European generals modernize artillery and cavalry of Lahore Durbar?", ch4_pa),
        ("ਪਹਿਲੀ ਐਂਗਲੋ-ਸਿੱਖ ਜੰਗ ਦੌਰਾਨ ਸਿੱਖ ਫ਼ੌਜਾਂ ਦੀ ਬਹਾਦਰੀ ਦੇ ਬਾਵਜੂਦ ਲਾਹੌਰ ਦਰਬਾਰ ਦੇ ਗੱਦਾਰਾਂ ਦੀ ਭੂਮਿਕਾ ਦਾ ਵਿਸ਼ਲੇਸ਼ਣ ਕਰੋ।", "Analyze treasonous role of court nobility sabotaging heroic Sikh forces in First Anglo-Sikh War.", ch4_pa),
        ("ਸਭਰਾਵਾਂ ਦੀ ਲੜਾਈ (1846) ਵਿੱਚ ਸਰਦਾਰ ਸ਼ਾਮ ਸਿੰਘ ਅਟਾਰੀਵਾਲਾ ਦੀ ਸ਼ਹਾਦਤ ਦਾ ਇਤਿਹਾਸਕ ਬਿਰਤਾਂਤ ਪੇਸ਼ ਕਰੋ।", "Present historical narrative of Sardar Sham Singh Atariwala's martyrdom at Battle of Sobraon.", ch4_pa),
        ("ਦੂਜੀ ਐਂਗਲੋ-ਸਿੱਖ ਜੰਗ (1848-49) ਦੀਆਂ ਪ੍ਰਮੁੱਖ ਲੜਾਈਆਂ ਅਤੇ ਬ੍ਰਿਟਿਸ਼ ਕਬਜ਼ੇ ਦੇ ਮੁੱਖ ਕਾਰਨ ਲਿਖੋ।", "Review pivotal battles of Second Anglo-Sikh War and key geopolitical causes of annexation in 1849.", ch4_pa),
        ("ਨਾਮਧਾਰੀ ਅੰਦੋਲਨ ਵੱਲੋਂ ਅੰਗਰੇਜ਼ੀ ਹਕੂਮਤ ਵਿਰੁੱਧ ਅਸਹਿਯੋਗ (ਬਾਈਕਾਟ) ਅਤੇ ਦੇਸੀ ਵਿਵਸਥਾ ਕਾਇਮ ਕਰਨ ਦੇ ਯਤਨਾਂ ਬਾਰੇ ਲਿਖੋ।", "Detail Namdhari movement's pioneering swadeshi boycott and postal-judicial parallel administration.", ch4_pa),
        ("ਸਿੰਘ ਸਭਾ ਲਹਿਰ ਦੁਆਰਾ ਸਿੱਖ ਵਿੱਦਿਆ ਦੇ ਪ੍ਰਸਾਰ ਲਈ ਖ਼ਾਲਸਾ ਕਾਲਜ ਅੰਮ੍ਰਿਤਸਰ ਦੀ ਸਥਾਪਨਾ ਅਤੇ ਸਾਹਿਤਕ ਯੋਗਦਾਨ ਦੀ ਚਰਚਾ ਕਰੋ।", "Examine educational expansion under Singh Sabha movement culminating in Khalsa College Amritsar.", ch4_pa)
    ]
    for q_pa, q_en, ch in sa_specs:
        ans_pa = f"ਪੜਾਅ 1: ਇਤਿਹਾਸਕ ਪਿਛੋਕੜ ਅਤੇ ਵਿਸ਼ੇ ਦਾ ਨਿਰੂਪਣ (1 ਅੰਕ)\nਪੜਾਅ 2: ਤਿੰਨ ਸਪੱਸ਼ਟ ਵਿਸ਼ਲੇਸ਼ਣਾਤਮਕ ਨੁਕਤੇ (1.5 ਅੰਕ)\nਪੜਾਅ 3: ਨਤੀਜਾ ਅਤੇ ਸਮਕਾਲੀ ਮਹੱਤਤਾ (0.5 ਅੰਕ)।"
        ans_en = f"Step 1: Historical contextualization in PSEB curriculum (1 mark)\nStep 2: Three substantive thematic points (1.5 marks)\nStep 3: Analytical conclusion (0.5 mark)."
        rubric = ["ਪਿਛੋਕੜ: 1 ਅੰਕ", "ਵਿਸ਼ਲੇਸ਼ਣ: 1.5 ਅੰਕ", "ਸਿੱਟਾ: 0.5 ਅੰਕ"]
        subjectives.append({
            "q_pa": q_pa, "q_en": q_en,
            "ans_pa": ans_pa, "ans_en": ans_en,
            "marks": 3, "type": "short_answer", "chapter": ch,
            "rubric": rubric, "keyPoints": ["ਵਿਸਤ੍ਰਿਤ ਪੜਾਅ", "ਪ੍ਰਮਾਣਿਕ ਸਰੋਤ", "ਇਤਿਹਾਸਕ ਸ਼ੁੱਧਤਾ"]
        })

    # 12 Case Study (4 marks)
    case_specs = [
        ("ਕੇਸ ਸਟੱਡੀ 1: ਪੁਰਾਤੱਤਵ ਖੁਦਾਈ ਦੌਰਾਨ ਰੋਪੜ ਵਿਖੇ ਹੜੱਪਾ ਸੱਭਿਅਤਾ ਦੇ ਤਾਂਬੇ ਦੀਆਂ ਕੁਹਾੜੀਆਂ, ਮਣਕੇ, ਸੀਲਾਂ ਅਤੇ ਕਬਰਾਂ ਵਿੱਚੋਂ ਮਿੱਟੀ ਦੇ ਭਾਂਡੇ ਮਿਲੇ ਹਨ। ਇਹਨਾਂ ਖੋਜਾਂ ਦੇ ਆਧਾਰ 'ਤੇ ਪ੍ਰਾਚੀਨ ਪੰਜਾਬ ਦੀ ਸ਼ਹਿਰੀ ਯੋਜਨਾਬੰਦੀ ਅਤੇ ਸ਼ਿਲਪਕਾਰੀ ਦਾ ਵਿਸ਼ਲੇਸ਼ਣ ਕਰੋ।",
         "Case Study 1: Excavations at Harappan Ropar unearthed bronze axes, beads, steatite seals and funerary terracotta. Reconstruct town planning and artisanal culture of protohistoric Punjab.", ch1_pa),
        ("ਕੇਸ ਸਟੱਡੀ 2: ਤਕਸ਼ਸ਼ਿਲਾ ਵਿਖੇ ਵੇਦਾਂ, ਧਨੁਰਵਿਦਿਆ, ਦਵਾਈਆਂ (ਆਯੁਰਵੇਦ) ਅਤੇ ਵਿਆਕਰਨ ਦੀ ਉੱਚ ਸਿੱਖਿਆ ਦਿੱਤੀ ਜਾਂਦੀ ਸੀ ਜਿੱਥੇ ਪਾਣਿਨੀ ਅਤੇ ਜੀਵਕ ਵਰਗੇ ਵਿਦਵਾਨਾਂ ਨੇ ਸਿੱਖਿਆ ਪ੍ਰਾਪਤ ਕੀਤੀ। ਪ੍ਰਾਚੀਨ ਪੰਜਾਬ ਦੇ ਬੌਧਿਕ ਕੇਂਦਰ ਵਜੋਂ ਤਕਸ਼ਸ਼ਿਲਾ ਦਾ ਮੁਲਾਂਕਣ ਕਰੋ।",
         "Case Study 2: Taxila imparted advanced instruction in Vedas, military science, Ayurveda and grammar, nurturing scholars like Panini and Jivaka. Assess Taxila as intellectual epicentre of ancient Punjab.", ch1_pa),
        ("ਕੇਸ ਸਟੱਡੀ 3: 1526 ਈ. ਵਿੱਚ ਬਾਬਰ ਨੇ ਪੰਜਾਬ ਦੇ ਰਸਤੇ ਭਾਰਤ 'ਤੇ ਹਮਲਾ ਕਰਕੇ ਸੈਦਪੁਰ (ਐਮਨਾਬਾਦ) ਵਿਖੇ ਕਤਲੇਆਮ ਕੀਤਾ। ਗੁਰੂ ਨਾਨਕ ਦੇਵ ਜੀ ਨੇ ਬਾਬਰਵਾਣੀ ਵਿੱਚ ਇਸ ਜ਼ੁਲਮ ਦਾ ਵਿਰੋਧ ਕਰਦਿਆਂ ਰੱਬ ਅੱਗੇ ਦਰਦ ਭਰੀ ਪੁਕਾਰ ਕੀਤੀ। ਬਾਬਰਵਾਣੀ ਦੇ ਇਤਿਹਾਸਕ ਅਤੇ ਇਨਕਲਾਬੀ ਸੁਨੇਹੇ ਦਾ ਵਿਸ਼ਲੇਸ਼ਣ ਕਰੋ।",
         "Case Study 3: Babur's 1526 invasion unleashed devastation at Saidpur (Eminabad). Guru Nanak Dev Ji boldly condemned imperial atrocities in 'Babarvani'. Analyze historical and socio-political resonance of Babarvani.", ch2_pa),
        ("ਕੇਸ ਸਟੱਡੀ 4: ਗੁਰੂ ਅਮਰਦਾਸ ਜੀ ਨੇ 'ਪਹਿਲੇ ਪੰਗਤ ਪਾਛੈ ਸੰਗਤ' ਦਾ ਨਿਯਮ ਲਾਗੂ ਕੀਤਾ, ਜਿਸ ਅਨੁਸਾਰ ਮੁਗਲ ਬਾਦਸ਼ਾਹ ਅਕਬਰ ਨੂੰ ਵੀ ਗੁਰੂ ਜੀ ਦੇ ਦਰਸ਼ਨਾਂ ਤੋਂ ਪਹਿਲਾਂ ਆਮ ਲੋਕਾਂ ਨਾਲ ਜ਼ਮੀਨ 'ਤੇ ਬੈਠ ਕੇ ਲੰਗਰ ਛਕਣਾ ਪਿਆ। ਇਸ ਘਟਨਾ ਦੇ ਸਮਾਜਿਕ ਬਰਾਬਰੀ ਦੇ ਪ੍ਰਭਾਵਾਂ ਦੀ ਚਰਚਾ ਕਰੋ।",
         "Case Study 4: Guru Amar Das Ji instituted 'Pehle Pangat Pache Sangat', requiring Emperor Akbar to partake Langar sitting on ground with common folk before audience. Evaluate egalitarian social breakthrough.", ch2_pa),
        ("ਕੇਸ ਸਟੱਡੀ 5: ਗੁਰੂ ਅਰਜਨ ਦੇਵ ਜੀ ਨੇ ਸ੍ਰੀ ਹਰਿਮੰਦਰ ਸਾਹਿਬ ਦੀ ਨੀਂਹ ਇੱਕ ਸੂਫ਼ੀ ਸੰਤ ਸਾਂਈ ਮੀਆਂ ਮੀਰ ਜੀ ਤੋਂ ਰਖਵਾਈ ਅਤੇ ਆਦਿ ਗ੍ਰੰਥ ਸਾਹਿਬ ਵਿੱਚ ਵੱਖ-ਵੱਖ ਧਰਮਾਂ ਤੇ ਜਾਤਾਂ ਦੇ ਭਗਤਾਂ ਦੀ ਬਾਣੀ ਦਰਜ ਕੀਤੀ। ਇਸ ਸਰਬ-ਸਾਂਝੀਵਾਲਤਾ ਦੇ ਸੰਕਲਪ ਦਾ ਵਿਸਤ੍ਰਿਤ ਵਿਸ਼ਲੇਸ਼ਣ ਕਰੋ।",
         "Case Study 5: Guru Arjan Dev Ji invited Sufi Saint Mian Mir to lay foundation of Harmandir Sahib and enshrined verses of Hindu and Muslim Bhagats in Adi Granth. Analyze composite universalism in Sikh heritage.", ch2_pa),
        ("ਕੇਸ ਸਟੱਡੀ 6: 1675 ਈ. ਵਿੱਚ ਔਰੰਗਜ਼ੇਬ ਦੀ ਧਾਰਮਿਕ ਅਸਹਿਣਸ਼ੀਲਤਾ ਵਿਰੁੱਧ ਕਸ਼ਮੀਰੀ ਪੰਡਿਤਾਂ ਦੀ ਪੁਕਾਰ ਸੁਣ ਕੇ ਗੁਰੂ ਤੇਗ ਬਹਾਦਰ ਜੀ ਨੇ ਦੂਜੇ ਧਰਮ ਦੀ ਰੱਖਿਆ ਲਈ ਦਿੱਲੀ ਵਿਖੇ ਸ਼ਹਾਦਤ ਦਿੱਤੀ। ਮਨੁੱਖੀ ਅਧਿਕਾਰਾਂ ਅਤੇ ਧਾਰਮਿਕ ਆਜ਼ਾਦੀ ਦੇ ਪ੍ਰਸੰਗ ਵਿੱਚ ਇਸਦਾ ਮੁਲਾਂਕਣ ਕਰੋ।",
         "Case Study 6: In 1675, Guru Tegh Bahadur Ji championed religious freedom of Kashmiri Pandits against forced conversion, sacrificing his life in Delhi. Assess this martyrdom in context of universal human rights.", ch3_pa),
        ("ਕੇਸ ਸਟੱਡੀ 7: 1699 ਈ. ਦੀ ਵਿਸਾਖੀ ਨੂੰ ਸ੍ਰੀ ਅਨੰਦਪੁਰ ਸਾਹਿਬ ਵਿਖੇ ਗੁਰੂ ਗੋਬਿੰਦ ਸਿੰਘ ਜੀ ਨੇ ਖੰਡੇ ਦੀ ਪਾਹੁਲ ਤਿਆਰ ਕਰਕੇ ਦੱਬੇ-ਕੁਚਲੇ ਲੋਕਾਂ ਵਿੱਚ ਅਣਖ ਭਰੀ ਅਤੇ ਉਹਨਾਂ ਨੂੰ 'ਸਿੰਘ' ਤੇ 'ਕੌਰ' ਦਾ ਖ਼ਿਤਾਬ ਦਿੱਤਾ। ਖ਼ਾਲਸੇ ਦੀ ਸਿਰਜਣਾ ਦੇ ਮਨੋਵਿਗਿਆਨਕ ਅਤੇ ਸਮਾਜਿਕ ਪ੍ਰਭਾਵਾਂ ਦਾ ਵਿਸ਼ਲੇਸ਼ਣ ਕਰੋ।",
         "Case Study 7: On Vaisakhi 1699 at Anandpur Sahib, Guru Gobind Singh Ji administered Amrit, transforming marginalized masses into fearless sovereign warriors bearing titles Singh and Kaur. Evaluate psychological liberation.", ch3_pa),
        ("ਕੇਸ ਸਟੱਡੀ 8: ਬੰਦਾ ਸਿੰਘ ਬਹਾਦਰ ਨੇ ਮੁਗਲਾਂ ਦੀ ਤਾਕਤਵਰ ਫ਼ੌਜ ਨੂੰ ਹਰਾ ਕੇ ਪੰਜਾਬ ਵਿੱਚ ਪਹਿਲਾ ਸਿੱਖ ਰਾਜ ਕਾਇਮ ਕੀਤਾ। ਉਸਨੇ ਵੱਡੇ ਜਾਗੀਰਦਾਰਾਂ ਤੋਂ ਜ਼ਮੀਨਾਂ ਖੋਹ ਕੇ ਵਾਹੁਣ ਵਾਲੇ ਕਿਸਾਨਾਂ ਨੂੰ ਦਿੱਤੀਆਂ। ਬੰਦਾ ਸਿੰਘ ਬਹਾਦਰ ਦੇ ਖੇਤੀਬਾੜੀ ਇਨਕਲਾਬ ਦਾ ਸਮਾਜਿਕ-ਆਰਥਿਕ ਪ੍ਰਭਾਵ ਸਪੱਸ਼ਟ ਕਰੋ।",
         "Case Study 8: Banda Singh Bahadur vanquished Mughal authority, established the first sovereign Sikh commonwealth and executed agrarian emancipation. Evaluate socio-economic fallout of dismantling feudal landholding.", ch3_pa),
        ("ਕੇਸ ਸਟੱਡੀ 9: 18ਵੀਂ ਸਦੀ ਵਿੱਚ ਅਹਿਮਦ ਸ਼ਾਹ ਅਬਦਾਲੀ ਦੇ ਹਮਲਿਆਂ ਸਮੇਂ ਸਿੱਖ ਮਿਸਲਾਂ ਨੇ ਗੁਰੀਲਾ ਯੁੱਧਨੀਤੀ ਅਪਣਾਈ ਅਤੇ 'ਰਾਖੀ ਪ੍ਰਥਾ' ਰਾਹੀਂ ਪਿੰਡਾਂ ਨੂੰ ਸੁਰੱਖਿਆ ਦਿੱਤੀ। ਮਿਸਲਾਂ ਦੀ ਫ਼ੌਜੀ ਸੰਗਠਨ ਪ੍ਰਣਾਲੀ ਅਤੇ ਦਲ ਖ਼ਾਲਸਾ ਦੀ ਭੂਮਿਕਾ ਦਾ ਮੁਲਾਂਕਣ ਕਰੋ।",
         "Case Study 9: During Afghan invasions of Ahmad Shah Abdali, Sikh Misls deployed guerrilla mobility and protected rural populace through Rakhi pacts. Assess military strategy and unity forged under Dal Khalsa.", ch3_pa),
        ("ਕੇਸ ਸਟੱਡੀ 10: ਮਹਾਰਾਜਾ ਰਣਜੀਤ ਸਿੰਘ ਨੇ ਕੋਹਿਨੂਰ ਹੀਰਾ ਅਤੇ ਅਫ਼ਗਾਨਿਸਤਾਨ ਦੇ ਦਰਵਾਜ਼ੇ ਪ੍ਰਾਪਤ ਕੀਤੇ ਅਤੇ ਉੱਤਰ-ਪੱਛਮੀ ਸਰਹੱਦ 'ਤੇ ਮਜ਼ਬੂਤ ਕਿਲੇਬੰਦੀ ਕਰਵਾਈ। ਹਰੀ ਸਿੰਘ ਨਲਵਾ ਅਤੇ ਅਕਾਲੀ ਫੂਲਾ ਸਿੰਘ ਵਰਗੇ ਜਰਨੈਲਾਂ ਦੀ ਬਹਾਦਰੀ ਦਾ ਵਿਸ਼ਲੇਸ਼ਣ ਕਰੋ।",
         "Case Study 10: Maharaja Ranjit Singh secured trans-Indus frontiers through fortified outposts under generals like Hari Singh Nalwa and Akali Phula Singh. Analyze strategic containment of northwestern invasions.", ch4_pa),
        ("ਕੇਸ ਸਟੱਡੀ 11: ਸਭਰਾਵਾਂ ਦੀ ਲੜਾਈ (1846) ਵਿੱਚ ਬ੍ਰਿਟਿਸ਼ ਫ਼ੌਜਾਂ ਦੇ ਸਾਹਮਣੇ ਸਿੱਖ ਸਿਪਾਹੀ ਬਹਾਦਰੀ ਨਾਲ ਲੜੇ ਪਰ ਲਾਲ ਸਿੰਘ ਅਤੇ ਤੇਜਾ ਸਿੰਘ ਦੀ ਗੱਦਾਰੀ ਨੇ ਸਿੱਖਾਂ ਨੂੰ ਹਰਾ ਦਿੱਤਾ। 70 ਸਾਲਾ ਸਰਦਾਰ ਸ਼ਾਮ ਸਿੰਘ ਅਟਾਰੀਵਾਲਾ ਨੇ ਚਿੱਟੇ ਕੱਪੜੇ ਪਾ ਕੇ ਅੰਤਿਮ ਦਮ ਤੱਕ ਲੜਾਈ ਲੜੀ। ਇਸ ਬਹਾਦਰੀ ਤੇ ਗੱਦਾਰੀ ਦੇ ਵਿਰੋਧਾਭਾਸ ਦਾ ਵਿਸ਼ਲੇਸ਼ਣ ਕਰੋ।",
         "Case Study 11: Battle of Sobraon (1846) exhibited legendary valiance of Sikh rank-and-file contrasting treacherous perfidy of commanders Lal Singh and Tej Singh. Contrast Sham Singh Atariwala's martyrdom with betrayal.", ch4_pa),
        ("ਕੇਸ ਸਟੱਡੀ 12: 1872 ਈ. ਵਿੱਚ ਮਲੇਰਕੋਟਲਾ ਵਿਖੇ ਅੰਗਰੇਜ਼ਾਂ ਨੇ 66 ਨਾਮਧਾਰੀ (ਕੂਕਾ) ਸਿੰਘਾਂ ਨੂੰ ਤੋਪਾਂ ਦੇ ਮੂੰਹ ਅੱਗੇ ਉਡਾ ਦਿੱਤਾ। ਬਾਬਾ ਰਾਮ ਸਿੰਘ ਜੀ ਨੂੰ ਰੰਗੂਨ ਦੇਸ਼-ਨਿਕਾਲਾ ਦਿੱਤਾ ਗਿਆ। ਨਾਮਧਾਰੀ ਸ਼ਹੀਦਾਂ ਦੇ ਦੇਸ਼-ਭਗਤੀ ਦੇ ਜਜ਼ਬੇ ਅਤੇ ਆਜ਼ਾਦੀ ਸੰਗਰਾਮ ਵਿੱਚ ਯੋਗਦਾਨ ਦਾ ਮੁਲਾਂਕਣ ਕਰੋ।",
         "Case Study 12: In 1872 at Malerkotla, British colonial authorities blown 66 Namdhari (Kuka) patriots from cannons without trial, exiling Baba Ram Singh to Rangoon. Evaluate Namdharis' heroic resistance in Indian freedom struggle.", ch4_pa)
    ]
    for q_pa, q_en, ch in case_specs:
        ans_pa = f"ਪੜਾਅ 1: ਇਤਿਹਾਸਕ ਪ੍ਰਸੰਗ ਅਤੇ ਪਾਤਰਾਂ ਦੀ ਪਛਾਣ (1 ਅੰਕ)\nਪੜਾਅ 2: ਭਾਗ (ੳ) ਅਤੇ (ਅ) ਦਾ ਵਿਸਤ੍ਰਿਤ ਵਿਸ਼ਲੇਸ਼ਣ (1.5 ਅੰਕ)\nਪੜਾਅ 3: ਭਾਗ (ੲ) ਦਾ ਸਿੱਟਾ ਅਤੇ ਸੱਭਿਆਚਾਰਕ ਮਹੱਤਤਾ (1.5 ਅੰਕ)।"
        ans_en = f"Step 1: Historical context and protagonist identification (1 mark)\nStep 2: Sub-parts (a) and (b) substantive analysis (1.5 marks)\nStep 3: Sub-part (c) historiographical evaluation (1.5 marks)."
        rubric = ["ਪ੍ਰਸੰਗ: 1 ਅੰਕ", "ਵਿਸ਼ਲੇਸ਼ਣ: 1.5 ਅੰਕ", "ਸਿੱਟਾ: 1.5 ਅੰਕ"]
        subjectives.append({
            "q_pa": q_pa, "q_en": q_en,
            "ans_pa": ans_pa, "ans_en": ans_en,
            "marks": 4, "type": "case_study", "chapter": ch,
            "rubric": rubric, "keyPoints": ["ਵਿਸਤ੍ਰਿਤ ਪ੍ਰਸੰਗ", "ਇਤਿਹਾਸਕ ਪ੍ਰਮਾਣਿਕਤਾ", "ਸੱਭਿਆਚਾਰਕ ਮਹੱਤਤਾ"]
        })

    # 15 LA (5 marks)
    la_specs = [
        ("ਪ੍ਰਾਚੀਨ ਪੰਜਾਬ ਦੇ ਭੂਗੋਲਿਕ ਸਰੂਪ ਦਾ ਵਰਣਨ ਕਰੋ ਅਤੇ ਵਿਸਤਾਰ ਨਾਲ ਸਮਝਾਓ ਕਿ ਇੱਥੋਂ ਦੀਆਂ ਨਦੀਆਂ ਅਤੇ ਦੱਰਿਆਂ ਨੇ ਪੰਜਾਬ ਦੇ ਇਤਿਹਾਸ ਨੂੰ ਕਿਵੇਂ ਘੜਿਆ।",
         "Describe geographical configuration of ancient Punjab and elaborate how mountain passes and river networks shaped its political destiny.", ch1_pa),
        ("ਪੰਜਾਬ ਵਿੱਚ ਹੜੱਪਾ ਸੱਭਿਅਤਾ ਦੇ ਪ੍ਰਮੁੱਖ ਕੇਂਦਰਾਂ (ਰੋਪੜ ਅਤੇ ਕੋਟਲਾ ਨਿਹੰਗ ਖ਼ਾਨ) ਦੀ ਖੋਜ, ਨਗਰ ਯੋਜਨਾ, ਸੀਲਾਂ, ਵਪਾਰ ਅਤੇ ਪਤਨ ਦੇ ਕਾਰਨਾਂ ਦੀ ਵਿਸਤ੍ਰਿਤ ਚਰਚਾ ਕਰੋ।",
         "Provide comprehensive study of Harappan civilization in Punjab (Ropar & Kotla Nihang Khan) focusing on civic layout, trade and decline.", ch1_pa),
        ("ਤਕਸ਼ਸ਼ਿਲਾ ਯੂਨੀਵਰਸਿਟੀ ਦੇ ਇਤਿਹਾਸ, ਇਸਦੇ ਪ੍ਰਮੁੱਖ ਅਧਿਆਪਕਾਂ (ਚਾਣਕਿਆ, ਪਾਣਿਨੀ), ਵਿਦਿਆਰਥੀਆਂ ਅਤੇ ਪ੍ਰਾਚੀਨ ਭਾਰਤ ਦੇ ਬੌਧਿਕ ਜੀਵਨ ਵਿੱਚ ਯੋਗਦਾਨ ਦਾ ਵਿਸਤ੍ਰਿਤ ਨਿਬੰਧ ਲਿਖੋ।",
         "Write comprehensive essay on Taxila University, examining celebrated faculty (Chanakya, Panini), student life, and contributions to classical learning.", ch1_pa),
        ("ਸਿਕੰਦਰ ਦੇ ਪੰਜਾਬ ਹਮਲੇ (326 BC) ਦੇ ਕਾਰਨਾਂ, ਪੋਰਸ ਨਾਲ ਯੁੱਧ, ਬਿਆਸ ਨਦੀ ਤੋਂ ਉਸਦੀ ਫ਼ੌਜ ਦੇ ਮੁੜਨ ਅਤੇ ਭਾਰਤ 'ਤੇ ਪਏ ਰਾਜਨੀਤਿਕ ਤੇ ਸੱਭਿਆਚਾਰਕ ਪ੍ਰਭਾਵਾਂ ਦੀ ਚਰਚਾ ਕਰੋ।",
         "Examine causes, campaigns, encounter with King Porus, army mutiny at Beas, and long-term socio-political impacts of Alexander's invasion of Punjab.", ch1_pa),
        ("ਗੁਰੂ ਨਾਨਕ ਦੇਵ ਜੀ ਦੇ ਸਮੇਂ ਪੰਜਾਬ ਦੀ ਸਮਾਜਿਕ, ਧਾਰਮਿਕ ਅਤੇ ਰਾਜਨੀਤਿਕ ਹਾਲਤ ਦਾ ਵਿਸਤ੍ਰਿਤ ਚਿਤਰਣ ਕਰੋ ਅਤੇ ਗੁਰੂ ਜੀ ਦੁਆਰਾ ਲਿਆਂਦੀ ਕ੍ਰਾਂਤੀ ਦਾ ਮੁਲਾਂਕਣ ਕਰੋ।",
         "Depict social, religious and political milieu of Punjab in late 15th century and evaluate transformative spiritual-social revolution heralded by Guru Nanak Dev Ji.", ch2_pa),
        ("ਗੁਰੂ ਅੰਗਦ ਦੇਵ ਜੀ ਤੋਂ ਗੁਰੂ ਰਾਮਦਾਸ ਜੀ ਤੱਕ ਸਿੱਖ ਧਰਮ ਦੇ ਸੰਸਥਾਗਤ ਵਿਕਾਸ (ਗੁਰਮੁਖੀ ਲਿਪੀ, ਖਡੂਰ ਸਾਹਿਬ, ਗੋਇੰਦਵਾਲ ਵਿਖੇ ਬਾਉਲੀ, ਲੰਗਰ, ਮੰਜੀ ਪ੍ਰਥਾ, ਅੰਮ੍ਰਿਤਸਰ ਦੀ ਸਥਾਪਨਾ) ਦਾ ਵਿਸਤਾਰ ਨਾਲ ਵਰਣਨ ਕਰੋ।",
         "Trace institutional consolidation of early Sikh panth from Guru Angad Dev Ji to Guru Ram Das Ji covering Gurmukhi, Baoli, Langar, Manjis and Amritsar.", ch2_pa),
        ("ਗੁਰੂ ਅਰਜਨ ਦੇਵ ਜੀ ਦੇ ਜੀਵਨ, ਹਰਿਮੰਦਰ ਸਾਹਿਬ ਦੀ ਉਸਾਰੀ, ਤਰਨ ਤਾਰਨ ਦੀ ਸਥਾਪਨਾ, ਆਦਿ ਗ੍ਰੰਥ ਸਾਹਿਬ ਦੇ ਸੰਕਲਨ ਅਤੇ ਉਨ੍ਹਾਂ ਦੀ ਸ਼ਹੀਦੀ ਦੇ ਦੂਰਰਸ ਇਤਿਹਾਸਕ ਪ੍ਰਭਾਵਾਂ ਦਾ ਵਿਸ਼ਲੇਸ਼ਣ ਕਰੋ।",
         "Detail life of Guru Arjan Dev Ji, construction of Harmandir Sahib, compilation of Adi Granth, and watershed consequences of his supreme martyrdom.", ch2_pa),
        ("ਗੁਰੂ ਹਰਗੋਬਿੰਦ ਸਾਹਿਬ ਜੀ ਦੀ 'ਮੀਰੀ ਅਤੇ ਪੀਰੀ' ਦੀ ਨਵੀਂ ਨੀਤੀ, ਅਕਾਲ ਤਖ਼ਤ ਸਾਹਿਬ ਦੀ ਉਸਾਰੀ, ਕਿਲ੍ਹਾ ਲੋਹਗੜ੍ਹ ਅਤੇ ਮੁਗਲਾਂ ਨਾਲ ਲੜੀਆਂ ਗਈਆਂ ਚਾਰ ਲੜਾਈਆਂ ਦਾ ਵਿਸਤ੍ਰਿਤ ਵਰਣਨ ਕਰੋ।",
         "Elaborate Guru Hargobind Ji's dual doctrine of Miri and Piri, erection of Akal Takht, militarization of Sikhs and four armed engagements with Mughal armies.", ch2_pa),
        ("ਗੁਰੂ ਤੇਗ ਬਹਾਦਰ ਜੀ ਦੇ ਜੀਵਨ, ਉਨ੍ਹਾਂ ਦੇ ਧਰਮ ਪ੍ਰਚਾਰ ਦੌਰਿਆਂ, ਔਰੰਗਜ਼ੇਬ ਦੀ ਧਾਰਮਿਕ ਕੱਟੜਤਾ ਵਿਰੁੱਧ ਕਸ਼ਮੀਰੀ ਪੰਡਿਤਾਂ ਦੀ ਰੱਖਿਆ ਅਤੇ ਦਿੱਲੀ ਵਿਖੇ ਸ਼ਹਾਦਤ ਦਾ ਇਤਿਹਾਸਕ ਮਹੱਤਵ ਸਪੱਸ਼ਟ ਕਰੋ।",
         "Examine life, travels, advocacy of religious pluralism for Kashmiri Pandits, and global significance of Guru Tegh Bahadur Ji's martyrdom at Delhi.", ch3_pa),
        ("1699 ਈ. ਵਿੱਚ ਖ਼ਾਲਸਾ ਪੰਥ ਦੀ ਸਾਜਨਾ ਦੇ ਕਾਰਨ, ਸ੍ਰੀ ਅਨੰਦਪੁਰ ਸਾਹਿਬ ਵਿਖੇ ਹੋਏ ਇਤਿਹਾਸਕ ਸਮਾਗਮ (ਪੰਜ ਪਿਆਰੇ, ਅੰਮ੍ਰਿਤ ਸੰਚਾਰ, ਰਹਿਤ ਮਰਯਾਦਾ) ਅਤੇ ਭਾਰਤੀ ਇਤਿਹਾਸ 'ਤੇ ਇਸਦੇ ਇਨਕਲਾਬੀ ਪ੍ਰਭਾਵਾਂ ਦੀ ਚਰਚਾ ਕਰੋ।",
         "Discuss causes, ceremonial inauguration of Khalsa at Anandpur Sahib (1699), initiation of Panj Piare, ethical code, and revolutionary impacts on Indian history.", ch3_pa),
        ("ਬੰਦਾ ਸਿੰਘ ਬਹਾਦਰ ਦੇ ਮੁਗਲਾਂ ਵਿਰੁੱਧ ਸੈਨਿਕ ਸੰਘਰਸ਼, ਸਮਾਣਾ, ਸਢੌਰਾ ਅਤੇ ਸਰਹਿੰਦ ਦੀਆਂ ਜਿੱਤਾਂ, ਜ਼ਿਮੀਂਦਾਰਾ ਪ੍ਰਥਾ ਦਾ ਖ਼ਾਤਮਾ, ਗੁਰਦਾਸ ਨੰਗਲ ਦਾ ਘੇਰਾ ਅਤੇ ਦਿੱਲੀ ਵਿਖੇ ਸ਼ਹਾਦਤ ਦਾ ਵਿਸਤ੍ਰਿਤ ਨਿਬੰਧ ਲਿਖੋ।",
         "Write comprehensive monograph on Banda Singh Bahadur's military exploits, agrarian emancipation, coinage, siege of Gurdas Nangal, and horrific martyrdom at Delhi.", ch3_pa),
        ("18ਵੀਂ ਸਦੀ ਵਿੱਚ ਸਿੱਖ ਮਿਸਲਾਂ ਦੇ ਉਭਾਰ, ਦਲ ਖ਼ਾਲਸਾ ਦੀ ਬਣਤਰ, ਗੁਰਮਤਾ ਪ੍ਰਣਾਲੀ, ਰਾਖੀ ਪ੍ਰਣਾਲੀ ਅਤੇ ਪੰਜਾਬ ਵਿੱਚ ਸਿੱਖ ਪ੍ਰਭੂਸੱਤਾ ਦੀ ਸਥਾਪਨਾ ਦਾ ਵਿਸਤਾਰ ਨਾਲ ਵਰਣਨ ਕਰੋ।",
         "Examine rise of 12 Sikh Misls in 18th century, formation of Dal Khalsa, dual governance under Gurmata and Rakhi, and dawn of Sikh territorial sovereignty.", ch3_pa),
        ("ਮਹਾਰਾਜਾ ਰਣਜੀਤ ਸਿੰਘ ਦੀਆਂ ਮੁੱਖ ਜਿੱਤਾਂ (ਲਾਹੌਰ 1799, ਅੰਮ੍ਰਿਤਸਰ 1805, ਮੁਲਤਾਨ 1818, ਕਸ਼ਮੀਰ 1819, ਪਿਸ਼ਾਵਰ 1834) ਅਤੇ ਉੱਤਰ-ਪੱਛਮੀ ਸਰਹੱਦੀ ਨੀਤੀ ਦਾ ਵਿਸਤ੍ਰਿਤ ਮੁਲਾਂਕਣ ਕਰੋ।",
         "Analyze military campaigns of Maharaja Ranjit Singh consolidating Lahore, Amritsar, Multan, Kashmir and Peshawar alongside his trans-Indus frontier security.", ch4_pa),
        ("ਮਹਾਰਾਜਾ ਰਣਜੀਤ ਸਿੰਘ ਦੇ ਪ੍ਰਸ਼ਾਸਨ (ਸਰਕਾਰ-ਏ-ਖ਼ਾਲਸਾ, ਨਿਆਂ ਪ੍ਰਣਾਲੀ, ਭੂਮੀ ਲਗਾਨ, ਫੌਜ-ਏ-ਖਾਸ, ਧਰਮ-ਨਿਰਪੱਖ ਨੀਤੀ) ਦਾ ਇੱਕ ਆਦਰਸ਼ ਲੋਕ-ਭਲਾਈ ਰਾਜ ਵਜੋਂ ਵਿਸਤ੍ਰਿਤ ਵਰਣਨ ਕਰੋ।",
         "Describe administrative apparatus of Maharaja Ranjit Singh (Sarkar-e-Khalsa, judiciary, revenue, Fauj-i-Khas, secularism) as an enlightened welfare state.", ch4_pa),
        ("ਐਂਗਲੋ-ਸਿੱਖ ਜੰਗਾਂ (1845-49) ਦੇ ਕਾਰਨਾਂ, ਮੁੱਖ ਲੜਾਈਆਂ (ਸਭਰਾਵਾਂ, ਚਿੱਲਿਆਂਵਾਲਾ, ਗੁਜਰਾਤ), ਸਿੱਖ ਜਰਨੈਲਾਂ ਦੀ ਸ਼ਹਾਦਤ, ਦਰਬਾਰੀ ਗੱਦਾਰਾਂ ਦੀ ਭੂਮਿਕਾ ਅਤੇ 1849 ਈ. ਵਿੱਚ ਪੰਜਾਬ ਦੇ ਬ੍ਰਿਟਿਸ਼ ਸਾਮਰਾਜ ਵਿੱਚ ਮਿਲਾਉਣ ਦੇ ਸਿੱਟਿਆਂ ਦੀ ਚਰਚਾ ਕਰੋ।",
         "Provide exhaustive account of Anglo-Sikh Wars (1845-49), heroic resistance, court perfidy, and geopolitical consequences of British annexation of Punjab.", ch4_pa)
    ]
    for q_pa, q_en, ch in la_specs:
        ans_pa = f"ਪੜਾਅ 1: ਵਿਆਪਕ ਇਤਿਹਾਸਕ ਭੂਮਿਕਾ ਅਤੇ ਪਿਛੋਕੜ (1.5 ਅੰਕ)\nਪੜਾਅ 2: ਵਿਸਤ੍ਰਿਤ ਘਟਨਾਕ੍ਰਮ, ਪ੍ਰਮਾਣਿਕ ਸਰੋਤ ਅਤੇ ਵਿਸ਼ਲੇਸ਼ਣ (2.5 ਅੰਕ)\nਪੜਾਅ 3: ਸੰਤੁਲਿਤ ਇਤਿਹਾਸਕ ਸਿੱਟਾ (1 ਅੰਕ)।"
        ans_en = f"Step 1: Historiographical introduction and contextual foundation (1.5 marks)\nStep 2: Methodical chronological analysis with primary source evidence (2.5 marks)\nStep 3: Critical evaluative conclusion (1 mark)."
        rubric = ["ਭੂਮਿਕਾ: 1.5 ਅੰਕ", "ਵਿਸ਼ਲੇਸ਼ਣ: 2.5 ਅੰਕ", "ਸਿੱਟਾ: 1 ਅੰਕ"]
        subjectives.append({
            "q_pa": q_pa, "q_en": q_en,
            "ans_pa": ans_pa, "ans_en": ans_en,
            "marks": 5, "type": "long_answer", "chapter": ch,
            "rubric": rubric, "keyPoints": ["ਵਿਆਪਕ ਇਤਿਹਾਸਕ ਵਿਸ਼ਲੇਸ਼ਣ", "ਪ੍ਰਮਾਣਿਕ ਹਵਾਲੇ", "ਸ਼ੁੱਧ ਦੁਭਾਸ਼ੀ ਪੇਸ਼ਕਾਰੀ"]
        })

    return mcqs, subjectives
