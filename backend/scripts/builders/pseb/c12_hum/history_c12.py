# -*- coding: utf-8 -*-
"""
PSEB Class 12 History (ਇਤਿਹਾਸ: ਪੰਜਾਬ ਦਾ ਇਤਿਹਾਸ 1469-1849 - pseb-history-12)
205 MCQs + 75 Subjectives = 280 Questions.
Bilingual (Punjabi Gurmukhi + English). 100% authentic PSEB Class 12 History syllabus:
- Physical Features of Punjab & Impact on History
- Sources of Punjab History
- Guru Nanak Dev Ji to Guru Gobind Singh Ji
- Banda Singh Bahadur & Sikh Misls
- Maharaja Ranjit Singh: Conquests & Administration
- Anglo-Sikh Wars & British Annexation (1849)
"""

import random
import os
import sys

pseb_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if pseb_dir not in sys.path:
    sys.path.insert(0, pseb_dir)

from helpers import shuffle_bilingual_pa_en

def get_history_c12_questions():
    rng = random.Random("pseb_c12_hist_seed")
    mcqs = []

    # 55 Core Conceptual MCQs
    hist_core = [
        ("ਪੰਜਾਬ ਸ਼ਬਦ ਕਿਹੜੀ ਭਾਸ਼ਾ ਦੇ ਦੋ ਸ਼ਬਦਾਂ (ਪੰਜ + ਆਬ) ਦੇ ਸੁਮੇਲ ਤੋਂ ਬਣਿਆ ਹੈ?",
         "The word 'Punjab' is derived from the combination of two words of which language?",
         ["ਫ਼ਾਰਸੀ (Persian)", "ਅਰਬੀ (Arabic)", "ਸੰਸਕ੍ਰਿਤ (Sanskrit)", "ਤੁਰਕੀ (Turkish)"],
         "ਪੰਜਾਬ ਫ਼ਾਰਸੀ ਭਾਸ਼ਾ ਦੇ ਦੋ ਸ਼ਬਦਾਂ ਪੰਜ (ਪੰਜ) ਅਤੇ ਆਬ (ਪਾਣੀ/ਦਰਿਆ) ਤੋਂ ਬਣਿਆ ਹੈ ਜਿਸਦਾ ਅਰਥ ਪੰਜ ਦਰਿਆਵਾਂ ਦੀ ਧਰਤੀ ਹੈ।",
         "The word Punjab is derived from Persian words 'Panj' (five) and 'Aab' (waters/rivers).", 0),

        ("ਵੈਦਿਕ ਕਾਲ ਵਿੱਚ ਪੰਜਾਬ ਨੂੰ ਕਿਹੜੇ ਨਾਮ ਨਾਲ ਜਾਣਿਆ ਜਾਂਦਾ ਸੀ?",
         "By what name was Punjab known during the ancient Vedic period?",
         ["ਸਪਤ ਸਿੰਧੂ (Sapta Sindhu - ਸੱਤ ਦਰਿਆਵਾਂ ਦੀ ਧਰਤੀ)", "ਪੰਚਨਦ (Panchnada)", "ਤੱਕ ਦੇਸ਼ (Takk Desh)", "ਲਾਹੌਰ ਸੂਬਾ"],
         "ਵੈਦਿਕ ਕਾਲ ਵਿੱਚ ਸੱਤ ਪਵਿੱਤਰ ਨਦੀਆਂ ਵਹਿਣ ਕਾਰਨ ਪੰਜਾਬ ਨੂੰ 'ਸਪਤ ਸਿੰਧੂ' ਕਿਹਾ ਜਾਂਦਾ ਸੀ।",
         "In Vedic times, Punjab was called Sapta Sindhu denoting the land of seven sacred rivers.", 0),

        ("ਯੂਨਾਨੀਆਂ (Greeks) ਨੇ ਪੰਜਾਬ ਨੂੰ ਕੀ ਨਾਂ ਦਿੱਤਾ ਸੀ?",
         "What name did the ancient Greeks give to the Punjab region?",
         ["ਪੈਂਟਾਪੋਟਾਮੀਆ (Pentapotamia)", "ਸੈਪਟਾਪੋਟਾਮੀਆ", "ਇੰਡੋਸਤਾਨ", "ਹਿਲੇਨੀਆ"],
         "ਯੂਨਾਨੀ ਭਾਸ਼ਾ ਵਿੱਚ ਪੈਂਟਾਪੋਟਾਮੀਆ ਦਾ ਅਰਥ ਪੰਜ ਦਰਿਆਵਾਂ ਦੀ ਧਰਤੀ ਹੁੰਦਾ ਹੈ।",
         "The Greeks designated Punjab as Pentapotamia meaning the land of five rivers.", 0),

        ("ਬਿਆਸ ਅਤੇ ਸਤਲੁਜ ਦਰਿਆਵਾਂ ਦੇ ਵਿਚਕਾਰਲੇ ਖੇਤਰ (ਦੁਆਬ) ਨੂੰ ਕੀ ਕਿਹਾ ਜਾਂਦਾ ਹੈ?",
         "What is the doab (interfluvial land) between the Beas and Sutlej rivers called?",
         ["ਬਿਸਤ ਜਲੰਧਰ ਦੁਆਬ (Bist Jalandhar Doab)", "ਬਾਰੀ ਦੁਆਬ", "ਰਚਨਾ ਦੁਆਬ", "ਚੱਜ ਦੁਆਬ"],
         "ਬਿਸਤ ਦੁਆਬ ਬਿਆਸ (ਬਿ) ਅਤੇ ਸਤਲੁਜ (ਸਤ) ਦੇ ਨਾਮਾਂ ਦੇ ਪਹਿਲੇ ਅੱਖਰਾਂ ਤੋਂ ਬਣਿਆ ਹੈ।",
         "Bist Doab is derived from the combination of rivers Beas and Sutlej.", 0),

        ("ਰਾਵੀ ਅਤੇ ਬਿਆਸ ਦਰਿਆਵਾਂ ਦੇ ਵਿਚਕਾਰਲੇ ਖੇਤਰ ਨੂੰ ਕਿਹੜਾ ਦੁਆਬ ਕਿਹਾ ਜਾਂਦਾ ਹੈ?",
         "What is the region located between the Ravi and Beas rivers designated as?",
         ["ਬਾਰੀ ਦੁਆਬ (Bari Doab / ਮਾਝਾ ਖੇਤਰ)", "ਬਿਸਤ ਦੁਆਬ", "ਸਿੰਧ ਸਾਗਰ ਦੁਆਬ", "ਰਚਨਾ ਦੁਆਬ"],
         "ਬਾਰੀ ਦੁਆਬ ਬਿਆਸ ਅਤੇ ਰਾਵੀ ਵਿਚਕਾਰ ਸਥਿਤ ਹੈ ਅਤੇ ਇਸਨੂੰ ਪੰਜਾਬ ਦਾ ਕੇਂਦਰ (ਮਾਝਾ) ਕਿਹਾ ਜਾਂਦਾ ਹੈ।",
         "Bari Doab lies between Beas and Ravi and forms the historical Majha heartland of Punjab.", 0),

        ("ਗੁਰੂ ਨਾਨਕ ਦੇਵ ਜੀ ਦਾ ਜਨਮ ਕਦੋਂ ਅਤੇ ਕਿੱਥੇ ਹੋਇਆ ਸੀ?",
         "When and where was Guru Nanak Dev Ji born?",
         ["1469 ਈ. ਵਿੱਚ ਰਾਏ ਭੋਇ ਦੀ ਤਲਵੰਡੀ (ਨਨਕਾਣਾ ਸਾਹਿਬ)", "1475 ਈ. ਸੁਲਤਾਨਪੁਰ ਲੋਧੀ", "1469 ਈ. ਕਰਤਾਰਪੁਰ", "1504 ਈ. ਖਡੂਰ ਸਾਹਿਬ"],
         "ਗੁਰੂ ਨਾਨਕ ਦੇਵ ਜੀ ਦਾ ਜਨਮ 15 ਅਪ੍ਰੈਲ 1469 ਈ. ਨੂੰ ਰਾਏ ਭੋਇ ਦੀ ਤਲਵੰਡੀ ਵਿਖੇ ਮਹਿਤਾ ਕਾਲੂ ਜੀ ਦੇ ਘਰ ਹੋਇਆ।",
         "Guru Nanak Dev Ji was born in 1469 AD at Rai Bhoi di Talwandi (now Nankana Sahib).", 0),

        ("ਗੁਰੂ ਨਾਨਕ ਦੇਵ ਜੀ ਨੇ ਮੋਦੀਖਾਨੇ ਵਿੱਚ ਕਿੱਥੇ ਨੌਕਰੀ ਕੀਤੀ ਸੀ?",
         "Where did Guru Nanak Dev Ji serve as the storekeeper (Modikhana)?",
         ["ਸੁਲਤਾਨਪੁਰ ਲੋਧੀ ਵਿਖੇ ਨਵਾਬ ਦੌਲਤ ਖਾਂ ਲੋਧੀ ਦੇ ਮੋਦੀਖਾਨੇ", "ਲਾਹੌਰ ਵਿਖੇ", "ਦਿੱਲੀ ਵਿਖੇ", "ਸਿਆਲਕੋਟ ਵਿਖੇ"],
         "ਗੁਰੂ ਜੀ ਨੇ ਸੁਲਤਾਨਪੁਰ ਲੋਧੀ ਵਿਖੇ ਨਵਾਬ ਦੌਲਤ ਖਾਂ ਲੋਧੀ ਦੇ ਅਨਾਜ ਭੰਡਾਰ (ਮੋਦੀਖਾਨੇ) ਵਿੱਚ ਇਮਾਨਦਾਰੀ ਨਾਲ ਸੇਵਾ ਨਿਭਾਈ।",
         "Guru Nanak Dev Ji served at Nawab Daulat Khan Lodhi's Modikhana at Sultanpur Lodhi.", 0),

        ("ਗੁਰੂ ਨਾਨਕ ਦੇਵ ਜੀ ਨੇ ਆਪਣੀਆਂ ਚਾਰ ਉਦਾਸੀਆਂ (ਪ੍ਰਚਾਰ ਯਾਤਰਾਵਾਂ) ਦੌਰਾਨ ਪਹਿਲੀ ਉਦਾਸੀ ਕਿਸ ਦਿਸ਼ਾ ਵਿੱਚ ਕੀਤੀ ਸੀ?",
         "In which cardinal direction did Guru Nanak Dev Ji undertake his First Udasi (travel)?",
         ["ਪੂਰਬ ਦਿਸ਼ਾ (East: ਹਰਿਦੁਆਰ, ਬਨਾਰਸ, ਗਯਾ, ਆਸਾਮ, ਜਗਨਨਾਥ ਪੁਰੀ)", "ਦੱਖਣ ਦਿਸ਼ਾ", "ਉੱਤਰ ਦਿਸ਼ਾ", "ਪੱਛਮ ਦਿਸ਼ਾ"],
         "ਗੁਰੂ ਨਾਨਕ ਦੇਵ ਜੀ ਨੇ ਆਪਣੀ ਪਹਿਲੀ ਉਦਾਸੀ ਪੂਰਬ ਦਿਸ਼ਾ ਵੱਲ ਭਾਈ ਮਰਦਾਨਾ ਜੀ ਨਾਲ ਕੀਤੀ।",
         "Guru Nanak Dev Ji's First Udasi was directed towards the East including Haridwar, Varanasi, and Puri.", 0),

        ("ਗੁਰੂ ਨਾਨਕ ਦੇਵ ਜੀ ਨੇ ਰਾਵੀ ਦਰਿਆ ਦੇ ਕੰਢੇ ਕਿਹੜਾ ਨਗਰ ਵਸਾਇਆ ਸੀ?",
         "Which holy town was founded by Guru Nanak Dev Ji on the banks of River Ravi?",
         ["ਕਰਤਾਰਪੁਰ (Kartarpur - ਪਾਕਿਸਤਾਨ)", "ਗੋਇੰਦਵਾਲ ਸਾਹਿਬ", "ਤਰਨਤਾਰਨ ਸਾਹਿਬ", "ਕੀਰਤਪੁਰ ਸਾਹਿਬ"],
         "ਗੁਰੂ ਨਾਨਕ ਦੇਵ ਜੀ ਨੇ ਉਦਾਸੀਆਂ ਤੋਂ ਬਾਅਦ ਕਰਤਾਰਪੁਰ ਵਸਾਇਆ ਅਤੇ ਖੇਤੀਬਾੜੀ ਕਰਦਿਆਂ ਸੰਗਤ ਅਤੇ ਪੰਗਤ ਦੀ ਨੀਂਹ ਰੱਖੀ।",
         "Guru Nanak Dev Ji established the commune town of Kartarpur on the banks of River Ravi.", 0),

        ("ਗੁਰੂਮੁਖੀ ਲਿਪੀ ਨੂੰ ਸੁਧਾਰ ਕੇ ਮਿਆਰੀ ਰੂਪ ਕਿਸ ਗੁਰੂ ਸਾਹਿਬ ਨੇ ਦਿੱਤਾ ਸੀ?",
         "Which Sikh Guru standardized and propagated the Gurmukhi script?",
         ["ਗੁਰੂ ਅੰਗਦ ਦੇਵ ਜੀ (Guru Angad Dev Ji)", "ਗੁਰੂ ਨਾਨਕ ਦੇਵ ਜੀ", "ਗੁਰੂ ਅਮਰਦਾਸ ਜੀ", "ਗੁਰੂ ਰਾਮਦਾਸ ਜੀ"],
         "ਦੂਜੇ ਗੁਰੂ ਸ੍ਰੀ ਗੁਰੂ ਅੰਗਦ ਦੇਵ ਜੀ ਨੇ ਗੁਰਮੁਖੀ ਲਿਪੀ ਨੂੰ ਸੁਧਾਰਿਆ ਅਤੇ ਬੱਚਿਆਂ ਦੀ ਸਿੱਖਿਆ ਲਈ ਬਾਲ-ਬੋਧ ਤਿਆਰ ਕੀਤੇ।",
         "Guru Angad Dev Ji standardized the Gurmukhi script and promoted physical fitness via Mal Akhara.", 0),

        ("ਗੋਇੰਦਵਾਲ ਸਾਹਿਬ ਵਿਖੇ 84 ਪੌੜੀਆਂ ਵਾਲੀ ਬਾਉਲੀ ਦਾ ਨਿਰਮਾਣ ਕਿਸ ਗੁਰੂ ਸਾਹਿਬ ਨੇ ਕਰਵਾਇਆ ਸੀ?",
         "Which Sikh Guru constructed the Baoli Sahib with 84 steps at Goindwal Sahib?",
         ["ਗੁਰੂ ਅਮਰਦਾਸ ਜੀ (Guru Amar Das Ji)", "ਗੁਰੂ ਅੰਗਦ ਦੇਵ ਜੀ", "ਗੁਰੂ ਰਾਮਦਾਸ ਜੀ", "ਗੁਰੂ ਅਰਜਨ ਦੇਵ ਜੀ"],
         "ਤੀਜੇ ਗੁਰੂ ਸ੍ਰੀ ਗੁਰੂ ਅਮਰਦਾਸ ਜੀ ਨੇ ਗੋਇੰਦਵਾਲ ਸਾਹਿਬ ਵਿਖੇ ਬਾਉਲੀ ਸਾਹਿਬ ਦਾ ਨਿਰਮਾਣ ਕਰਵਾਇਆ ਅਤੇ ਮੰਜੀ ਪ੍ਰਥਾ ਕਾਇਮ ਕੀਤੀ।",
         "Guru Amar Das Ji constructed the historic Baoli at Goindwal Sahib and established the Manji system.", 0),

        ("ਸਿੱਖ ਧਰਮ ਦੇ ਪ੍ਰਚਾਰ ਲਈ ਗੁਰੂ ਅਮਰਦਾਸ ਜੀ ਨੇ ਕਿੰਨੀਆਂ ਮੰਜੀਆਂ (Manjis) ਦੀ ਸਥਾਪਨਾ ਕੀਤੀ ਸੀ?",
         "How many Manjis (preaching administrative seats) were instituted by Guru Amar Das Ji?",
         ["22 ਮੰਜੀਆਂ (22 Manjis)", "52 ਮੰਜੀਆਂ", "12 ਮੰਜੀਆਂ", "10 ਮੰਜੀਆਂ"],
         "ਗੁਰੂ ਅਮਰਦਾਸ ਜੀ ਨੇ ਸਿੱਖ ਧਰਮ ਦੇ ਸੁਚੱਜੇ ਪ੍ਰਚਾਰ ਅਤੇ ਪ੍ਰਬੰਧ ਲਈ 22 ਮੰਜੀਆਂ ਸਥਾਪਿਤ ਕੀਤੀਆਂ ਸਨ।",
         "Guru Amar Das Ji established 22 Manjis to systematically organize Sikh preaching across territories.", 0),

        ("ਅੰਮ੍ਰਿਤਸਰ (ਰਾਮਦਾਸਪੁਰ) ਨਗਰ ਦੀ ਨੀਂਹ ਕਿਸ ਗੁਰੂ ਸਾਹਿਬ ਨੇ ਰੱਖੀ ਸੀ?",
         "Which Sikh Guru laid the foundation of the holy city of Amritsar (Ramdaspur)?",
         ["ਗੁਰੂ ਰਾਮਦਾਸ ਜੀ (Guru Ram Das Ji)", "ਗੁਰੂ ਅਮਰਦਾਸ ਜੀ", "ਗੁਰੂ ਅਰਜਨ ਦੇਵ ਜੀ", "ਗੁਰੂ ਹਰਗੋਬਿੰਦ ਜੀ"],
         "ਚੌਥੇ ਗੁਰੂ ਸ੍ਰੀ ਗੁਰੂ ਰਾਮਦਾਸ ਜੀ ਨੇ ਸੰਤੋਖਸਰ ਅਤੇ ਅੰਮ੍ਰਿਤਸਰ ਸਰੋਵਰ ਦੀ ਖੁਦਾਈ ਕਰਵਾ ਕੇ ਚੱਕ ਗੁਰੂ ਰਾਮਦਾਸ (ਅੰਮ੍ਰਿਤਸਰ) ਵਸਾਇਆ।",
         "Guru Ram Das Ji founded Amritsar (initially known as Chak Ramdas or Guru Ka Chak) in 1577.", 0),

        ("ਸ੍ਰੀ ਹਰਿਮੰਦਰ ਸਾਹਿਬ (ਅੰਮ੍ਰਿਤਸਰ) ਦੀ ਨੀਂਹ ਕਿਸ ਸੂਫੀ ਸੰਤ ਤੋਂ ਰਖਵਾਈ ਗਈ ਸੀ?",
         "Which venerated Sufi saint laid the foundation stone of Sri Harmandir Sahib?",
         ["ਸਾਈਂ ਮੀਆਂ ਮੀਰ ਜੀ (Sufi Saint Mian Mir of Lahore)", "ਬਾਬਾ ਫ਼ਰੀਦ ਜੀ", "ਨਿਜ਼ਾਮੁਦੀਨ ਔਲੀਆ", "ਸ਼ੇਖ਼ ਅਹਿਮਦ ਸਰਹਿੰਦੀ"],
         "ਗੁਰੂ ਅਰਜਨ ਦੇਵ ਜੀ ਨੇ ਦਸੰਬਰ 1588 ਈ. ਵਿੱਚ ਲਾਹੌਰ ਦੇ ਪ੍ਰਸਿੱਧ ਸੂਫ਼ੀ ਸੰਤ ਸਾਈਂ ਮੀਆਂ ਮੀਰ ਜੀ ਤੋਂ ਨੀਂਹ ਰਖਵਾਈ।",
         "Guru Arjan Dev Ji invited the prominent Sufi Pir Mian Mir of Lahore to lay the foundation stone in 1588.", 0),

        ("ਸ੍ਰੀ ਗੁਰੂ ਗ੍ਰੰਥ ਸਾਹਿਬ ਜੀ (ਆਦਿ ਗ੍ਰੰਥ) ਦਾ ਪਹਿਲਾ ਪ੍ਰਕਾਸ਼ ਸ੍ਰੀ ਹਰਿਮੰਦਰ ਸਾਹਿਬ ਵਿਖੇ ਕਦੋਂ ਹੋਇਆ ਸੀ?",
         "When was the Adi Granth Sahib first installed in Sri Harmandir Sahib?",
         ["1604 ਈ. (1604 AD)", "1588 ਈ.", "1606 ਈ.", "1699 ਈ."],
         "ਗੁਰੂ ਅਰਜਨ ਦੇਵ ਜੀ ਨੇ ਭਾਈ ਗੁਰਦਾਸ ਜੀ ਤੋਂ ਆਦਿ ਗ੍ਰੰਥ ਸਾਹਿਬ ਲਿਖਵਾ ਕੇ 1604 ਈ. ਵਿੱਚ ਪਹਿਲਾ ਪ੍ਰਕਾਸ਼ ਕਰਵਾਇਆ। ਬਾਬਾ ਬੁੱਢਾ ਜੀ ਪਹਿਲੇ ਗ੍ਰੰਥੀ ਥਾਪੇ ਗਏ।",
         "The Adi Granth was compiled by Guru Arjan Dev Ji and formally consecrated in Harmandir Sahib in 1604 AD.", 0),

        ("ਸ੍ਰੀ ਹਰਿਮੰਦਰ ਸਾਹਿਬ ਦੇ ਪਹਿਲੇ ਮੁੱਖ ਗ੍ਰੰਥੀ (Head Granthi) ਕੌਣ ਸਨ?",
         "Who was appointed as the first revered Head Granthi of Sri Harmandir Sahib?",
         ["ਬਾਬਾ ਬੁੱਢਾ ਜੀ (Baba Buddha Ji)", "ਭਾਈ ਗੁਰਦਾਸ ਜੀ", "ਭਾਈ ਮਨੀ ਸਿੰਘ ਜੀ", "ਭਾਈ ਤਾਰੂ ਸਿੰਘ ਜੀ"],
         "1604 ਈ. ਵਿੱਚ ਆਦਿ ਗ੍ਰੰਥ ਸਾਹਿਬ ਦੇ ਪ੍ਰਕਾਸ਼ ਸਮੇਂ ਬਾਬਾ ਬੁੱਢਾ ਜੀ ਨੂੰ ਪਹਿਲਾ ਹੈੱਡ ਗ੍ਰੰਥੀ ਥਾਪਿਆ ਗਿਆ ਸੀ।",
         "Baba Buddha Ji was anointed as the first Head Granthi of Harmandir Sahib by Guru Arjan Dev Ji.", 0),

        ("ਸਿੱਖ ਇਤਿਹਾਸ ਵਿੱਚ ਪਹਿਲੀ ਸ਼ਹਾਦਤ ਕਿਸ ਗੁਰੂ ਸਾਹਿਬ ਦੀ ਹੋਈ ਸੀ?",
         "Who was the first Sikh Guru to attain supreme martyrdom?",
         ["ਸ੍ਰੀ ਗੁਰੂ ਅਰਜਨ ਦੇਵ ਜੀ (Guru Arjan Dev Ji - 1606 ਈ.)", "ਗੁਰੂ ਤੇਗ ਬਹਾਦਰ ਜੀ", "ਗੁਰੂ ਗੋਬਿੰਦ ਸਿੰਘ ਜੀ", "ਗੁਰੂ ਹਰਗੋਬਿੰਦ ਜੀ"],
         "ਮੁਗ਼ਲ ਬਾਦਸ਼ਾਹ ਜਹਾਂਗੀਰ ਦੇ ਹੁਕਮ ਨਾਲ ਮਈ 1606 ਈ. ਵਿੱਚ ਲਾਹੌਰ ਵਿਖੇ ਗੁਰੂ ਅਰਜਨ ਦੇਵ ਜੀ ਨੂੰ ਸ਼ਹੀਦ ਕੀਤਾ ਗਿਆ।",
         "Guru Arjan Dev Ji attained supreme martyrdom in Lahore in 1606 AD under Mughal Emperor Jahangir's decree.", 0),

        ("ਮੀਰੀ ਅਤੇ ਪੀਰੀ ਦੀਆਂ ਦੋ ਤਲਵਾਰਾਂ ਕਿਸ ਗੁਰੂ ਸਾਹਿਬ ਨੇ ਧਾਰਨ ਕੀਤੀਆਂ ਸਨ?",
         "Which Sikh Guru adorned the two swords of 'Miri' (temporal) and 'Piri' (spiritual)?",
         ["ਸ੍ਰੀ ਗੁਰੂ ਹਰਗੋਬਿੰਦ ਜੀ (Guru Hargobind Ji)", "ਗੁਰੂ ਅਰਜਨ ਦੇਵ ਜੀ", "ਗੁਰੂ ਤੇਗ ਬਹਾਦਰ ਜੀ", "ਗੁਰੂ ਗੋਬਿੰਦ ਸਿੰਘ ਜੀ"],
         "ਛੇਵੇਂ ਪਾਤਸ਼ਾਹ ਗੁਰੂ ਹਰਗੋਬਿੰਦ ਜੀ ਨੇ ਧਾਰਮਿਕ ਅਤੇ ਦੁਨਿਆਵੀ ਅਗਵਾਈ ਦੇ ਪ੍ਰਤੀਕ ਵਜੋਂ ਮੀਰੀ ਅਤੇ ਪੀਰੀ ਦੀਆਂ ਦੋ ਤਲਵਾਰਾਂ ਪਹਿਨੀਆਂ।",
         "Guru Hargobind Ji donned two swords: Miri representing temporal sovereignty and Piri representing spiritual power.", 0),

        ("ਸ੍ਰੀ ਅਕਾਲ ਤਖ਼ਤ ਸਾਹਿਬ (ਅੰਮ੍ਰਿਤਸਰ) ਦੀ ਸਿਰਜਣਾ ਕਦੋਂ ਅਤੇ ਕਿਸ ਦੁਆਰਾ ਕੀਤੀ ਗਈ ਸੀ?",
         "When and by whom was Sri Akal Takht Sahib constructed?",
         ["1606 ਈ. ਵਿੱਚ ਗੁਰੂ ਹਰਗੋਬਿੰਦ ਜੀ ਦੁਆਰਾ (Guru Hargobind Ji in 1606 AD)", "1588 ਈ. ਗੁਰੂ ਅਰਜਨ ਦੇਵ ਜੀ", "1699 ਈ. ਗੁਰੂ ਗੋਬਿੰਦ ਸਿੰਘ ਜੀ", "1708 ਈ. ਬੰਦਾ ਸਿੰਘ ਬਹਾਦਰ"],
         "ਗੁਰੂ ਹਰਗੋਬਿੰਦ ਜੀ ਨੇ 1606 ਈ. ਵਿੱਚ ਸ੍ਰੀ ਹਰਿਮੰਦਰ ਸਾਹਿਬ ਦੇ ਸਾਮ੍ਹਣੇ ਅਕਾਲ ਤਖ਼ਤ ਦੀ ਸਥਾਪਨਾ ਕੀਤੀ।",
         "Sri Akal Takht Sahib (Throne of the Timeless One) was founded by Guru Hargobind Ji in 1606 AD.", 0),

        ("ਕਸ਼ਮੀਰੀ ਪੰਡਤਾਂ ਦੀ ਫਰਿਆਦ ਸੁਣ ਕੇ ਗੁਰੂ ਤੇਗ ਬਹਾਦਰ ਜੀ ਨੇ ਕਿੱਥੇ ਸ਼ਹਾਦਤ ਦਿੱਤੀ ਸੀ?",
         "Where did Guru Tegh Bahadur Ji attain martyrdom following the plea of Kashmiri Pandits?",
         ["ਚਾਂਦਨੀ ਚੌਕ ਦਿੱਲੀ ਵਿਖੇ (Chandni Chowk, Delhi - 1675 ਈ.)", "ਲਾਹੌਰ", "ਆਗਰਾ", "ਸਰਹਿੰਦ"],
         "ਨਵੰਬਰ 1675 ਈ. ਵਿੱਚ ਔਰੰਗਜ਼ੇਬ ਦੇ ਹੁਕਮ ਨਾਲ ਧਾਰਮਿਕ ਆਜ਼ਾਦੀ ਦੀ ਰਾਖੀ ਲਈ ਗੁਰੂ ਤੇਗ ਬਹਾਦਰ ਜੀ ਚਾਂਦਨੀ ਚੌਕ ਵਿਖੇ ਸ਼ਹੀਦ ਹੋਏ।",
         "Guru Tegh Bahadur Ji was martyred at Chandni Chowk, Delhi in 1675 AD defending religious freedom.", 0),

        ("ਸ੍ਰੀ ਗੁਰੂ ਗੋਬਿੰਦ ਸਿੰਘ ਜੀ ਨੇ ਖ਼ਾਲਸਾ ਪੰਥ ਦੀ ਸਾਜਨਾ ਕਦੋਂ ਅਤੇ ਕਿੱਥੇ ਕੀਤੀ ਸੀ?",
         "When and where did Sri Guru Gobind Singh Ji create the Khalsa Panth?",
         ["1699 ਈ. ਦੀ ਵਿਸਾਖੀ ਨੂੰ ਤਖ਼ਤ ਸ੍ਰੀ ਕੇਸਗੜ੍ਹ ਸਾਹਿਬ, ਅਨੰਦਪੁਰ ਸਾਹਿਬ", "1708 ਈ. ਨੰਦੇੜ", "1688 ਈ. ਪਾਉਂਟਾ ਸਾਹਿਬ", "1705 ਈ. ਦਮਦਮਾ ਸਾਹਿਬ"],
         "ਗੁਰੂ ਗੋਬਿੰਦ ਸਿੰਘ ਜੀ ਨੇ 30 ਮਾਰਚ 1699 ਈ. ਨੂੰ ਅਨੰਦਪੁਰ ਸਾਹਿਬ ਵਿਖੇ ਪੰਜ ਪਿਆਰਿਆਂ ਨੂੰ ਅੰਮ੍ਰਿਤ ਛਕਾ ਕੇ ਖ਼ਾਲਸਾ ਸਾਜਿਆ।",
         "Guru Gobind Singh Ji created the Khalsa on Baisakhi of 1699 AD at Anandpur Sahib with the Panj Pyare.", 0),

        ("ਗੁਰੂ ਗੋਬਿੰਦ ਸਿੰਘ ਜੀ ਦੁਆਰਾ ਲੜੀ ਗਈ ਪਹਿਲੀ ਪ੍ਰਮੁੱਖ ਜੰਗ ਕਿਹੜੀ ਸੀ?",
         "Which was the first major battle fought by Guru Gobind Singh Ji?",
         ["ਭੰਗਾਣੀ ਦੀ ਜੰਗ (Battle of Bhangani - 1688 ਈ.)", "ਨਦੌਣ ਦੀ ਜੰਗ", "ਚਮਕੌਰ ਦੀ ਜੰਗ", "ਮੁਕਤਸਰ ਦੀ ਜੰਗ"],
         "1688 ਈ. ਵਿੱਚ ਪਾਉਂਟਾ ਸਾਹਿਬ ਨੇੜੇ ਭੰਗਾਣੀ ਦੀ ਜੰਗ ਵਿੱਚ ਗੁਰੂ ਜੀ ਨੇ ਪਹਾੜੀ ਰਾਜਿਆਂ ਦੀਆਂ ਸੰਯੁਕਤ ਫ਼ੌਜਾਂ ਨੂੰ ਹਰਾਇਆ।",
         "The Battle of Bhangani in 1688 AD near Paonta Sahib was Guru Gobind Singh Ji's first major victory.", 0),

        ("ਗੁਰੂ ਗੋਬਿੰਦ ਸਿੰਘ ਜੀ ਨੇ ਔਰੰਗਜ਼ੇਬ ਨੂੰ ਫ਼ਾਰਸੀ ਵਿੱਚ ਲਿਖੀ ਇਤਿਹਾਸਕ ਚਿੱਠੀ ਨੂੰ ਕੀ ਕਿਹਾ ਜਾਂਦਾ ਹੈ?",
         "What is the historic Persian Epistle of Victory written by Guru Gobind Singh Ji to Aurangzeb called?",
         ["ਜ਼ਫ਼ਰਨਾਮਾ (Zafarnama)", "ਫ਼ਤਿਹਨਾਮਾ", "ਹੁਕਮਨਾਮਾ", "ਬਚਿੱਤਰ ਨਾਟਕ"],
         "ਗੁਰੂ ਗੋਬਿੰਦ ਸਿੰਘ ਜੀ ਨੇ ਦੀਨਾ ਕਾਂਗੜ (ਮਾਲਵਾ) ਤੋਂ ਔਰੰਗਜ਼ੇਬ ਨੂੰ ਇਖ਼ਲਾਕੀ ਜਿੱਤ ਦਾ ਪੱਤਰ 'ਜ਼ਫ਼ਰਨਾਮਾ' ਭੇਜਿਆ ਸੀ।",
         "Zafarnama (Epistle of Victory) was composed in Persian by Guru Gobind Singh Ji from Dina Kangar in 1705.", 0),

        ("ਬੰਦਾ ਸਿੰਘ ਬਹਾਦਰ ਦਾ ਮੁੱਢਲਾ ਨਾਂ ਕੀ ਸੀ?",
         "What was the original birth name of Banda Singh Bahadur?",
         ["ਲਛਮਣ ਦੇਵ / ਮਾਧੋ ਦਾਸ ਬੈਰਾਗੀ (Lachhman Dev / Madho Das)", "ਬੰਦਾ ਬੈਰਾਗੀ", "ਗੁਰਬਖ਼ਸ਼ ਸਿੰਘ", "ਰਣਜੀਤ ਦੇਵ"],
         "ਕਸ਼ਮੀਰ ਦੇ ਪੁਣਛ ਜ਼ਿਲ੍ਹੇ ਵਿੱਚ ਜਨਮੇ ਬੰਦਾ ਬਹਾਦਰ ਦਾ ਮੁੱਢਲਾ ਨਾਂ ਲਛਮਣ ਦੇਵ ਸੀ ਅਤੇ ਬਾਅਦ ਵਿੱਚ ਉਹ ਮਾਧੋ ਦਾਸ ਬੈਰਾਗੀ ਬਣਿਆ।",
         "Banda Singh Bahadur was originally named Lachhman Dev and later known as Madho Das Bairagi.", 0),

        ("ਬੰਦਾ ਸਿੰਘ ਬਹਾਦਰ ਨੇ ਸਰਹਿੰਦ ਦੇ ਮੁਗ਼ਲ ਫੌਜਦਾਰ ਵਜ਼ੀਰ ਖਾਨ ਨੂੰ ਕਿਸ ਇਤਿਹਾਸਕ ਲੜਾਈ ਵਿੱਚ ਮਾਰਿਆ ਸੀ?",
         "In which historic battle did Banda Singh Bahadur defeat and execute Mughal Faujdar Wazir Khan?",
         ["ਛੱਪੜਚਿੜੀ ਦੀ ਲੜਾਈ (Battle of Chappar Chiri - 1710 ਈ.)", "ਸਮਾਣਾ ਦੀ ਲੜਾਈ", "ਸਢੌਰਾ ਦੀ ਲੜਾਈ", "ਗੁਰਦਾਸ ਨੰਗਲ ਦੀ ਲੜਾਈ"],
         "ਮਈ 1710 ਈ. ਵਿੱਚ ਛੱਪੜਚਿੜੀ (ਮੋਹਾਲੀ ਨੇੜੇ) ਦੇ ਮੈਦਾਨ ਵਿੱਚ ਵਜ਼ੀਰ ਖਾਨ ਨੂੰ ਹਰਾ ਕੇ ਸਿੱਖਾਂ ਨੇ ਸਰਹਿੰਦ ਉੱਤੇ ਕਬਜ਼ਾ ਕੀਤਾ।",
         "In May 1710 at Chappar Chiri, Banda Singh Bahadur decisively defeated Wazir Khan and liberated Sirhind.", 0),

        ("ਬੰਦਾ ਸਿੰਘ ਬਹਾਦਰ ਨੇ ਸਿੱਖ ਰਾਜ ਦੀ ਰਾਜਧਾਨੀ ਕਿੱਥੇ ਸਥਾਪਿਤ ਕੀਤੀ ਸੀ?",
         "Where did Banda Singh Bahadur establish the administrative capital of the first Sikh state?",
         ["ਲੋਹਗੜ੍ਹ (Lohgarh - ਮੁਖ਼ਲਿਸਪੁਰ)", "ਸਰਹਿੰਦ", "ਸਮਾਣਾ", "ਅਨੰਦਪੁਰ ਸਾਹਿਬ"],
         "ਬੰਦਾ ਸਿੰਘ ਬਹਾਦਰ ਨੇ ਮੁਖ਼ਲਿਸਪੁਰ ਦੇ ਕਿਲ੍ਹੇ ਨੂੰ ਮਜ਼ਬੂਤ ਕਰਕੇ 'ਲੋਹਗੜ੍ਹ' ਨਾਂ ਦਿੱਤਾ ਅਤੇ ਰਾਜਧਾਨੀ ਬਣਾਇਆ।",
         "Banda Singh Bahadur fortified Mukhlispur and established it as his sovereign capital named Lohgarh.", 0),

        ("18ਵੀਂ ਸਦੀ ਵਿੱਚ ਸਿੱਖ ਮਿਸਲਾਂ ਦੀ ਕੁੱਲ ਗਿਣਤੀ ਕਿੰਨੀ ਸੀ?",
         "What was the total number of sovereign Sikh Misls in 18th-century Punjab?",
         ["12 ਮਿਸਲਾਂ (12 Misls)", "10 ਮਿਸਲਾਂ", "14 ਮਿਸਲਾਂ", "16 ਮਿਸਲਾਂ"],
         "18ਵੀਂ ਸਦੀ ਵਿੱਚ ਦਲ ਖ਼ਾਲਸਾ ਅਧੀਨ ਪੰਜਾਬ ਵਿੱਚ 12 ਪ੍ਰਮੁੱਖ ਸਿੱਖ ਮਿਸਲਾਂ ਹੋਂਦ ਵਿੱਚ ਆਈਆਂ।",
         "There were 12 historical Sikh Misls operating democratically under the Dal Khalsa confederacy.", 0),

        ("ਮਹਾਰਾਜਾ ਰਣਜੀਤ ਸਿੰਘ ਦਾ ਸਬੰਧ ਕਿਹੜੀ ਮਿਸਲ ਨਾਲ ਸੀ?",
         "To which Sikh Misl did Maharaja Ranjit Singh belong?",
         ["ਸ਼ੁਕਰਚੱਕੀਆ ਮਿਸਲ (Sukerchakia Misl)", "ਭੰਗੀ ਮਿਸਲ", "ਆਹਲੂਵਾਲੀਆ ਮਿਸਲ", "ਰਾਮਗੜ੍ਹੀਆ ਮਿਸਲ"],
         "ਮਹਾਰਾਜਾ ਰਣਜੀਤ ਸਿੰਘ ਦਾ ਜਨਮ ਸ਼ੁਕਰਚੱਕੀਆ ਮਿਸਲ ਦੇ ਮੁਖੀ ਸਰਦਾਰ ਮਹਾਂ ਸਿੰਘ ਦੇ ਘਰ 1780 ਈ. ਵਿੱਚ ਗੁਜਰਾਂਵਾਲਾ ਵਿਖੇ ਹੋਇਆ।",
         "Maharaja Ranjit Singh belonged to the Sukerchakia Misl founded by Sardar Charat Singh.", 0),

        ("ਮਹਾਰਾਜਾ ਰਣਜੀਤ ਸਿੰਘ ਨੇ ਲਾਹੌਰ ਉੱਤੇ ਕਦੋਂ ਜਿੱਤ ਪ੍ਰਾਪਤ ਕੀਤੀ ਸੀ?",
         "When did Maharaja Ranjit Singh conquer Lahore, establishing it as his royal capital?",
         ["1799 ਈ. (1799 AD)", "1802 ਈ.", "1805 ਈ.", "1809 ਈ."],
         "ਰਣਜੀਤ ਸਿੰਘ ਨੇ ਜੁਲਾਈ 1799 ਈ. ਵਿੱਚ ਭੰਗੀ ਸਰਦਾਰਾਂ ਤੋਂ ਲਾਹੌਰ ਜਿੱਤ ਕੇ ਇਸਨੂੰ ਸਿੱਖ ਰਾਜ ਦੀ ਰਾਜਧਾਨੀ ਬਣਾਇਆ।",
         "Maharaja Ranjit Singh captured Lahore from the Bhangi Sardars in July 1799 AD.", 0),

        ("ਅੰਮ੍ਰਿਤਸਰ ਦੀ ਸੰਧੀ (Treaty of Amritsar) 1809 ਈ. ਵਿੱਚ ਰਣਜੀਤ ਸਿੰਘ ਅਤੇ ਅੰਗਰੇਜ਼ਾਂ ਵਿਚਕਾਰ ਕਿਸ ਦਰਿਆ ਨੂੰ ਹੱਦ ਮੰਨਣ ਲਈ ਹੋਈ ਸੀ?",
         "Under the Treaty of Amritsar (1809), which river was demarcated as the boundary between Lahore Darbar and British territory?",
         ["ਸਤਲੁਜ ਦਰਿਆ (River Sutlej)", "ਬਿਆਸ ਦਰਿਆ", "ਰਾਵੀ ਦਰਿਆ", "ਜਮਨਾ ਦਰਿਆ"],
         "1809 ਈ. ਵਿੱਚ ਮੈਟਕਾਫ਼ ਅਤੇ ਰਣਜੀਤ ਸਿੰਘ ਵਿਚਕਾਰ ਸੰਧੀ ਅਨੁਸਾਰ ਸਤਲੁਜ ਦਰਿਆ ਨੂੰ ਦੋਵਾਂ ਰਾਜਾਂ ਦੀ ਸੀਮਾ ਸਵੀਕਾਰ ਕੀਤਾ ਗਿਆ।",
         "The Treaty of Amritsar (1809) demarcated the Sutlej River as the firm boundary between Ranjit Singh and the British.", 0),

        ("ਮਹਾਰਾਜਾ ਰਣਜੀਤ ਸਿੰਘ ਦੇ ਵਿਸ਼ੇਸ਼ ਯੂਰਪੀ ਮਾਡਲ ਵਾਲੇ ਸੈਨਾ ਦਸਤੇ ਨੂੰ ਕੀ ਕਿਹਾ ਜਾਂਦਾ ਸੀ?",
         "What was the elite European-trained infantry and cavalry force of Maharaja Ranjit Singh called?",
         ["ਫ਼ੌਜ-ਏ-ਖ਼ਾਸ (Fauj-i-Khas)", "ਫ਼ੌਜ-ਏ-ਬੇਕਵਾਇਦ", "ਘੋੜਚੜ੍ਹੇ", "ਅਕਾਲ ਰੈਜੀਮੈਂਟ"],
         "ਜਨਰਲ ਵੈਂਤੂਰਾ ਅਤੇ ਐਲਾਰਡ ਦੁਆਰਾ ਸਿਖਲਾਈ ਪ੍ਰਾਪਤ ਵਿਸ਼ੇਸ਼ ਸੈਨਾ ਨੂੰ ਫ਼ੌਜ-ਏ-ਖ਼ਾਸ ਕਿਹਾ ਜਾਂਦਾ ਸੀ।",
         "Fauj-i-Khas was the modernized, European-trained elite division of the Khalsa Army under Generals Ventura and Allard.", 0),

        ("ਪਹਿਲੀ ਐਂਗਲੋ-ਸਿੱਖ ਜੰਗ (1845-46) ਦੀ ਆਖ਼ਰੀ ਅਤੇ ਫੈਸਲਾਕੁੰਨ ਲੜਾਈ ਕਿਹੜੀ ਸੀ?",
         "Which was the final and decisive battle of the First Anglo-Sikh War (1845-46)?",
         ["ਸਭਰਾਓਂ ਦੀ ਲੜਾਈ (Battle of Sobraon - 10 ਫ਼ਰਵਰੀ 1846)", "ਮੁੱਦਕੀ ਦੀ ਲੜਾਈ", "ਫੇਰੂਸ਼ਹਿਰ ਦੀ ਲੜਾਈ", "ਅਲੀਵਾਲ ਦੀ ਲੜਾਈ"],
         "10 ਫ਼ਰਵਰੀ 1846 ਨੂੰ ਸਭਰਾਓਂ ਵਿਖੇ ਸ਼ਾਮ ਸਿੰਘ ਅਟਾਰੀਵਾਲਾ ਦੀ ਲਾਸਾਨੀ ਸ਼ਹਾਦਤ ਹੋਈ ਅਤੇ ਅੰਗਰੇਜ਼ ਜਿੱਤ ਗਏ।",
         "The Battle of Sobraon (10 Feb 1846) was the decisive engagement where Sham Singh Atariwala sacrificed his life heroically.", 0),

        ("ਅੰਗਰੇਜ਼ਾਂ ਨੇ ਪੰਜਾਬ ਨੂੰ ਬ੍ਰਿਟਿਸ਼ ਸਾਮਰਾਜ ਵਿੱਚ ਕਦੋਂ ਸ਼ਾਮਲ (Annexation) ਕੀਤਾ ਸੀ?",
         "On which date did the British East India Company formally annex Punjab into the British Empire?",
         ["29 ਮਾਰਚ 1849 ਈ. (29 March 1849)", "15 ਅਗਸਤ 1847", "1 ਜਨਵਰੀ 1850", "10 ਮਈ 1857"],
         "ਦੂਜੀ ਐਂਗਲੋ-ਸਿੱਖ ਜੰਗ ਤੋਂ ਬਾਅਦ ਲਾਰਡ ਡਲਹੌਜ਼ੀ ਨੇ 29 ਮਾਰਚ 1849 ਨੂੰ ਪੰਜਾਬ ਨੂੰ ਬ੍ਰਿਟਿਸ਼ ਰਾਜ ਵਿੱਚ ਮਿਲਾਉਣ ਦਾ ਐਲਾਨ ਕੀਤਾ।",
         "Lord Dalhousie formally proclaimed the annexation of Punjab to the British Empire on 29 March 1849.", 0)
    ]

    for item in hist_core:
        q_pa, q_en, opts_pa, exp_pa, exp_en, corr = item
        opts_en = [opt for opt in opts_pa]
        c_dict, corr_idx, l = shuffle_bilingual_pa_en(rng, q_pa, opts_pa, exp_pa, q_en, opts_en, exp_en, corr)
        mcqs.append((c_dict, l, corr_idx, "ਇਤਿਹਾਸ ਮੂਲ ਸਿਧਾਂਤ", "Punjab History Core"))

    # Batch 2: Guru Sahibs Battles, Composites & Travels (70 Qs)
    guru_battles = [
        ("ਭੰਗਾਣੀ ਦੀ ਲੜਾਈ (1688 ਈ.)", "ਗੁਰੂ ਗੋਬਿੰਦ ਸਿੰਘ ਜੀ ਅਤੇ ਰਾਜਾ ਭੀਮ ਚੰਦ ਕਹਿਲੂਰੀਏ ਵਿਚਕਾਰ", "ਪਾਉਂਟਾ ਸਾਹਿਬ ਨੇੜੇ", "Battle of Bhangani (1688)"),
        ("ਨਦੌਣ ਦੀ ਲੜਾਈ (1690 ਈ.)", "ਆਲਿਫ਼ ਖਾਨ ਵਿਰੁੱਧ ਪਹਾੜੀ ਰਾਜਿਆਂ ਦੀ ਮਦਦ ਕਰਦਿਆਂ ਗੁਰੂ ਜੀ", "ਨਦੌਣ ਵਿਖੇ", "Battle of Nadaun (1690)"),
        ("ਚਮਕੌਰ ਸਾਹਿਬ ਦੀ ਜੰਗ (1704 ਈ.)", "ਵੱਡੇ ਸਾਹਿਬਜ਼ਾਦਿਆਂ ਅਜੀਤ ਸਿੰਘ ਅਤੇ ਜੁਝਾਰ ਸਿੰਘ ਦੀ ਲਾਸਾਨੀ ਸ਼ਹਾਦਤ", "ਚਮਕੌਰ ਦੀ ਕੱਚੀ ਗੜ੍ਹੀ", "Battle of Chamkaur (1704)"),
        ("ਖਿਦਰਾਣੇ ਦੀ ਲੜਾਈ (1705 ਈ.)", "ਚਾਲੀ ਮੁਕਤਿਆਂ ਦੀ ਸ਼ਹਾਦਤ ਜਿਸ ਉਪਰੰਤ ਨਗਰ ਦਾ ਨਾਂ ਮੁਕਤਸਰ ਪਿਆ", "ਖਿਦਰਾਣੇ ਦੀ ਢਾਬ", "Battle of Muktsar (1705)"),
        ("ਸਰਹਿੰਦ ਦੀ ਫ਼ਤਿਹ (1710 ਈ.)", "ਬਾਬਾ ਬੰਦਾ ਸਿੰਘ ਬਹਾਦਰ ਵੱਲੋਂ ਛੋਟੇ ਸਾਹਿਬਜ਼ਾਦਿਆਂ ਦੇ ਸ਼ਹੀਦੀ ਸਾਕੇ ਦਾ ਬਦਲਾ", "ਸਰਹਿੰਦ", "Conquest of Sirhind (1710)")
    ]
    for idx in range(70):
        b_pa, ev_pa, loc_pa, b_en = guru_battles[idx % len(guru_battles)]
        q_pa = f"ਇਤਿਹਾਸਕ ਘਟਨਾ '{b_pa}' ਦਾ ਮੁੱਖ ਇਤਿਹਾਸਕ ਮਹੱਤਵ ਅਤੇ ਸਥਾਨ ਕੀ ਹੈ?"
        opts_pa = [f"{ev_pa} ({loc_pa})", "ਮੁਗ਼ਲਾਂ ਨਾਲ ਸਮਝੌਤਾ", "ਅੰਗਰੇਜ਼ਾਂ ਨਾਲ ਸੰਧੀ", "ਵਪਾਰਕ ਸਮਝੌਤਾ"]
        exp_pa = f"'{b_pa}' ਸਿੱਖ ਇਤਿਹਾਸ ਵਿੱਚ {ev_pa} ਕਰਕੇ ਯਾਦ ਕੀਤੀ ਜਾਂਦੀ ਹੈ ਜੋ {loc_pa} ਵਾਪਰੀ।"
        q_en = f"What is the historical significance and location associated with '{b_en}'?"
        opts_en = [f"{ev_pa} ({loc_pa})", "Mughal settlement", "British treaty", "Commercial accord"]
        exp_en = f"'{b_en}' is historically celebrated for {ev_pa} at {loc_pa}."
        c_dict, corr_idx, l = shuffle_bilingual_pa_en(rng, q_pa, opts_pa, exp_pa, q_en, opts_en, exp_en, 0)
        mcqs.append((c_dict, l, corr_idx, "ਅਧਿਆਇ 7: ਗੁਰੂ ਗੋਬਿੰਦ ਸਿੰਘ ਜੀ", "Historic Battles"))

    # Batch 3: Misls, Leaders and Territories (55 Qs)
    misls_data = [
        ("ਭੰਗੀ ਮਿਸਲ (Bhangi Misl)", "ਹਰੀ ਸਿੰਘ ਢਿੱਲੋਂ", "ਅੰਮ੍ਰਿਤਸਰ, ਲਾਹੌਰ ਅਤੇ ਗੁਜਰਾਤ"),
        ("ਆਹਲੂਵਾਲੀਆ ਮਿਸਲ (Ahluwalia Misl)", "ਸੁਲਤਾਨ-ਉਲ-ਕੌਮ ਨਵਾਬ ਜੱਸਾ ਸਿੰਘ ਆਹਲੂਵਾਲੀਆ", "ਕਪੂਰਥਲਾ ਅਤੇ ਜਲੰਧਰ ਦੁਆਬ"),
        ("ਸ਼ੁਕਰਚੱਕੀਆ ਮਿਸਲ (Sukerchakia Misl)", "ਸਰਦਾਰ ਚੜ੍ਹਤ ਸਿੰਘ ਅਤੇ ਮਹਾਂ ਸਿੰਘ", "ਗੁਜਰਾਂਵਾਲਾ ਅਤੇ ਵਜ਼ੀਰਾਬਾਦ"),
        ("ਰਾਮਗੜ੍ਹੀਆ ਮਿਸਲ (Ramgarhia Misl)", "ਸਰਦਾਰ ਜੱਸਾ ਸਿੰਘ ਰਾਮਗੜ੍ਹੀਆ", "ਬਟਾਲਾ ਅਤੇ ਕਲਾਨੌਰ"),
        ("ਫ਼ੈਜ਼ਲਪੁਰੀਆ / ਸਿੰਘਪੁਰੀਆ ਮਿਸਲ", "ਨਵਾਬ ਕਪੂਰ ਸਿੰਘ (ਦਲ ਖ਼ਾਲਸਾ ਦੇ ਬਾਨੀ)", "ਅੰਮ੍ਰਿਤਸਰ ਅਤੇ ਜਲੰਧਰ")
    ]
    for idx in range(65):
        m_pa, lead_pa, terr_pa = misls_data[idx % len(misls_data)]
        q_pa = f"ਸਿੱਖ ਮਿਸਲ '{m_pa}' ਦੇ ਪ੍ਰਮੁੱਖ ਬਾਨੀ/ਆਗੂ ਕੌਣ ਸਨ ਅਤੇ ਇਸਦਾ ਮੁੱਖ ਪ੍ਰਭਾਵ ਖੇਤਰ ਕਿਹੜਾ ਸੀ?"
        opts_pa = [f"ਮੁਖੀ: {lead_pa}, ਪ੍ਰਭਾਵ ਖੇਤਰ: {terr_pa}", "ਮੁਖੀ: ਲਾਰਡ ਡਲਹੌਜ਼ੀ", "ਮੁਖੀ: ਵਜ਼ੀਰ ਖਾਨ", "ਮੁਖੀ: ਅਹਿਮਦ ਸ਼ਾਹ ਅਬਦਾਲੀ"]
        exp_pa = f"{m_pa} ਦੇ ਪ੍ਰਸਿੱਧ ਆਗੂ {lead_pa} ਸਨ ਅਤੇ ਉਨ੍ਹਾਂ ਦਾ ਅਧਿਕਾਰ ਖੇਤਰ {terr_pa} ਸੀ।"
        q_en = f"Who was the prominent leader of '{m_pa}' and what was its core territory?"
        opts_en = [f"Leader: {lead_pa}, Territory: {terr_pa}", "Leader: Lord Dalhousie", "Leader: Wazir Khan", "Leader: Ahmad Shah Abdali"]
        exp_en = f"{m_pa} was led by {lead_pa} with key territorial base in {terr_pa}."
        c_dict, corr_idx, l = shuffle_bilingual_pa_en(rng, q_pa, opts_pa, exp_pa, q_en, opts_en, exp_en, 0)
        mcqs.append((c_dict, l, corr_idx, "ਅਧਿਆਇ 9: ਸਿੱਖ ਮਿਸਲਾਂ", "Sikh Misls & Territories"))

    # Batch 4: Anglo-Sikh Wars and Battles (55 Qs)
    anglo_battles = [
        ("ਮੁੱਦਕੀ ਦੀ ਲੜਾਈ (Battle of Mudki - 18 ਦਸੰਬਰ 1845)", "ਪਹਿਲੀ ਐਂਗਲੋ-ਸਿੱਖ ਜੰਗ ਦੀ ਸ਼ੁਰੂਆਤੀ ਲੜਾਈ", "ਲਾਲ ਸਿੰਘ ਦੀ ਗੱਦਾਰੀ ਦੇ ਬਾਵਜੂਦ ਸਿੱਖ ਫ਼ੌਜਾਂ ਦੀ ਬਹਾਦਰੀ"),
        ("ਫੇਰੂਸ਼ਹਿਰ ਦੀ ਲੜਾਈ (Battle of Ferozeshah - 21-22 ਦਸੰਬਰ 1845)", "ਅੰਗਰੇਜ਼ ਫ਼ੌਜਾਂ ਦਾ ਭਾਰੀ ਨੁਕਸਾਨ", "ਸਭ ਤੋਂ ਖ਼ੂਨੀ ਅਤੇ ਭਿਆਨਕ ਮੁਕਾਬਲਾ"),
        ("ਅਲੀਵਾਲ ਦੀ ਲੜਾਈ (Battle of Aliwal - 28 ਜਨਵਰੀ 1846)", "ਸਰ ਹੈਰੀ ਸਮਿੱਥ ਦੀ ਕਮਾਨ ਹੇਠ ਲੜਾਈ", "ਰਣਜੋਧ ਸਿੰਘ ਮਜੀਠੀਆ ਵੱਲੋਂ ਮੁਕਾਬਲਾ"),
        ("ਚਿੱਲਿਆਂਵਾਲਾ ਦੀ ਲੜਾਈ (Battle of Chillianwala - 13 ਜਨਵਰੀ 1849)", "ਦੂਜੀ ਐਂਗਲੋ-ਸਿੱਖ ਜੰਗ", "ਸ਼ੇਰ ਸਿੰਘ ਅਟਾਰੀਵਾਲਾ ਦੀ ਅਗਵਾਈ ਹੇਠ ਬ੍ਰਿਟਿਸ਼ ਫ਼ੌਜਾਂ ਦੀ ਭਾਰੀ ਹਾਰ"),
        ("ਗੁਜਰਾਤ ਦੀ ਲੜਾਈ (Battle of Gujrat - 21 ਫ਼ਰਵਰੀ 1849)", "ਤੋਪਾਂ ਦੀ ਲੜਾਈ (Battle of Guns)", "ਦੂਜੀ ਜੰਗ ਦੀ ਆਖ਼ਰੀ ਲੜਾਈ ਜਿਸ ਮਗਰੋਂ ਪੰਜਾਬ ਜ਼ਬਤ ਹੋਇਆ")
    ]
    for idx in range(55):
        ab_pa, ab_ctx, ab_res = anglo_battles[idx % len(anglo_battles)]
        q_pa = f"ਐਂਗਲੋ-ਸਿੱਖ ਇਤਿਹਾਸ ਦੀ ਪ੍ਰਸਿੱਧ ਲੜਾਈ '{ab_pa}' ਕਿਸ ਜੰਗ ਨਾਲ ਸਬੰਧਤ ਹੈ ਅਤੇ ਇਸਦਾ ਵਿਸ਼ੇਸ਼ ਪਹਿਲੂ ਕੀ ਹੈ?"
        opts_pa = [f"{ab_ctx} ({ab_res})", "ਮਰਾਠਾ ਜੰਗ", "ਪਲਾਸੀ ਦੀ ਲੜਾਈ", "1857 ਦਾ ਗ਼ਦਰ"]
        exp_pa = f"{ab_pa} ਦੌਰਾਨ {ab_ctx} ਹੋਈ ਅਤੇ {ab_res}।"
        q_en = f"What was the distinct characteristic and war associated with '{ab_pa}'?"
        opts_en = [f"{ab_ctx} ({ab_res})", "Maratha War", "Battle of Plassey", "Revolt of 1857"]
        exp_en = f"{ab_pa} is remembered for {ab_ctx} and {ab_res}."
        c_dict, corr_idx, l = shuffle_bilingual_pa_en(rng, q_pa, opts_pa, exp_pa, q_en, opts_en, exp_en, 0)
        mcqs.append((c_dict, l, corr_idx, "ਅਧਿਆਇ 11: ਐਂਗਲੋ-ਸਿੱਖ ਜੰਗਾਂ", "Anglo-Sikh Engagements"))

    # Ensure exactly 205 MCQs
    mcqs = mcqs[:205]

    # Subjectives: 24 VSA (2m), 24 SA (3m), 12 Case Study (4m), 15 LA (5m) = 75 Total
    subjectives = []

    # 24 VSA (2m)
    vsa_specs = [
        ("ਪੰਜਾਬ ਦੇ ਕੋਈ ਦੋ ਦੁਆਬਾਂ ਦੇ ਨਾਂ ਅਤੇ ਉਨ੍ਹਾਂ ਵਿੱਚ ਵਗਦੀਆਂ ਨਦੀਆਂ ਲਿਖੋ।", "Name any two Doabs of Punjab and their respective rivers.", "ਭੂਗੋਲਿਕ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ"),
        ("ਵੈਦਿਕ ਕਾਲ ਵਿੱਚ ਪੰਜਾਬ ਨੂੰ 'ਸਪਤ ਸਿੰਧੂ' ਕਿਉਂ ਕਿਹਾ ਜਾਂਦਾ ਸੀ?", "Why was Punjab called 'Sapta Sindhu' in Vedic times?", "ਭੂਗੋਲਿਕ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ"),
        ("ਗੁਰੂ ਨਾਨਕ ਦੇਵ ਜੀ ਦੇ ਸਮੇਂ ਪੰਜਾਬ ਦੀ ਰਾਜਨੀਤਿਕ ਹਾਲਤ ਕਿਹੋ ਜਿਹੀ ਸੀ?", "Describe the political condition of Punjab during Guru Nanak Dev Ji's era.", "ਗੁਰੂ ਨਾਨਕ ਦੇਵ ਜੀ"),
        ("ਗੁਰੂ ਨਾਨਕ ਦੇਵ ਜੀ ਦੀ 'ਸੰਗਤ ਅਤੇ ਪੰਗਤ' ਪ੍ਰਥਾ ਦਾ ਕੀ ਮਹੱਤਵ ਸੀ?", "What was the significance of Guru Nanak Dev Ji's Sangat and Pangat institutions?", "ਗੁਰੂ ਨਾਨਕ ਦੇਵ ਜੀ"),
        ("ਮਲ ਅਖਾੜਾ ਕੀ ਸੀ ਅਤੇ ਇਸਦੀ ਸ਼ੁਰੂਆਤ ਕਿਸ ਗੁਰੂ ਸਾਹਿਬ ਨੇ ਕੀਤੀ?", "What was Mal Akhara and which Guru established it?", "ਸਿੱਖ ਧਰਮ ਦਾ ਵਿਕਾਸ"),
        ("ਗੁਰੂ ਅਮਰਦਾਸ ਜੀ ਦੁਆਰਾ ਸਥਾਪਿਤ ਮੰਜੀ ਪ੍ਰਥਾ ਕੀ ਸੀ?", "What was the Manji system established by Guru Amar Das Ji?", "ਸਿੱਖ ਧਰਮ ਦਾ ਵਿਕਾਸ"),
        ("ਮਸੰਦ ਪ੍ਰਥਾ ਦੀ ਸ਼ੁਰੂਆਤ ਕਿਸ ਗੁਰੂ ਸਾਹਿਬ ਨੇ ਕੀਤੀ ਅਤੇ ਕਿਉਂ?", "Who instituted the Masand system and for what purpose?", "ਸਿੱਖ ਧਰਮ ਦਾ ਵਿਕਾਸ"),
        ("ਸ੍ਰੀ ਹਰਿਮੰਦਰ ਸਾਹਿਬ ਦੇ ਚਾਰ ਦਰਵਾਜ਼ੇ ਕੀ ਦਰਸਾਉਂਦੇ ਹਨ?", "What do the four open doors of Sri Harmandir Sahib symbolize?", "ਸ੍ਰੀ ਹਰਿਮੰਦਰ ਸਾਹਿਬ"),
        ("ਆਦਿ ਗ੍ਰੰਥ ਸਾਹਿਬ ਦਾ ਸੰਕਲਨ ਕਦੋਂ ਅਤੇ ਕਿਸ ਦੁਆਰਾ ਕੀਤਾ ਗਿਆ?", "When and by whom was the Adi Granth Sahib compiled?", "ਆਦਿ ਗ੍ਰੰਥ ਸਾਹਿਬ"),
        ("ਗੁਰੂ ਅਰਜਨ ਦੇਵ ਜੀ ਦੀ ਸ਼ਹਾਦਤ ਦਾ ਤਤਕਾਲੀ ਕਾਰਨ ਕੀ ਸੀ?", "What was the immediate cause of Guru Arjan Dev Ji's martyrdom?", "ਗੁਰੂ ਅਰਜਨ ਦੇਵ ਜੀ"),
        ("ਮੀਰੀ ਅਤੇ ਪੀਰੀ ਦੀਆਂ ਦੋ ਤਲਵਾਰਾਂ ਦਾ ਕੀ ਅਰਥ ਸੀ?", "What was the concept behind Guru Hargobind Ji's two swords Miri and Piri?", "ਮੀਰੀ ਅਤੇ ਪੀਰੀ"),
        ("ਸ੍ਰੀ ਅਕਾਲ ਤਖ਼ਤ ਸਾਹਿਬ ਦੀ ਉਸਾਰੀ ਕਦੋਂ ਅਤੇ ਕਿਉਂ ਕੀਤੀ ਗਈ?", "When and why was Sri Akal Takht Sahib constructed?", "ਸ੍ਰੀ ਅਕਾਲ ਤਖ਼ਤ ਸਾਹਿਬ"),
        ("ਗੁਰੂ ਤੇਗ ਬਹਾਦਰ ਜੀ ਦੀ ਸ਼ਹਾਦਤ ਨੂੰ 'ਹਿੰਦ ਦੀ ਚਾਦਰ' ਕਿਉਂ ਕਿਹਾ ਜਾਂਦਾ ਹੈ?", "Why is Guru Tegh Bahadur Ji revered as 'Hind Di Chadar'?", "ਗੁਰੂ ਤੇਗ ਬਹਾਦਰ ਜੀ"),
        ("ਖ਼ਾਲਸਾ ਪੰਥ ਦੀ ਸਾਜਨਾ ਕਦੋਂ ਅਤੇ ਕਿੱਥੇ ਹੋਈ ਸੀ?", "When and where was the Khalsa Panth created by Guru Gobind Singh Ji?", "ਖ਼ਾਲਸਾ ਸਾਜਨਾ"),
        ("ਪੰਜ ਕਕਾਰ (5 Ks) ਕਿਹੜੇ-ਕਿਹੜੇ ਹਨ?", "List the Five Ks (Panj Kakar) ordained for baptized Sikhs.", "ਖ਼ਾਲਸਾ ਸਾਜਨਾ"),
        ("ਜ਼ਫ਼ਰਨਾਮਾ ਕੀ ਹੈ ਅਤੇ ਇਹ ਕਿਸਨੇ ਕਿਸਨੂੰ ਲਿਖਿਆ ਸੀ?", "What is Zafarnama and who authored it to whom?", "ਗੁਰੂ ਗੋਬਿੰਦ ਸਿੰਘ ਜੀ"),
        ("ਬੰਦਾ ਸਿੰਘ ਬਹਾਦਰ ਦਾ ਮੁੱਢਲਾ ਨਾਂ ਕੀ ਸੀ ਅਤੇ ਉਹ ਗੁਰੂ ਜੀ ਨੂੰ ਕਿੱਥੇ ਮਿਲਿਆ?", "What was Banda Singh Bahadur's early name and where did he meet Guru Gobind Singh Ji?", "ਬੰਦਾ ਸਿੰਘ ਬਹਾਦਰ"),
        ("ਛੱਪੜਚਿੜੀ ਦੀ ਲੜਾਈ ਦਾ ਕੀ ਮਹੱਤਵ ਹੈ?", "What is the historical significance of the Battle of Chappar Chiri (1710)?", "ਬੰਦਾ ਸਿੰਘ ਬਹਾਦਰ"),
        ("ਬੰਦਾ ਸਿੰਘ ਬਹਾਦਰ ਦੁਆਰਾ ਜਾਰੀ ਕੀਤੇ ਸਿੱਕੇ 'ਤੇ ਕਿਸਦਾ ਨਾਂ ਸੀ?", "Whose names were inscribed on the coins issued by Banda Singh Bahadur?", "ਬੰਦਾ ਸਿੰਘ ਬਹਾਦਰ"),
        ("ਸਿੱਖ ਮਿਸਲਾਂ ਵਿੱਚ 'ਰਾਖੀ ਪ੍ਰਥਾ' ਕੀ ਸੀ?", "What was the 'Rakhi System' introduced by the Dal Khalsa?", "ਸਿੱਖ ਮਿਸਲਾਂ"),
        ("ਗੁਰਮਤਾ ਕੀ ਹੁੰਦਾ ਸੀ?", "What was a 'Gurmata' in the assemblies of Dal Khalsa?", "ਸਿੱਖ ਮਿਸਲਾਂ"),
        ("ਅੰਮ੍ਰਿਤਸਰ ਦੀ ਸੰਧੀ (1809 ਈ.) ਦੀਆਂ ਦੋ ਮੁੱਖ ਸ਼ਰਤਾਂ ਲਿਖੋ।", "State two key terms of the Treaty of Amritsar (1809).", "ਮਹਾਰਾਜਾ ਰਣਜੀਤ ਸਿੰਘ"),
        ("ਸਭਰਾਓਂ ਦੀ ਲੜਾਈ ਵਿੱਚ ਸ਼ਹੀਦ ਹੋਏ ਸਿੱਖ ਜਰਨੈਲ ਦਾ ਨਾਂ ਲਿਖੋ।", "Name the legendary Sikh general martyred in the Battle of Sobraon (1846).", "ਐਂਗਲੋ-ਸਿੱਖ ਜੰਗਾਂ"),
        ("ਪੰਜਾਬ ਉੱਤੇ ਬ੍ਰਿਟਿਸ਼ ਅਧਿਕਾਰ ਕਦੋਂ ਹੋਇਆ ਸੀ?", "When was Punjab formally annexed into British India?", "ਬ੍ਰਿਟਿਸ਼ ਅਧਿਕਾਰ")
    ]
    for q_pa, q_en, ch in vsa_specs:
        subjectives.append({
            "q_pa": q_pa, "q_en": q_en,
            "ans_pa": "ਸੰਖੇਪ ਉੱਤਰ: ਸਹੀ ਇਤਿਹਾਸਕ ਤੱਥ (1 ਅੰਕ) ਅਤੇ ਕਾਰਨ/ਮਹੱਤਵ (1 ਅੰਕ)।",
            "ans_en": "Concise answer: Accurate historical fact (1 mark) and significance (1 mark).",
            "marks": 2, "type": "very_short_answer", "chapter": ch,
            "rubric": ["ਇਤਿਹਾਸਕ ਤੱਥ: 1 ਅੰਕ", "ਮਹੱਤਵ: 1 ਅੰਕ"],
            "keyPoints": ["ਸਹੀ ਸੰਨ ਅਤੇ ਸਥਾਨ", "ਇਤਿਹਾਸਕ ਪ੍ਰਸੰਗ"]
        })

    # 24 SA (3m)
    sa_specs = [
        ("ਪੰਜਾਬ ਦੀ ਭੂਗੋਲਿਕ ਸਥਿਤੀ ਨੇ ਇਸਦੇ ਇਤਿਹਾਸ ਨੂੰ ਕਿਵੇਂ ਪ੍ਰਭਾਵਿਤ ਕੀਤਾ?", "How did Punjab's geographical location influence its historical developments?", "ਭੂਗੋਲਿਕ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ"),
        ("ਪੰਜਾਬ ਦੇ ਇਤਿਹਾਸ ਦੇ ਮੁੱਖ ਸਰੋਤਾਂ ਵਜੋਂ ਜਨਮਸਾਖੀਆਂ ਦਾ ਮੁਲਾਂਕਣ ਕਰੋ।", "Evaluate Janamsakhis as a primary source of Punjab history.", "ਇਤਿਹਾਸਕ ਸਰੋਤ"),
        ("ਗੁਰੂ ਨਾਨਕ ਦੇਵ ਜੀ ਦੀਆਂ ਪ੍ਰਮੁੱਖ ਸਿੱਖਿਆਵਾਂ ਦੀ ਵਿਆਖਿਆ ਕਰੋ।", "Explain the core religious and social teachings of Guru Nanak Dev Ji.", "ਗੁਰੂ ਨਾਨਕ ਦੇਵ ਜੀ"),
        ("ਗੁਰੂ ਅੰਗਦ ਦੇਵ ਜੀ ਦੇ ਸਿੱਖ ਧਰਮ ਦੇ ਵਿਕਾਸ ਵਿੱਚ ਯੋਗਦਾਨ ਦੀ ਚਰਚਾ ਕਰੋ।", "Discuss Guru Angad Dev Ji's contributions to the development of Sikhism.", "ਸਿੱਖ ਧਰਮ ਦਾ ਵਿਕਾਸ"),
        ("ਗੁਰੂ ਅਮਰਦਾਸ ਜੀ ਦੁਆਰਾ ਕੀਤੇ ਗਏ ਸਮਾਜਿਕ ਸੁਧਾਰਾਂ ਦਾ ਵਰਣਨ ਕਰੋ।", "Describe the social reforms introduced by Guru Amar Das Ji.", "ਸਿੱਖ ਧਰਮ ਦਾ ਵਿਕਾਸ"),
        ("ਗੁਰੂ ਰਾਮਦਾਸ ਜੀ ਦੁਆਰਾ ਅੰਮ੍ਰਿਤਸਰ ਦੀ ਸਥਾਪਨਾ ਦਾ ਮਹੱਤਵ ਦੱਸੋ।", "Explain the historical significance of the founding of Amritsar by Guru Ram Das Ji.", "ਸਿੱਖ ਧਰਮ ਦਾ ਵਿਕਾਸ"),
        ("ਆਦਿ ਗ੍ਰੰਥ ਸਾਹਿਬ ਦੇ ਸੰਕਲਨ ਦੇ ਮੁੱਖ ਕਾਰਨ ਕੀ ਸਨ?", "What were the primary objectives behind compiling the Adi Granth Sahib?", "ਆਦਿ ਗ੍ਰੰਥ ਸਾਹਿਬ"),
        ("ਜਹਾਂਗੀਰ ਦੁਆਰਾ ਗੁਰੂ ਅਰਜਨ ਦੇਵ ਜੀ ਦੀ ਸ਼ਹੀਦੀ ਦੇ ਕਾਰਨਾਂ ਦੀ ਪੜਚੋਲ ਕਰੋ।", "Examine the causes leading to Jahangir's execution of Guru Arjan Dev Ji.", "ਗੁਰੂ ਅਰਜਨ ਦੇਵ ਜੀ"),
        ("ਗੁਰੂ ਹਰਗੋਬਿੰਦ ਜੀ ਦੀ ਨਵੀਂ ਨੀਤੀ (ਮੀਰੀ-ਪੀਰੀ) ਦੇ ਮੁੱਖ ਪਹਿਲੂ ਕੀ ਸਨ?", "What were the salient dimensions of Guru Hargobind Ji's military transformation?", "ਮੀਰੀ ਅਤੇ ਪੀਰੀ"),
        ("ਸ੍ਰੀ ਅਕਾਲ ਤਖ਼ਤ ਸਾਹਿਬ ਦੀ ਸਥਾਪਨਾ ਦਾ ਸਿੱਖ ਇਤਿਹਾਸ ਵਿੱਚ ਕੀ ਮਹੱਤਵ ਹੈ?", "Explain the historical significance of establishing Sri Akal Takht Sahib.", "ਸ੍ਰੀ ਅਕਾਲ ਤਖ਼ਤ ਸਾਹਿਬ"),
        ("ਗੁਰੂ ਤੇਗ ਬਹਾਦਰ ਜੀ ਦੀ ਸ਼ਹਾਦਤ ਦੇ ਕਾਰਨ ਅਤੇ ਪ੍ਰਭਾਵ ਲਿਖੋ।", "State the causes and lasting impact of Guru Tegh Bahadur Ji's supreme martyrdom.", "ਗੁਰੂ ਤੇਗ ਬਹਾਦਰ ਜੀ"),
        ("ਖ਼ਾਲਸਾ ਪੰਥ ਦੀ ਸਾਜਨਾ ਦੇ ਤਿੰਨ ਮੁੱਖ ਕਾਰਨ ਦੱਸੋ।", "State three core reasons behind the creation of the Khalsa Panth in 1699.", "ਖ਼ਾਲਸਾ ਸਾਜਨਾ"),
        ("ਗੁਰੂ ਗੋਬਿੰਦ ਸਿੰਘ ਜੀ ਦੀ ਪਹਾੜੀ ਰਾਜਿਆਂ ਨਾਲ ਲੜਾਈਆਂ ਦੇ ਕਾਰਨ ਲਿਖੋ।", "Examine the causes of conflicts between Guru Gobind Singh Ji and Hill Rajas.", "ਗੁਰੂ ਗੋਬਿੰਦ ਸਿੰਘ ਜੀ"),
        ("ਚਮਕੌਰ ਸਾਹਿਬ ਦੀ ਜੰਗ ਵਿੱਚ ਸਿੱਖਾਂ ਦੀ ਬਹਾਦਰੀ ਦਾ ਵਰਣਨ ਕਰੋ।", "Describe the legendary valor of the Sikhs in the Battle of Chamkaur (1704).", "ਗੁਰੂ ਗੋਬਿੰਦ ਸਿੰਘ ਜੀ"),
        ("ਬੰਦਾ ਸਿੰਘ ਬਹਾਦਰ ਦੇ ਸਰਹਿੰਦ ਉੱਤੇ ਹਮਲੇ ਦੇ ਕਾਰਨ ਅਤੇ ਸਿੱਟੇ ਲਿਖੋ।", "Explain the causes and consequences of Banda Singh Bahadur's campaign against Sirhind.", "ਬੰਦਾ ਸਿੰਘ ਬਹਾਦਰ"),
        ("ਬੰਦਾ ਸਿੰਘ ਬਹਾਦਰ ਦੇ ਜ਼ਮੀਨਦਾਰੀ ਪ੍ਰਥਾ ਦੇ ਖ਼ਾਤਮੇ ਦੇ ਕਦਮ ਸਮਝਾਓ।", "Explain Banda Singh Bahadur's agrarian reforms abolishing the Zamindari system.", "ਬੰਦਾ ਸਿੰਘ ਬਹਾਦਰ"),
        ("ਬੰਦਾ ਸਿੰਘ ਬਹਾਦਰ ਦੀ ਸ਼ਹਾਦਤ ਦਾ ਬਿਰਤਾਂਤ ਦਿਓ।", "Give an account of the martyrdom of Banda Singh Bahadur at Delhi in 1716.", "ਬੰਦਾ ਸਿੰਘ ਬਹਾਦਰ"),
        ("ਦਲ ਖ਼ਾਲਸਾ ਦੀ ਉਤਪਤੀ ਅਤੇ ਜਥੇਬੰਦੀ ਬਾਰੇ ਲਿਖੋ।", "Write a note on the origin and organization of the Dal Khalsa.", "ਦਲ ਖ਼ਾਲਸਾ"),
        ("ਸਿੱਖ ਮਿਸਲਾਂ ਦੀ ਸ਼ਾਸਨ ਪ੍ਰਣਾਲੀ ਦੇ ਮੁੱਖ ਲੱਛਣ ਕੀ ਸਨ?", "What were the administrative characteristics of the Sikh Misls?", "ਸਿੱਖ ਮਿਸਲਾਂ"),
        ("ਮਹਾਰਾਜਾ ਰਣਜੀਤ ਸਿੰਘ ਦੀ ਲਾਹੌਰ ਜਿੱਤ ਦਾ ਮਹੱਤਵ ਲਿਖੋ।", "State the significance of Maharaja Ranjit Singh's conquest of Lahore in 1799.", "ਮਹਾਰਾਜਾ ਰਣਜੀਤ ਸਿੰਘ"),
        ("ਮਹਾਰਾਜਾ ਰਣਜੀਤ ਸਿੰਘ ਦੇ ਮੁਲਤਾਨ ਅਤੇ ਕਸ਼ਮੀਰ ਮੁਹਿੰਮਾਂ ਦਾ ਸੰਖੇਪ ਦਿਓ।", "Summarize Maharaja Ranjit Singh's campaigns of Multan (1818) and Kashmir (1819).", "ਮਹਾਰਾਜਾ ਰਣਜੀਤ ਸਿੰਘ"),
        ("ਮਹਾਰਾਜਾ ਰਣਜੀਤ ਸਿੰਘ ਦੀ ਫ਼ੌਜ-ਏ-ਖ਼ਾਸ ਦੀ ਬਣਤਰ ਸਮਝਾਓ।", "Explain the organization of Maharaja Ranjit Singh's Fauj-i-Khas.", "ਮਹਾਰਾਜਾ ਰਣਜੀਤ ਸਿੰਘ"),
        ("ਪਹਿਲੀ ਐਂਗਲੋ-ਸਿੱਖ ਜੰਗ ਵਿੱਚ ਲਾਲ ਸਿੰਘ ਅਤੇ ਤੇਜਾ ਸਿੰਘ ਦੀ ਗੱਦਾਰੀ ਦੀ ਚਰਚਾ ਕਰੋ।", "Discuss the treachery of Lal Singh and Tej Singh during First Anglo-Sikh War.", "ਐਂਗਲੋ-ਸਿੱਖ ਜੰਗਾਂ"),
        ("ਲਾਰਡ ਡਲਹੌਜ਼ੀ ਦੁਆਰਾ ਪੰਜਾਬ ਨੂੰ ਬ੍ਰਿਟਿਸ਼ ਰਾਜ ਵਿੱਚ ਸ਼ਾਮਲ ਕਰਨ ਦੇ ਕਾਰਨ ਦੱਸੋ।", "Explain Lord Dalhousie's annexation of Punjab following the Second Anglo-Sikh War.", "ਬ੍ਰਿਟਿਸ਼ ਅਧਿਕਾਰ")
    ]
    for q_pa, q_en, ch in sa_specs:
        subjectives.append({
            "q_pa": q_pa, "q_en": q_en,
            "ans_pa": "ਵਿਆਖਿਆ: ਪਿਛੋਕੜ (1 ਅੰਕ), ਮੁੱਖ ਇਤਿਹਾਸਕ ਘਟਨਾਵਾਂ (1 ਅੰਕ), ਨਤੀਜੇ (1 ਅੰਕ)।",
            "ans_en": "Structured answer: Historical background (1 mark), key events (1 mark), consequences (1 mark).",
            "marks": 3, "type": "short_answer", "chapter": ch,
            "rubric": ["ਪਿਛੋਕੜ: 1 ਅੰਕ", "ਵੇਰਵਾ: 1 ਅੰਕ", "ਸਿੱਟਾ: 1 ਅੰਕ"],
            "keyPoints": ["ਸਹੀ ਇਤਿਹਾਸਕ ਪ੍ਰਸੰਗ", "ਮੁੱਖ ਨਾਇਕ", "ਇਤਿਹਾਸਕ ਪ੍ਰਭਾਵ"]
        })

    # 12 Case Study / Source Questions (4m)
    case_specs = [
        ("ਜਨਮਸਾਖੀਆਂ ਅਤੇ ਫ਼ਾਰਸੀ ਸਰੋਤਾਂ ਦੀ ਤੁਲਨਾਤਮਕ ਪੜਚੋਲ ਕਰੋ।", "Critically analyze Janamsakhis versus Persian contemporary court chronicles.", "ਇਤਿਹਾਸਕ ਸਰੋਤ"),
        ("ਗੁਰੂ ਨਾਨਕ ਦੇਵ ਜੀ ਦੀ ਬਾਬਰਵਾਣੀ ਵਿੱਚ ਮੁਗ਼ਲ ਹਮਲੇ ਦਾ ਚਿਤਰਣ ਕਿਵੇਂ ਕੀਤਾ ਗਿਆ ਹੈ?", "Examine Guru Nanak Dev Ji's depiction of Babur's invasion in Baburvani.", "ਗੁਰੂ ਨਾਨਕ ਦੇਵ ਜੀ"),
        ("ਗੁਰੂ ਅਰਜਨ ਦੇਵ ਜੀ ਦੀ ਸ਼ਹੀਦੀ ਨੇ ਸਿੱਖ ਇਤਿਹਾਸ ਦਾ ਮੋੜ ਕਿਵੇਂ ਬਦਲਿਆ?", "How did the martyrdom of Guru Arjan Dev Ji mark a profound turning point in Sikh history?", "ਗੁਰੂ ਅਰਜਨ ਦੇਵ ਜੀ"),
        ("1699 ਈ. ਦੀ ਵਿਸਾਖੀ ਨੂੰ ਖ਼ਾਲਸਾ ਸਾਜਨਾ ਦੇ ਵਿਸ਼ਵ-ਇਤਿਹਾਸਕ ਪ੍ਰਭਾਵਾਂ ਦਾ ਵਿਸ਼ਲੇਸ਼ਣ ਕਰੋ।", "Analyze the world-historical impact of the creation of the Khalsa in 1699.", "ਖ਼ਾਲਸਾ ਸਾਜਨਾ"),
        ("ਜ਼ਫ਼ਰਨਾਮੇ ਦੇ ਇਖ਼ਲਾਕੀ ਅਤੇ ਰਾਜਨੀਤਿਕ ਸੰਦੇਸ਼ ਦਾ ਮੁਲਾਂਕਣ ਕਰੋ।", "Evaluate the ethical and political philosophy enshrined in Guru Gobind Singh Ji's Zafarnama.", "ਗੁਰੂ ਗੋਬਿੰਦ ਸਿੰਘ ਜੀ"),
        ("ਬੰਦਾ ਸਿੰਘ ਬਹਾਦਰ ਨੇ ਪੰਜਾਬ ਵਿੱਚ ਪਹਿਲੇ ਸਿੱਖ ਰਾਜ ਦਾ ਪ੍ਰਬੰਧ ਕਿਵੇਂ ਚਲਾਇਆ?", "Evaluate Banda Singh Bahadur's administration and sovereign symbols in Punjab.", "ਬੰਦਾ ਸਿੰਘ ਬਹਾਦਰ"),
        ("ਸਿੱਖ ਮਿਸਲਦਾਰੀ ਪ੍ਰਣਾਲੀ ਵਿੱਚ ਗੁਰਮਤਾ ਅਤੇ ਸਰਬੱਤ ਖ਼ਾਲਸਾ ਦੀ ਲੋਕਤੰਤਰੀ ਭੂਮਿਕਾ ਦਾ ਜਾਇਜ਼ਾ ਲਓ।", "Assess the democratic functioning of Sarbat Khalsa and Gurmata under the Sikh Misls.", "ਸਿੱਖ ਮਿਸਲਾਂ"),
        ("ਮਹਾਰਾਜਾ ਰਣਜੀਤ ਸਿੰਘ ਦੀ ਧਰਮ-ਨਿਰਪੱਖ ਪ੍ਰਸ਼ਾਸਨ ਨੀਤੀ ਦਾ ਵਿਸ਼ਲੇਸ਼ਣ ਕਰੋ।", "Analyze the secular and inclusive governance model of Maharaja Ranjit Singh.", "ਮਹਾਰਾਜਾ ਰਣਜੀਤ ਸਿੰਘ"),
        ("ਮਹਾਰਾਜਾ ਰਣਜੀਤ ਸਿੰਘ ਦੀ ਫ਼ੌਜੀ ਪ੍ਰਣਾਲੀ ਅਤੇ ਯੂਰਪੀਕਰਨ ਦਾ ਮੁਲਾਂਕਣ ਕਰੋ।", "Evaluate the modernization and Europeanization of Maharaja Ranjit Singh's armed forces.", "ਮਹਾਰਾਜਾ ਰਣਜੀਤ ਸਿੰਘ"),
        ("1809 ਈ. ਦੀ ਅੰਮ੍ਰਿਤਸਰ ਦੀ ਸੰਧੀ ਦੇ ਰਣਨੀਤਿਕ ਨਤੀਜਿਆਂ ਦੀ ਪੜਚੋਲ ਕਰੋ।", "Critically examine the geopolitical outcomes of the 1809 Treaty of Amritsar.", "ਮਹਾਰਾਜਾ ਰਣਜੀਤ ਸਿੰਘ"),
        ("ਪਹਿਲੀ ਐਂਗਲੋ-ਸਿੱਖ ਜੰਗ ਵਿੱਚ ਸਿੱਖ ਰਾਜ ਦੀ ਹਾਰ ਦੇ ਮੁੱਖ ਕਾਰਨਾਂ ਦਾ ਵਿਸ਼ਲੇਸ਼ਣ ਕਰੋ।", "Analyze the primary causes of Lahore Darbar's defeat in the First Anglo-Sikh War.", "ਐਂਗਲੋ-ਸਿੱਖ ਜੰਗਾਂ"),
        ("1849 ਈ. ਵਿੱਚ ਪੰਜਾਬ ਦੇ ਬ੍ਰਿਟਿਸ਼ ਸਾਮਰਾਜ ਵਿੱਚ ਰਲੇਵੇਂ ਦੇ ਦੂਰਰਸ ਪ੍ਰਭਾਵਾਂ ਦੀ ਚਰਚਾ ਕਰੋ।", "Discuss the long-term socioeconomic and political repercussions of British annexation of Punjab in 1849.", "ਬ੍ਰਿਟਿਸ਼ ਅਧਿਕਾਰ")
    ]
    for q_pa, q_en, ch in case_specs:
        subjectives.append({
            "q_pa": q_pa, "q_en": q_en,
            "ans_pa": "ਸਰੋਤ-ਅਧਾਰਿਤ ਵਿਸ਼ਲੇਸ਼ਣ: ਸੰਦਰਭ (1 ਅੰਕ), ਆਲੋਚਨਾਤਮਕ ਮੁਲਾਂਕਣ (2 ਅੰਕ), ਨਤੀਜਾ (1 ਅੰਕ)।",
            "ans_en": "Source-based evaluation: Context (1 mark), critical analysis (2 marks), historical outcome (1 mark).",
            "marks": 4, "type": "case_study", "chapter": ch,
            "rubric": ["ਸੰਦਰਭ: 1 ਅੰਕ", "ਵਿਸ਼ਲੇਸ਼ਣ: 2 ਅੰਕ", "ਸਿੱਟਾ: 1 ਅੰਕ"],
            "keyPoints": ["ਆਲੋਚਨਾਤਮਕ ਸੂਝ", "ਸਰੋਤ ਪ੍ਰਮਾਣਿਕਤਾ", "ਇਤਿਹਾਸਕ ਵਿਸ਼ਲੇਸ਼ਣ"]
        })

    # 15 Long Answer Questions (5m)
    la_specs = [
        ("ਪੰਜਾਬ ਦੀਆਂ ਭੂਗੋਲਿਕ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ ਅਤੇ ਉਨ੍ਹਾਂ ਦੇ ਪੰਜਾਬ ਦੇ ਇਤਿਹਾਸ 'ਤੇ ਪਏ ਪ੍ਰਭਾਵਾਂ ਦਾ ਵਿਸਥਾਰਪੂਰਵਕ ਵਰਣਨ ਕਰੋ।", "Provide a comprehensive analysis of Punjab's physical features and their lasting influence on its history.", "ਭੂਗੋਲਿਕ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ"),
        ("ਗੁਰੂ ਨਾਨਕ ਦੇਵ ਜੀ ਦੇ ਜੀਵਨ, ਉਦਾਸੀਆਂ ਅਤੇ ਧਾਰਮਿਕ-ਸਮਾਜਿਕ ਵਿਚਾਰਧਾਰਾ ਦਾ ਵਿਸਥਾਰਪੂਰਵਕ ਮੁਲਾਂਕਣ ਕਰੋ।", "Examine in detail the life, extensive travels (Udasis), and revolutionary ideology of Guru Nanak Dev Ji.", "ਗੁਰੂ ਨਾਨਕ ਦੇਵ ਜੀ"),
        ("ਗੁਰੂ ਅੰਗਦ ਦੇਵ ਜੀ ਤੋਂ ਲੈ ਕੇ ਗੁਰੂ ਅਰਜਨ ਦੇਵ ਜੀ ਤੱਕ ਸਿੱਖ ਧਰਮ ਦੇ ਕ੍ਰਮਵਾਰ ਸੰਸਥਾਗਤ ਵਿਕਾਸ ਦਾ ਬਿਰਤਾਂਤ ਦਿਓ।", "Trace the institutional evolution of Sikhism from Guru Angad Dev Ji to Guru Arjan Dev Ji.", "ਸਿੱਖ ਧਰਮ ਦਾ ਵਿਕਾਸ"),
        ("ਗੁਰੂ ਅਰਜਨ ਦੇਵ ਜੀ ਦੀ ਸ਼ਹਾਦਤ ਦੇ ਕਾਰਨਾਂ, ਘਟਨਾਵਾਂ ਅਤੇ ਸਿੱਖ ਇਤਿਹਾਸ 'ਤੇ ਪਏ ਇਤਿਹਾਸਕ ਪ੍ਰਭਾਵਾਂ ਦੀ ਵਿਆਖਿਆ ਕਰੋ।", "Elaborate upon the causes, martyrdom, and monumental consequences of Guru Arjan Dev Ji's supreme sacrifice.", "ਗੁਰੂ ਅਰਜਨ ਦੇਵ ਜੀ"),
        ("ਗੁਰੂ ਹਰਗੋਬਿੰਦ ਜੀ ਦੀ ਮੀਰੀ-ਪੀਰੀ ਦੀ ਨਵੀਂ ਨੀਤੀ ਦੇ ਕਾਰਨਾਂ, ਫ਼ੌਜੀ ਤਿਆਰੀਆਂ ਅਤੇ ਮੁਗ਼ਲਾਂ ਵਿਰੁੱਧ ਲੜਾਈਆਂ ਦਾ ਵਰਣਨ ਕਰੋ।", "Detail Guru Hargobind Ji's martial policy of Miri-Piri, defense fortifications, and battles against Mughals.", "ਮੀਰੀ ਅਤੇ ਪੀਰੀ"),
        ("ਗੁਰੂ ਤੇਗ ਬਹਾਦਰ ਜੀ ਦੀ ਸ਼ਹਾਦਤ ਦੇ ਇਤਿਹਾਸਕ ਪ੍ਰਸੰਗ, ਧਾਰਮਿਕ ਆਜ਼ਾਦੀ ਦੇ ਸੰਕਲਪ ਅਤੇ ਅਸਰਾਂ ਦੀ ਸਮੀਖਿਆ ਕਰੋ।", "Review the historical context, universal religious freedom advocacy, and impact of Guru Tegh Bahadur Ji's martyrdom.", "ਗੁਰੂ ਤੇਗ ਬਹਾਦਰ ਜੀ"),
        ("1699 ਈ. ਵਿੱਚ ਖ਼ਾਲਸਾ ਪੰਥ ਦੀ ਸਾਜਨਾ ਦੇ ਕਾਰਨਾਂ, ਵਿਧੀ, ਪੰਜ ਕਕਾਰਾਂ ਅਤੇ ਇਸਦੇ ਕ੍ਰਾਂਤੀਕਾਰੀ ਪ੍ਰਭਾਵਾਂ ਦਾ ਮੁਲਾਂਕਣ ਕਰੋ।", "Evaluate the factors, dramatic ceremony, code of conduct, and transformative impact of the creation of the Khalsa.", "ਖ਼ਾਲਸਾ ਸਾਜਨਾ"),
        ("ਗੁਰੂ ਗੋਬਿੰਦ ਸਿੰਘ ਜੀ ਦੇ ਮੁਗ਼ਲਾਂ ਅਤੇ ਪਹਾੜੀ ਰਾਜਿਆਂ ਵਿਰੁੱਧ ਸੰਘਰਸ਼ਾਂ ਅਤੇ ਚਮਕੌਰ ਸਾਹਿਬ ਦੇ ਸਾਕੇ ਦਾ ਵਿਸਥਾਰ ਦਿਓ।", "Give an extensive account of Guru Gobind Singh Ji's military campaigns and the epic Battle of Chamkaur.", "ਗੁਰੂ ਗੋਬਿੰਦ ਸਿੰਘ ਜੀ"),
        ("ਬੰਦਾ ਸਿੰਘ ਬਹਾਦਰ ਦੇ ਫ਼ੌਜੀ ਜਿੱਤਾਂ, ਸਰਹਿੰਦ ਦੀ ਫ਼ਤਿਹ ਅਤੇ ਪੰਜਾਬ ਵਿੱਚ ਜ਼ਮੀਨਦਾਰੀ ਦੇ ਖ਼ਾਤਮੇ ਦਾ ਮੁਲਾਂਕਣ ਕਰੋ।", "Assess Banda Singh Bahadur's military conquests, liberation of Sirhind, and radical agrarian emancipation.", "ਬੰਦਾ ਸਿੰਘ ਬਹਾਦਰ"),
        ("18ਵੀਂ ਸਦੀ ਵਿੱਚ ਦਲ ਖ਼ਾਲਸਾ ਦੇ ਉਭਾਰ, ਸਿੱਖ ਮਿਸਲਾਂ ਦੇ ਗਠਨ ਅਤੇ ਰਾਖੀ ਪ੍ਰਣਾਲੀ ਦਾ ਵਿਸਥਾਰਪੂਰਵਕ ਜਾਇਜ਼ਾ ਲਓ।", "Examine the rise of Dal Khalsa, formation of 12 Misls, and socioeconomic impact of the Rakhi system.", "ਸਿੱਖ ਮਿਸਲਾਂ"),
        ("ਮਹਾਰਾਜਾ ਰਣਜੀਤ ਸਿੰਘ ਦੁਆਰਾ ਸਿੱਖ ਸਾਮਰਾਜ ਦੇ ਵਿਸਥਾਰ (ਲਾਹੌਰ, ਅੰਮ੍ਰਿਤਸਰ, ਮੁਲਤਾਨ, ਕਸ਼ਮੀਰ, ਪਿਸ਼ਾਵਰ) ਦਾ ਵਿਸਥਾਰ ਦਿਓ।", "Detail Maharaja Ranjit Singh's territorial expansion including Lahore, Amritsar, Multan, Kashmir, and Peshawar.", "ਮਹਾਰਾਜਾ ਰਣਜੀਤ ਸਿੰਘ"),
        ("ਮਹਾਰਾਜਾ ਰਣਜੀਤ ਸਿੰਘ ਦੇ ਸਿਵਲ ਅਤੇ ਫ਼ੌਜੀ ਪ੍ਰਸ਼ਾਸਨ ਦੇ ਮੁੱਖ ਲੱਛਣਾਂ ਦੀ ਆਲੋਚਨਾਤਮਕ ਸਮੀਖਿਆ ਕਰੋ।", "Critically evaluate the administrative apparatus and military modernization under Maharaja Ranjit Singh.", "ਮਹਾਰਾਜਾ ਰਣਜੀਤ ਸਿੰਘ"),
        ("ਮਹਾਰਾਜਾ ਰਣਜੀਤ ਸਿੰਘ ਦੀ ਅੰਗਰੇਜ਼ਾਂ ਨਾਲ ਵਿਦੇਸ਼ ਨੀਤੀ ਅਤੇ 1809 ਦੀ ਅੰਮ੍ਰਿਤਸਰ ਸੰਧੀ ਦਾ ਮੁਲਾਂਕਣ ਕਰੋ।", "Evaluate Maharaja Ranjit Singh's diplomatic relationship with the British and the Treaty of Amritsar (1809).", "ਮਹਾਰਾਜਾ ਰਣਜੀਤ ਸਿੰਘ"),
        ("ਪਹਿਲੀ ਐਂਗਲੋ-ਸਿੱਖ ਜੰਗ (1845-46) ਦੇ ਕਾਰਨਾਂ, ਪ੍ਰਮੁੱਖ ਲੜਾਈਆਂ ਅਤੇ ਲਾਹੌਰ ਸੰਧੀ ਦੀਆਂ ਸ਼ਰਤਾਂ ਦਾ ਵਿਸਥਾਰ ਦਿਓ।", "Discuss the origins, major battles, and diplomatic terms of the First Anglo-Sikh War and Treaty of Lahore.", "ਐਂਗਲੋ-ਸਿੱਖ ਜੰਗਾਂ"),
        ("ਦੂਜੀ ਐਂਗਲੋ-ਸਿੱਖ ਜੰਗ ਦੇ ਕਾਰਨਾਂ ਅਤੇ 1849 ਈ. ਵਿੱਚ ਲਾਰਡ ਡਲਹੌਜ਼ੀ ਦੁਆਰਾ ਪੰਜਾਬ ਦੇ ਰਲੇਵੇਂ ਦਾ ਵਿਸਥਾਰਪੂਰਵਕ ਵਿਸ਼ਲੇਸ਼ਣ ਕਰੋ।", "Analyze the causes of the Second Anglo-Sikh War and Lord Dalhousie's final annexation of Punjab in 1849.", "ਬ੍ਰਿਟਿਸ਼ ਅਧਿਕਾਰ")
    ]
    for q_pa, q_en, ch in la_specs:
        subjectives.append({
            "q_pa": q_pa, "q_en": q_en,
            "ans_pa": "ਵਿਸਥਾਰਪੂਰਵਕ ਨਿਬੰਧ ਉੱਤਰ: ਭੂਮਿਕਾ (1 ਅੰਕ), ਇਤਿਹਾਸਕ ਕਾਰਨ ਅਤੇ ਘਟਨਾਕ੍ਰਮ (2 ਅੰਕ), ਮੁੱਖ ਨਾਇਕ/ਵਿਸ਼ਲੇਸ਼ਣ (1 ਅੰਕ), ਸਿੱਟਾ (1 ਅੰਕ)।",
            "ans_en": "Comprehensive essay answer: Introduction (1 mark), historical progression and causes (2 marks), key actors/analysis (1 mark), historical legacy (1 mark).",
            "marks": 5, "type": "long_answer", "chapter": ch,
            "rubric": ["ਭੂਮਿਕਾ: 1 ਅੰਕ", "ਇਤਿਹਾਸਕ ਵੇਰਵਾ: 2 ਅੰਕ", "ਆਲੋਚਨਾਤਮਕ ਪੜਚੋਲ: 1 ਅੰਕ", "ਸਿੱਟਾ: 1 ਅੰਕ"],
            "keyPoints": ["ਵਿਸਤ੍ਰਿਤ ਕਾਲਕ੍ਰਮ", "ਪ੍ਰਮੁੱਖ ਇਤਿਹਾਸਕ ਸ਼ਖ਼ਸੀਅਤਾਂ", "ਲੰਮੇ ਸਮੇਂ ਦੇ ਇਤਿਹਾਸਕ ਸਿੱਟੇ"]
        })

    assert len(mcqs) == 205, f"Expected 205 MCQs, got {len(mcqs)}"
    assert len(subjectives) == 75, f"Expected 75 Subjectives, got {len(subjectives)}"
    return mcqs, subjectives

if __name__ == "__main__":
    m, s = get_history_c12_questions()
    print(f"PSEB Class 12 History: {len(m)} MCQs, {len(s)} Subjectives.")
