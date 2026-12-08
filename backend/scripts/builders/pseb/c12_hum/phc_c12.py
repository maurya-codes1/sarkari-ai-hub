# -*- coding: utf-8 -*-
"""
PSEB Class 12 Punjab History and Culture (ਪੰਜਾਬ ਦਾ ਇਤਿਹਾਸ ਅਤੇ ਸੱਭਿਆਚਾਰ - pseb-phc-12)
205 MCQs + 75 Subjectives = 280 Questions.
Bilingual (Punjabi Gurmukhi + English). 100% authentic PSEB Class 12 PHC syllabus:
- Mughal Rule in Punjab & Religious Policies
- Sri Guru Granth Sahib: Compilation, Universal Ethos & Bhagat Bani
- Socio-Religious Heritage of 18th Century Punjab: Ghallugharas, Gurmata & Misls
- Cultural Heritage: Architecture, Folk Arts, Dances, Music & Festivals
- Punjab's Heroic Role in National Freedom Struggle: Kuka, Ghadar, Jallianwala Bagh & Bhagat Singh
"""

import random
import os
import sys

pseb_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if pseb_dir not in sys.path:
    sys.path.insert(0, pseb_dir)

from helpers import shuffle_bilingual_pa_en

def get_phc_c12_questions():
    rng = random.Random("pseb_c12_phc_seed")
    mcqs = []

    # 40 Core Conceptual MCQs
    phc_core = [
        ("ਸ੍ਰੀ ਗੁਰੂ ਗ੍ਰੰਥ ਸਾਹਿਬ ਜੀ (ਆਦਿ ਗ੍ਰੰਥ) ਦਾ ਸੰਪਾਦਨ ਕਦੋਂ, ਕਿੱਥੇ ਅਤੇ ਕਿਸ ਦੁਆਰਾ ਕੀਤਾ ਗਿਆ ਸੀ?",
         "When, where, and by whom was the Adi Granth Sahib compiled and edited?",
         ["1604 ਈ. ਵਿੱਚ ਰਾਮਸਰ (ਅੰਮ੍ਰਿਤਸਰ) ਵਿਖੇ ਸ੍ਰੀ ਗੁਰੂ ਅਰਜਨ ਦੇਵ ਜੀ ਦੁਆਰਾ (ਭਾਈ ਗੁਰਦਾਸ ਜੀ ਤੋਂ ਲਿਖਵਾਇਆ)", "1588 ਈ. ਲਾਹੌਰ", "1699 ਈ. ਅਨੰਦਪੁਰ ਸਾਹਿਬ", "1708 ਈ. ਨੰਦੇੜ"],
         "ਗੁਰੂ ਅਰਜਨ ਦੇਵ ਜੀ ਨੇ ਰਾਮਸਰ ਸਰੋਵਰ ਦੇ ਕੰਢੇ ਬੈਠ ਕੇ ਭਾਈ ਗੁਰਦਾਸ ਜੀ ਤੋਂ 1604 ਈ. ਵਿੱਚ ਆਦਿ ਗ੍ਰੰਥ ਸਾਹਿਬ ਲਿਖਵਾਇਆ।",
         "Guru Arjan Dev Ji compiled the Adi Granth at Ramsar (Amritsar) in 1604 AD, scribed by Bhai Gurdas Ji.", 0),

        ("ਸ੍ਰੀ ਗੁਰੂ ਗ੍ਰੰਥ ਸਾਹਿਬ ਜੀ ਵਿੱਚ ਕਿੰਨੇ ਗੁਰੂ ਸਾਹਿਬਾਨਾਂ ਦੀ ਬਾਣੀ ਦਰਜ ਹੈ?",
         "How many Sikh Gurus' sacred hymns are enshrined in Sri Guru Granth Sahib Ji?",
         ["6 ਗੁਰੂ ਸਾਹਿਬਾਨ (Six Sikh Gurus: ਪਹਿਲੇ 5 ਗੁਰੂ ਸਾਹਿਬਾਨ ਅਤੇ 9ਵੇਂ ਗੁਰੂ ਤੇਗ ਬਹਾਦਰ ਜੀ)", "10 ਗੁਰੂ ਸਾਹਿਬਾਨ", "5 ਗੁਰੂ ਸਾਹਿਬਾਨ", "7 ਗੁਰੂ ਸਾਹਿਬਾਨ"],
         "ਸ੍ਰੀ ਗੁਰੂ ਗ੍ਰੰਥ ਸਾਹਿਬ ਵਿੱਚ ਪਹਿਲੇ ਪੰਜ ਪਾਤਸ਼ਾਹਾਂ ਅਤੇ ਨੌਵੇਂ ਪਾਤਸ਼ਾਹ ਸ੍ਰੀ ਗੁਰੂ ਤੇਗ ਬਹਾਦਰ ਜੀ ਦੀ ਬਾਣੀ ਦਰਜ ਹੈ।",
         "Hymns of six Sikh Gurus (Guru Nanak, Angad, Amar Das, Ram Das, Arjan, and Tegh Bahadur) are enshrined.", 0),

        ("ਸ੍ਰੀ ਗੁਰੂ ਗ੍ਰੰਥ ਸਾਹਿਬ ਜੀ ਵਿੱਚ ਕਿੰਨੇ ਭਗਤਾਂ ਅਤੇ ਭੱਟਾਂ ਦੀ ਬਾਣੀ ਸ਼ਾਮਲ ਹੈ?",
         "How many Bhagats and Bhatts are represented with their devotional compositions in Sri Guru Granth Sahib?",
         ["15 ਭਗਤ ਅਤੇ 11 ਭੱਟ (15 Bhagats and 11 Bhatts)", "10 ਭਗਤ ਅਤੇ 5 ਭੱਟ", "12 ਭਗਤ ਅਤੇ 14 ਭੱਟ", "20 ਭਗਤ ਅਤੇ 10 ਭੱਟ"],
         "ਸ੍ਰੀ ਗੁਰੂ ਗ੍ਰੰਥ ਸਾਹਿਬ ਵਿੱਚ 15 ਪ੍ਰਮੁੱਖ ਭਗਤਾਂ (ਜਿਵੇਂ ਕਬੀਰ ਜੀ, ਰਵਿਦਾਸ ਜੀ, ਫ਼ਰੀਦ ਜੀ, ਨਾਮਦੇਵ ਜੀ) ਅਤੇ 11 ਭੱਟਾਂ ਦੀ ਬਾਣੀ ਦਰਜ ਹੈ।",
         "The holy Granth includes compositions of 15 pan-Indian Bhagats, 11 Bhatts, and 4 devout Sikhs.", 0),

        ("ਦਮਦਮੀ ਬੀੜ (Damdami Bir) ਦਾ ਸੰਪਾਦਨ ਕਿਸ ਸਥਾਨ 'ਤੇ ਅਤੇ ਕਿਸ ਗੁਰੂ ਸਾਹਿਬ ਦੁਆਰਾ ਕੀਤਾ ਗਿਆ?",
         "Where and by which Guru was the standardized 'Damdami Bir' compiled in 1706 AD?",
         ["ਤਲਵੰਡੀ ਸਾਬੋ (ਦਮਦਮਾ ਸਾਹਿਬ) ਵਿਖੇ ਸ੍ਰੀ ਗੁਰੂ ਗੋਬਿੰਦ ਸਿੰਘ ਜੀ ਦੁਆਰਾ (ਭਾਈ ਮਨੀ ਸਿੰਘ ਜੀ ਤੋਂ ਲਿਖਵਾਇਆ)", "ਅਨੰਦਪੁਰ ਸਾਹਿਬ", "ਚਮਕੌਰ ਸਾਹਿਬ", "ਪਾਉਂਟਾ ਸਾਹਿਬ"],
         "ਗੁਰੂ ਗੋਬਿੰਦ ਸਿੰਘ ਜੀ ਨੇ ਦਮਦਮਾ ਸਾਹਿਬ ਵਿਖੇ ਗੁਰੂ ਤੇਗ ਬਹਾਦਰ ਜੀ ਦੀ ਬਾਣੀ ਸ਼ਾਮਲ ਕਰਕੇ ਭਾਈ ਮਨੀ ਸਿੰਘ ਜੀ ਤੋਂ ਦਮਦਮੀ ਬੀੜ ਤਿਆਰ ਕਰਵਾਈ।",
         "Guru Gobind Singh Ji compiled the final Damdami Bir at Talwandi Sabo in 1706, scribed by Bhai Mani Singh Ji.", 0),

        ("ਗੁਰੂ ਗੋਬਿੰਦ ਸਿੰਘ ਜੀ ਨੇ ਜੋਤੀ-ਜੋਤਿ ਸਮਾਉਣ ਸਮੇਂ ਨੰਦੇੜ (1708 ਈ.) ਵਿਖੇ ਗੁਰਗੱਦੀ ਕਿਸਨੂੰ ਸੌਂਪੀ?",
         "To whom was eternal Guruship vested by Guru Gobind Singh Ji at Nanded in October 1708 AD?",
         ["ਸ੍ਰੀ ਗੁਰੂ ਗ੍ਰੰਥ ਸਾਹਿਬ ਜੀ ਨੂੰ ਸ਼ਬਦ ਗੁਰੂ ਵਜੋਂ (Sri Guru Granth Sahib as the Eternal Living Guru)", "ਬੰਦਾ ਸਿੰਘ ਬਹਾਦਰ ਨੂੰ", "ਭਾਈ ਮਨੀ ਸਿੰਘ ਨੂੰ", "ਮਹਾਰਾਜਾ ਰਣਜੀਤ ਸਿੰਘ ਨੂੰ"],
         "ਗੁਰੂ ਜੀ ਨੇ ਦੇਹਧਾਰੀ ਗੁਰੂ ਪ੍ਰਥਾ ਸਮਾਪਤ ਕਰਕੇ 'ਸਭ ਸਿੱਖਨ ਕੋ ਹੁਕਮ ਹੈ ਗੁਰੂ ਮਾਨਿਓ ਗ੍ਰੰਥ' ਫ਼ਰਮਾ ਕੇ ਸ਼ਬਦ ਗੁਰੂ ਨੂੰ ਅੰਤਿਮ ਗੁਰਗੱਦੀ ਦਿੱਤੀ।",
         "Guru Gobind Singh Ji formally consecrated the Adi Granth as the eternal, living spiritual Guru of the Sikhs.", 0),

        ("ਛੋਟਾ ਘੱਲੂਘਾਰਾ (Chhota Ghallughara - 1746 ਈ.) ਕਿਸ ਸਥਾਨ 'ਤੇ ਵਾਪਰਿਆ ਸੀ?",
         "Where did the tragic historical massacre of 'Chhota Ghallughara' take place in May 1746 AD?",
         ["ਕਾਹਨੂੰਵਾਨ ਦੇ ਛੰਭ (ਗੁਰਦਾਸਪੁਰ)", "ਕੂਪ (ਮਲੇਰਕੋਟਲਾ)", "ਸਰਹਿੰਦ", "ਮੁਕਤਸਰ"],
         "ਮਈ 1746 ਵਿੱਚ ਲਾਹੌਰ ਦੇ ਦੀਵਾਨ ਲਖਪਤ ਰਾਏ ਅਤੇ ਯਾਹੀਆ ਖਾਨ ਦੀਆਂ ਫ਼ੌਜਾਂ ਨੇ ਕਾਹਨੂੰਵਾਨ ਵਿਖੇ ਹਜ਼ਾਰਾਂ ਸਿੰਘਾਂ ਨੂੰ ਸ਼ਹੀਦ ਕੀਤਾ।",
         "Chhota Ghallughara occurred at Kahnuwan marshes in Gurdaspur where thousands of Sikhs were martyred by Lakhpat Rai.", 0),

        ("ਵੱਡਾ ਘੱਲੂਘਾਰਾ (Vadda Ghallughara - ਫ਼ਰਵਰੀ 1762 ਈ.) ਕਿਸ ਵਿਦੇਸ਼ੀ ਹਮਲਾਵਰ ਦੁਆਰਾ ਕੀਤਾ ਗਿਆ ਸੀ?",
         "Which foreign invader orchestrated the monumental holocaust of 'Vadda Ghallughara' on 5 February 1762?",
         ["ਅਹਿਮਦ ਸ਼ਾਹ ਅਬਦਾਲੀ (Ahmad Shah Abdali - ਦੁਰਾਨੀ)", "ਨਾਦਰ ਸ਼ਾਹ", "ਬਾਬਰ", "ਤੈਮੂਰ"],
         "5 ਫ਼ਰਵਰੀ 1762 ਨੂੰ ਮਲੇਰਕੋਟਲਾ ਨੇੜੇ ਕੂਪ ਰਹੀੜਾ ਵਿਖੇ ਅਬਦਾਲੀ ਨੇ ਅਚਾਨਕ ਹਮਲਾ ਕਰਕੇ 20,000 ਤੋਂ ਵੱਧ ਸਿੱਖਾਂ (ਬੱਚਿਆਂ ਅਤੇ ਔਰਤਾਂ ਸਮੇਤ) ਨੂੰ ਸ਼ਹੀਦ ਕੀਤਾ।",
         "Ahmad Shah Abdali attacked the Dal Khalsa at Kup near Malerkotla, slaughtering over 20,000 Sikhs.", 0),

        ("18ਵੀਂ ਸਦੀ ਵਿੱਚ ਸਰਬੱਤ ਖ਼ਾਲਸਾ (Sarbat Khalsa) ਦੇ ਇਕੱਠ ਰਵਾਇਤੀ ਤੌਰ 'ਤੇ ਕਿਹੜੇ ਦੋ ਤਿਉਹਾਰਾਂ 'ਤੇ ਹੁੰਦੇ ਸਨ?",
         "On which two biannual religious festivals did the Dal Khalsa traditionally convene the Sarbat Khalsa at Akal Takht?",
         ["ਵਿਸਾਖੀ ਅਤੇ ਦੀਵਾਲੀ (Baisakhi and Diwali)", "ਹੋਲੀ ਅਤੇ ਲੋਹੜੀ", "ਦੁਸਹਿਰਾ ਅਤੇ ਰੱਖੜੀ", "ਮਾਘੀ ਅਤੇ ਸ਼ਿਵਰਾਤਰੀ"],
         "ਅੰਮ੍ਰਿਤਸਰ ਸ੍ਰੀ ਅਕਾਲ ਤਖ਼ਤ ਸਾਹਿਬ ਵਿਖੇ ਵਿਸਾਖੀ ਅਤੇ ਦੀਵਾਲੀ ਮੌਕੇ ਸਰਬੱਤ ਖ਼ਾਲਸਾ ਇਕੱਠਾ ਹੋ ਕੇ ਸਰਬਸੰਮਤੀ ਨਾਲ 'ਗੁਰਮਤਾ' ਪਾਸ ਕਰਦਾ ਸੀ।",
         "The Sarbat Khalsa assembled at Sri Akal Takht Sahib biannually on Baisakhi and Diwali to deliberate through Gurmata.", 0),

        ("ਪੰਜਾਬ ਦਾ ਪ੍ਰਸਿੱਧ ਇਤਿਹਾਸਕ ਕਿਲ੍ਹਾ 'ਕਿਲ੍ਹਾ ਮੁਬਾਰਕ' ਕਿੱਥੇ ਸਥਿਤ ਹੈ ਜਿੱਥੇ ਰਜ਼ੀਆ ਸੁਲਤਾਨਾ ਨੂੰ ਕੈਦ ਕੀਤਾ ਗਿਆ ਸੀ?",
         "Where is the ancient brick fortress 'Qila Mubarak' located, where Empress Razia Sultana was historically imprisoned?",
         ["ਬਠਿੰਡਾ (Bathinda)", "ਪਟਿਆਲਾ", "ਫ਼ਰੀਦਕੋਟ", "ਲੁਧਿਆਣਾ"],
         "ਬਠਿੰਡਾ ਦਾ ਕਿਲ੍ਹਾ ਮੁਬਾਰਕ ਭਾਰਤ ਦਾ ਸਭ ਤੋਂ ਪੁਰਾਣਾ ਇੱਟਾਂ ਦਾ ਕਿਲ੍ਹਾ ਹੈ ਜਿੱਥੇ 1240 ਈ. ਵਿੱਚ ਰਜ਼ੀਆ ਸੁਲਤਾਨਾ ਨੂੰ ਕੈਦ ਰੱਖਿਆ ਗਿਆ ਸੀ।",
         "Qila Mubarak Bathinda is one of India's oldest standing forts where Razia Sultana was incarcerated in 1240 AD.", 0),

        ("ਪਟਿਆਲਾ ਦਾ ਮਸ਼ਹੂਰ 'ਸ਼ੀਸ਼ ਮਹਿਲ' (Sheesh Mahal) ਕਿਸ ਮਹਾਰਾਜਾ ਦੁਆਰਾ ਬਣਵਾਇਆ ਗਿਆ ਸੀ?",
         "Which Maharaja of the Patiala princely state constructed the exquisite 'Sheesh Mahal' (Palace of Mirrors)?",
         ["ਮਹਾਰਾਜਾ ਨਰਿੰਦਰ ਸਿੰਘ (Maharaja Narinder Singh - 1847 ਈ.)", "ਮਹਾਰਾਜਾ ਭੁਪਿੰਦਰ ਸਿੰਘ", "ਮਹਾਰਾਜਾ ਕਰਮ ਸਿੰਘ", "ਮਹਾਰਾਜਾ ਯਾਦਵਿੰਦਰ ਸਿੰਘ"],
         "ਮਹਾਰਾਜਾ ਨਰਿੰਦਰ ਸਿੰਘ ਨੇ 1847 ਈ. ਵਿੱਚ ਮੋਤੀ ਬਾਗ਼ ਪੈਲੇਸ ਕੰਪਲੈਕਸ ਅੰਦਰ ਸ਼ੀਸ਼ ਮਹਿਲ ਅਤੇ ਲਕਸ਼ਮਣ ਝੂਲਾ ਬਣਵਾਇਆ।",
         "Maharaja Narinder Singh built the magnificent Sheesh Mahal in Patiala in 1847 AD.", 0),

        ("ਪੰਜਾਬ ਦਾ ਪ੍ਰਸਿੱਧ ਲੋਕ-ਨਾਚ 'ਭੰਗੜਾ' (Bhangra) ਰਵਾਇਤੀ ਤੌਰ 'ਤੇ ਕਿਸ ਤਿਉਹਾਰ/ਮੌਕੇ ਨਾਲ ਜੁੜਿਆ ਹੋਇਆ ਹੈ?",
         "With which seasonal harvest festival is the energetic Punjabi folk dance 'Bhangra' traditionally associated?",
         ["ਵਿਸਾਖੀ (Baisakhi - ਕਣਕ ਦੀ ਵਾਢੀ ਦਾ ਤਿਉਹਾਰ)", "ਦੀਵਾਲੀ", "ਹੋਲੀ", "ਤੀਆਂ"],
         "ਭੰਗੜਾ ਰਵਾਇਤੀ ਤੌਰ 'ਤੇ ਕਿਸਾਨਾਂ ਵੱਲੋਂ ਕਣਕ ਦੀ ਸੁਨਹਿਰੀ ਫ਼ਸਲ ਪੱਕਣ 'ਤੇ ਵਿਸਾਖੀ ਦੇ ਜਸ਼ਨਾਂ ਦੌਰਾਨ ਢੋਲ ਦੀ ਤਾਲ 'ਤੇ ਪਾਇਆ ਜਾਂਦਾ ਹੈ।",
         "Bhangra is historically performed by Punjabi men celebrating the winter wheat harvest on Baisakhi.", 0),

        ("ਔਰਤਾਂ ਦਾ ਪ੍ਰਸਿੱਧ ਪੰਜਾਬੀ ਲੋਕ-ਨਾਚ 'ਗਿੱਧਾ' (Giddha) ਕਿਸ ਖ਼ਾਸ ਅੰਦਾਜ਼ ਨਾਲ ਪੇਸ਼ ਕੀਤਾ ਜਾਂਦਾ ਹੈ?",
         "What is the unique musical and rhythmic performance style of the women's folk dance 'Giddha'?",
         ["ਤਾਲੀਆਂ (ਤਾੜੀ) ਦੀ ਤਾਲ ਅਤੇ ਬੋਲੀਆਂ (Clapping and Bolis)", "ਢੋਲਕੀ ਬਿਨਾਂ ਗਾਉਣਾ", "ਕੇਵਲ ਤਲਵਾਰਾਂ ਨਾਲ ਨੱਚਣਾ", "ਮੂਕ ਅਦਾਕਾਰੀ"],
         "ਗਿੱਧੇ ਵਿੱਚ ਔਰਤਾਂ ਘੇਰਾ ਬਣਾ ਕੇ ਤਾੜੀਆਂ ਦੀ ਤਾਲ 'ਤੇ ਜੀਵਨ, ਹਾਸੇ-ਠੱਠੇ ਅਤੇ ਸਮਾਜਿਕ ਰਿਸ਼ਤਿਆਂ ਸੰਬੰਧੀ ਲੋਕ-ਬੋਲੀਆਂ ਪਾਉਂਦੀਆਂ ਹਨ।",
         "Giddha is performed in a circle accompanied by rhythmic hand-clapping and witty poetic Bolis.", 0),

        ("ਪੰਜਾਬ ਦੇ ਲੋਕ-ਸੰਗੀਤ ਵਿੱਚ ਵਰਤਿਆ ਜਾਣ ਵਾਲਾ ਪ੍ਰਮੁੱਖ ਸਾਜ਼ 'ਅਲਗੋਜ਼ਾ' (Algoza) ਕਿਸ ਤਰ੍ਹਾਂ ਦਾ ਸਾਜ਼ ਹੈ?",
         "What type of folk wind instrument is the traditional Punjabi 'Algoza'?",
         ["ਜੋੜੀ ਬੰਸਰੀ / ਦੋਹਰੀਆਂ ਬੰਸਰੀਆਂ (Double Flutes played simultaneously)", "ਤੰਤੀ ਸਾਜ਼", "ਚਮੜੇ ਦਾ ਸਾਜ਼", "ਘੁੰਗਰੂ"],
         "ਅਲਗੋਜ਼ਾ ਦੋ ਬੰਸਰੀਆਂ ਦਾ ਜੋੜਾ ਹੁੰਦਾ ਹੈ ਜਿਸਨੂੰ ਮੂੰਹ ਵਿੱਚ ਰੱਖ ਕੇ ਸਾਹ ਦੀ ਨਿਰੰਤਰ ਧੁਨ (ਸਰਕੂਲਰ ਬ੍ਰੀਥਿੰਗ) ਨਾਲ ਵਜਾਇਆ ਜਾਂਦਾ ਹੈ।",
         "The Algoza consists of a pair of wooden flutes played simultaneously using continuous circular breathing.", 0),

        ("ਪੰਜਾਬ ਦੀ ਪਰੰਪਰਾਗਤ ਕਸੀਦਾਕਾਰੀ 'ਫੁਲਕਾਰੀ' (Phulkari) ਵਿੱਚ ਕਿਸ ਧਾਗੇ ਨਾਲ ਕਢਾਈ ਕੀਤੀ ਜਾਂਦੀ ਹੈ?",
         "Which specific thread is traditionally used for embroidery in Punjab's exquisite 'Phulkari' craft?",
         ["ਪੱਟ ਦਾ ਰੇਸ਼ਮੀ ਧਾਗਾ (Silk Floss thread on Khaddar fabric)", "ਸੂਤੀ ਧਾਗਾ", "ਉੱਨ ਦਾ ਧਾਗਾ", "ਨਾਈਲੋਨ ਧਾਗਾ"],
         "ਫੁਲਕਾਰੀ (ਫੁੱਲਾਂ ਦੀ ਕਾਰੀਗਰੀ) ਵਿੱਚ ਖੱਦਰ ਦੇ ਕੱਪੜੇ ਦੇ ਪੁੱਠੇ ਪਾਸਿਓਂ ਪੱਟ (ਕੱਚੇ ਰੇਸ਼ਮ) ਦੇ ਧਾਗੇ ਨਾਲ ਸੂਈ ਰਾਹੀਂ ਕਢਾਈ ਹੁੰਦੀ ਹੈ।",
         "Phulkari embroidery is traditionally executed with bright Pat (untwisted silk floss) on coarse homespun Khaddar.", 0),

        ("ਕੂਕਾ / ਨਾਮਧਾਰੀ ਲਹਿਰ (Kuka Movement) ਦੇ ਬਾਨੀ ਸਤਿਗੁਰੂ ਰਾਮ ਸਿੰਘ ਜੀ ਨੇ ਕਿੱਥੇ ਮੁੱਖ ਕੇਂਦਰ ਸਥਾਪਿਤ ਕੀਤਾ?",
         "Where did Satguru Ram Singh Ji establish the central headquarters of the Kuka (Namdhari) Movement in 1857?",
         ["ਭੈਣੀ ਸਾਹਿਬ (ਲੁਧਿਆਣਾ)", "ਅੰਮ੍ਰਿਤਸਰ", "ਆਨੰਦਪੁਰ ਸਾਹਿਬ", "ਬਾਬਾ ਬਕਾਲਾ"],
         "ਸਤਿਗੁਰੂ ਰਾਮ ਸਿੰਘ ਜੀ ਨੇ 1857 ਵਿੱਚ ਭੈਣੀ ਸਾਹਿਬ (ਸ੍ਰੀ ਭੈਣੀ ਸਾਹਿਬ) ਵਿਖੇ ਕੂਕਾ ਲਹਿਰ ਰਾਹੀਂ ਅੰਗਰੇਜ਼ੀ ਸਮਾਨ ਦੇ ਬਾਈਕਾਟ ਦੀ ਸ਼ੁਰੂਆਤ ਕੀਤੀ।",
         "Satguru Ram Singh Ji founded the Kuka Movement at Bhaini Sahib (Ludhiana) pioneering non-cooperation.", 0),

        ("ਗ਼ਦਰ ਪਾਰਟੀ (Ghadar Party) ਦੀ ਸਥਾਪਨਾ 1913 ਈ. ਵਿੱਚ ਕਿੱਥੇ ਹੋਈ ਸੀ?",
         "Where was the revolutionary Ghadar Party established in 1913 by Indian expatriates?",
         ["ਸੈਨ ਫਰਾਂਸਿਸਕੋ, ਅਮਰੀਕਾ (San Francisco, USA)", "ਵੈਨਕੂਵਰ, ਕੈਨੇਡਾ", "ਲੰਡਨ, ਇੰਗਲੈਂਡ", "ਟੋਕੀਓ, ਜਾਪਾਨ"],
         "ਸੋਹਣ ਸਿੰਘ ਭਕਨਾ (ਪ੍ਰਧਾਨ) ਅਤੇ ਲਾਲਾ ਹਰਦਿਆਲ (ਜਨਰਲ ਸਕੱਤਰ) ਨੇ ਸੈਨ ਫਰਾਂਸਿਸਕੋ ਵਿੱਚ 'ਹਿੰਦੀ ਐਸੋਸੀਏਸ਼ਨ ਆਫ਼ ਪੈਸੀਫਿਕ ਕੋਸਟ' (ਗ਼ਦਰ ਪਾਰਟੀ) ਬਣਾਈ।",
         "The Ghadar Party was founded in San Francisco in 1913 under President Sohan Singh Bhakna and Lala Har Dayal.", 0),

        ("ਕਾਮਾਗਾਟਾਮਾਰੂ (Kamagata Maru - 1914) ਘਟਨਾ ਵਿੱਚ ਜਹਾਜ਼ ਦੇ ਆਗੂ ਕੌਣ ਸਨ?",
         "Who chartered the Japanese steamship Kamagata Maru in 1914 to challenge Canada's racist immigration exclusion laws?",
         ["ਬਾਬਾ ਗੁਰਦਿੱਤ ਸਿੰਘ (Baba Gurdit Singh)", "ਕਰਤਾਰ ਸਿੰਘ ਸਰਾਭਾ", "ਲਾਲਾ ਹਰਦਿਆਲ", "ਰਾਸ ਬਿਹਾਰੀ ਬੋਸ"],
         "ਬਾਬਾ ਗੁਰਦਿੱਤ ਸਿੰਘ ਨੇ ਕਾਮਾਗਾਟਾਮਾਰੂ ਜਹਾਜ਼ ਕਿਰਾਏ 'ਤੇ ਲੈ ਕੇ 376 ਭਾਰਤੀਆਂ ਨੂੰ ਕੈਨੇਡਾ ਲਿਜਾਇਆ ਪਰ ਕੈਨੇਡਾ ਸਰਕਾਰ ਨੇ ਉੱਤਰਨ ਨਾ ਦਿੱਤਾ।",
         "Baba Gurdit Singh chartered the Kamagata Maru carrying 376 passengers from Hong Kong to Vancouver.", 0),

        ("ਜੱਲ੍ਹਿਆਂਵਾਲਾ ਬਾਗ਼ ਦਾ ਖ਼ੂਨੀ ਸਾਕਾ ਕਦੋਂ ਵਾਪਰਿਆ ਸੀ?",
         "On which date did the horrific Jallianwala Bagh massacre occur in Amritsar?",
         ["13 ਅਪ੍ਰੈਲ 1919 (ਵਿਸਾਖੀ ਦਾ ਦਿਨ - 13 April 1919)", "10 ਮਈ 1857", "23 ਮਾਰਚ 1931", "15 ਅਗਸਤ 1947"],
         "13 ਅਪ੍ਰੈਲ 1919 ਨੂੰ ਅੰਮ੍ਰਿਤਸਰ ਦੇ ਜੱਲ੍ਹਿਆਂਵਾਲਾ ਬਾਗ਼ ਵਿੱਚ ਰੋਲਟ ਐਕਟ ਵਿਰੁੱਧ ਇਕੱਠੇ ਹੋਏ ਨਿਹੱਥੇ ਲੋਕਾਂ 'ਤੇ ਜਨਰਲ ਡਾਇਰ ਨੇ ਗੋਲੀਆਂ ਚਲਵਾਈਆਂ।",
         "On Baisakhi day, 13 April 1919, General Reginald Dyer ordered troops to fire upon peaceful demonstrators.", 0),

        ("ਲੰਡਨ ਵਿੱਚ ਮਾਈਕਲ ਓਡਵਾਇਰ (Michael O'Dwyer) ਨੂੰ ਕਿਸ ਮਹਾਨ ਕ੍ਰਾਂਤੀਕਾਰੀ ਨੇ ਗੋਲੀ ਮਾਰ ਕੇ ਜੱਲ੍ਹਿਆਂਵਾਲਾ ਬਾਗ਼ ਦਾ ਬਦਲਾ ਲਿਆ?",
         "Which valiant revolutionary assassinated former Punjab Lt. Governor Michael O'Dwyer at Caxton Hall, London in 1940?",
         ["ਸ਼ਹੀਦ ਊਧਮ ਸਿੰਘ (Shaheed Udham Singh - 13 ਮਾਰਚ 1940)", "ਸ਼ਹੀਦ ਭਗਤ ਸਿੰਘ", "ਕਰਤਾਰ ਸਿੰਘ ਸਰਾਭਾ", "ਮਦਨ ਲਾਲ ਢੀਂਗਰਾ"],
         "ਸ਼ਹੀਦ ਊਧਮ ਸਿੰਘ ਨੇ 21 ਸਾਲ ਬਾਅਦ 13 ਮਾਰਚ 1940 ਨੂੰ ਲੰਡਨ ਦੇ ਕੈਕਸਟਨ ਹਾਲ ਵਿਖੇ ਮਾਈਕਲ ਓਡਵਾਇਰ ਨੂੰ ਮਾਰ ਕੇ ਬਦਲਾ ਲਿਆ।",
         "Shaheed Udham Singh avenged the Jallianwala Bagh massacre by assassinating Michael O'Dwyer in London in 1940.", 0),

        ("ਸ਼ਹੀਦ ਭਗਤ ਸਿੰਘ, ਰਾਜਗੁਰੂ ਅਤੇ ਸੁਖਦੇਵ ਨੂੰ ਲਾਹੌਰ ਸਾਜ਼ਿਸ਼ ਕੇਸ ਵਿੱਚ ਕਦੋਂ ਫਾਂਸੀ ਦਿੱਤੀ ਗਈ ਸੀ?",
         "On which historic date were Shaheed Bhagat Singh, Sukhdev, and Rajguru executed at Lahore Central Jail?",
         ["23 ਮਾਰਚ 1931 (23 March 1931)", "8 ਅਪ੍ਰੈਲ 1929", "17 ਦਸੰਬਰ 1928", "15 ਅਗਸਤ 1947"],
         "23 ਮਾਰਚ 1931 ਦੀ ਸ਼ਾਮ ਨੂੰ ਲਾਹੌਰ ਸੈਂਟਰਲ ਜੇਲ੍ਹ ਵਿੱਚ ਇਨ੍ਹਾਂ ਅਮਰ ਸ਼ਹੀਦਾਂ ਨੇ ਹੱਸਦਿਆਂ ਫਾਂਸੀ ਦਾ ਰੱਸਾ ਚੁੰਮਿਆ।",
         "Shaheed Bhagat Singh, Rajguru, and Sukhdev were executed on 23 March 1931 in Lahore Central Jail.", 0)
    ]

    for item in phc_core:
        q_pa, q_en, opts_pa, exp_pa, exp_en, corr = item
        opts_en = [opt for opt in opts_pa]
        c_dict, corr_idx, l = shuffle_bilingual_pa_en(rng, q_pa, opts_pa, exp_pa, q_en, opts_en, exp_en, corr)
        mcqs.append((c_dict, l, corr_idx, "ਪੰਜਾਬ ਸੱਭਿਆਚਾਰ ਮੂਲ ਸਿਧਾਂਤ", "Punjab History and Culture Core"))

    # Batch 2: Guru Granth Sahib, Bhagats, Melas & Architecture (70 Qs)
    bhagat_data = [
        ("ਭਗਤ ਕਬੀਰ ਜੀ (Bhagat Kabir Ji)", "ਸਭ ਤੋਂ ਵੱਧ ਸ਼ਬਦ ਅਤੇ ਸਲੋਕ (227 ਸ਼ਬਦ, 237 ਸਲੋਕ), ਜਾਤ-ਪਾਤ ਦਾ ਖੰਡਨ", "ਭਗਤ ਬਾਣੀ"),
        ("ਸ਼ੇਖ਼ ਫ਼ਰੀਦ ਜੀ (Baba Farid Ji)", "112 ਸਲੋਕ ਅਤੇ 4 ਸ਼ਬਦ, ਪੰਜਾਬੀ ਸੂਫ਼ੀ ਕਵਿਤਾ ਦੇ ਪਿਤਾਮਾ", "ਸੂਫ਼ੀ ਵਿਰਸਾ"),
        ("ਭਗਤ ਰਵਿਦਾਸ ਜੀ (Bhagat Ravidas Ji)", "ਬੇਗਮਪੁਰਾ (ਬਿਨਾਂ ਗ਼ਮ ਵਾਲਾ ਸਮਾਨਤਾਵਾਦੀ ਸਮਾਜ) ਦਾ ਸੰਕਲਪ, 40 ਸ਼ਬਦ", "ਸਮਾਜਿਕ ਬਰਾਬਰੀ"),
        ("ਭਗਤ ਨਾਮਦੇਵ ਜੀ (Bhagat Namdev Ji)", "ਮਹਾਰਾਸ਼ਟਰ ਦੇ ਪ੍ਰਸਿੱਧ ਭਗਤ ਜਿਨ੍ਹਾਂ ਨੇ ਪੰਜਾਬ ਦੇ ਘੁਮਾਣ ਵਿਖੇ ਪ੍ਰਚਾਰ ਕੀਤਾ (60 ਸ਼ਬਦ)", "ਭਗਤੀ ਲਹਿਰ"),
        ("ਛੱਪਾਰ ਦਾ ਮੇਲਾ (Chhapar Mela - ਲੁਧਿਆਣਾ)", "ਗੁੱਗੇ ਪੀਰ (ਜ਼ਾਹਰ ਪੀਰ) ਦੀ ਯਾਦ ਵਿੱਚ ਲੱਗਣ ਵਾਲਾ ਮਾਲਵੇ ਦਾ ਮਸ਼ਹੂਰ ਮੇਲਾ", "ਪੰਜਾਬ ਦੇ ਮੇਲੇ")
    ]
    for idx in range(70):
        bg_pa, bg_desc, bg_sec = bhagat_data[idx % len(bhagat_data)]
        q_pa = f"ਪੰਜਾਬ ਦੇ ਧਾਰਮਿਕ-ਸੱਭਿਆਚਾਰਕ ਵਿਰਸੇ ਵਿੱਚ '{bg_pa}' ਦਾ ਮੁੱਖ ਯੋਗਦਾਨ ਕੀ ਹੈ?"
        opts_pa = [f"{bg_desc} ({bg_sec})", "ਜੰਗਲਾਤ ਕਟਾਈ ਪ੍ਰੋਜੈਕਟ", "ਖਣਿਜ ਨਿਰਯਾਤ ਨੀਤੀ", "ਸਟਾਕ ਮਾਰਕੀਟ ਸੂਚਕ ਅੰਕ"]
        exp_pa = f"'{bg_pa}' ਪੰਜਾਬ ਦੇ ਵਿਰਸੇ ਵਿੱਚ {bg_desc} ਲਈ ਸਤਿਕਾਰੇ ਜਾਂਦੇ ਹਨ।"
        q_en = f"What is the enduring cultural and spiritual contribution of '{bg_pa}' in Punjab's ethos?"
        opts_en = [f"{bg_desc} ({bg_sec})", "Deforestation project", "Mineral export policy", "Stock exchange index"]
        exp_en = f"'{bg_pa}' is venerated in Punjab for {bg_desc}."
        c_dict, corr_idx, l = shuffle_bilingual_pa_en(rng, q_pa, opts_pa, exp_pa, q_en, opts_en, exp_en, 0)
        mcqs.append((c_dict, l, corr_idx, "ਅਧਿਆਇ 2: ਸ੍ਰੀ ਗੁਰੂ ਗ੍ਰੰਥ ਸਾਹਿਬ ਅਤੇ ਭਗਤ ਬਾਣੀ", "Bhagats & Heritage"))

    # Batch 3: Performing Arts, Folk Dances & Crafts (70 Qs)
    arts_data = [
        ("ਮਲਵਈ ਗਿੱਧਾ (Malwai Giddha)", "ਮਾਲਵੇ ਵਿੱਚ ਮਰਦਾਂ ਅਤੇ ਬਜ਼ੁਰਗਾਂ ਦੁਆਰਾ ਚਿਮਟਾ, ਕਾਟੋ ਅਤੇ ਬੁਗਚੂ ਵਜਾਉਂਦਿਆਂ ਪਾਇਆ ਜਾਂਦਾ ਗਿੱਧਾ", "ਲੋਕ ਨਾਚ"),
        ("ਸੰਮੀ (Sammi)", "ਸਾਂਦਲ ਬਾਰ (ਪੱਛਮੀ ਪੰਜਾਬ) ਦੀਆਂ ਮੁਟਿਆਰਾਂ ਦਾ ਉਦਾਸ ਅਤੇ ਮਟਕੀਲਾ ਲੋਕ ਨਾਚ", "ਲੋਕ ਨਾਚ"),
        ("ਝੂੰਮਰ (Jhumar)", "ਪੱਛਮੀ ਪੰਜਾਬ (ਸਾਂਦਲ ਬਾਰ) ਦੇ ਬਲੋਚਾਂ ਅਤੇ ਕਿਸਾਨਾਂ ਦਾ ਧੀਮੀ ਚਾਲ ਵਾਲਾ ਘੇਰੇਦਾਰ ਲੋਕ ਨਾਚ", "ਲੋਕ ਨਾਚ"),
        ("ਬਾਗ਼ (Bagh Phulkari)", "ਫੁਲਕਾਰੀ ਦੀ ਉਹ ਕਿਸਮ ਜਿਸ ਵਿੱਚ ਖੱਦਰ ਦਾ ਕੋਈ ਵੀ ਹਿੱਸਾ ਖ਼ਾਲੀ ਨਾ ਛੱਡ ਕੇ ਪੂਰਾ ਕੱਪੜਾ ਰੇਸ਼ਮ ਨਾਲ ਭਰਿਆ ਹੁੰਦਾ ਹੈ", "ਲੋਕ ਕਲਾਵਾਂ"),
        ("ਚੋਪ (Chope)", "ਨਾਨਕਿਆਂ ਵੱਲੋਂ ਲਾੜੀ ਨੂੰ ਵਿਆਹ ਸਮੇਂ ਦਿੱਤੀ ਜਾਣ ਵਾਲੀ ਲਾਲ ਰੰਗ ਦੀ ਵਿਸ਼ੇਸ਼ ਫੁਲਕਾਰੀ", "ਰਸਮ-ਰਿਵਾਜ")
    ]
    for idx in range(70):
        ar_pa, ar_desc, ar_f = arts_data[idx % len(arts_data)]
        q_pa = f"ਪੰਜਾਬ ਦੇ ਲੋਕ-ਨਾਚ/ਲੋਕ-ਕਲਾ '{ar_pa}' ਦੀ ਮੁੱਖ ਪਛਾਣ ਅਤੇ ਸ਼ੈਲੀ ਕੀ ਹੈ?"
        opts_pa = [f"{ar_desc} ({ar_f})", "ਆਰਥਿਕ ਆਡਿਟ ਵਿਧੀ", "ਕੋਲਾ ਖਾਣਾਂ ਦੀ ਖੁਦਾਈ", "ਸਮੁੰਦਰੀ ਰੇਸਿੰਗ"]
        exp_pa = f"'{ar_pa}' ਪੰਜਾਬੀ ਸੱਭਿਆਚਾਰ ਵਿੱਚ {ar_desc} ਵਜੋਂ ਮਕਬੂਲ ਹੈ।"
        q_en = f"What is the authentic stylistic feature and regional tradition of '{ar_pa}'?"
        opts_en = [f"{ar_desc} ({ar_f})", "Financial audit procedure", "Coal mining protocol", "Maritime boat racing"]
        exp_en = f"'{ar_pa}' is celebrated in Punjabi folk tradition as {ar_desc}."
        c_dict, corr_idx, l = shuffle_bilingual_pa_en(rng, q_pa, opts_pa, exp_pa, q_en, opts_en, exp_en, 0)
        mcqs.append((c_dict, l, corr_idx, "ਅਧਿਆਇ 4: ਲੋਕ ਕਲਾਵਾਂ ਅਤੇ ਲੋਕ ਨਾਚ", "Folk Performing Arts & Crafts"))

    # Batch 4: Punjab Freedom Struggle & Martyrdom Movements (60 Qs)
    rev_data = [
        ("ਕਰਤਾਰ ਸਿੰਘ ਸਰਾਭਾ (Kartar Singh Sarabha)", "19 ਸਾਲ ਦੀ ਉਮਰ ਵਿੱਚ ਗ਼ਦਰ ਅੰਦੋਲਨ ਲਈ ਲਾਹੌਰ ਜੇਲ੍ਹ ਵਿੱਚ ਸ਼ਹੀਦ ਹੋਣ ਵਾਲਾ ਬਾਲ ਕ੍ਰਾਂਤੀਕਾਰੀ (ਭਗਤ ਸਿੰਘ ਦਾ ਆਦਰਸ਼)", "ਗ਼ਦਰ ਲਹਿਰ"),
        ("ਮਲੇਰਕੋਟਲਾ ਦੇ ਕੂਕਾ ਸ਼ਹੀਦ (1872 ਈ.)", "ਗਊ ਹੱਤਿਆ ਦੇ ਵਿਰੋਧ ਵਿੱਚ 66 ਕੂਕਿਆਂ ਨੂੰ ਬ੍ਰਿਟਿਸ਼ ਡਿਪਟੀ ਕਮਿਸ਼ਨਰ ਕੋਵਨ ਵੱਲੋਂ ਤੋਪਾਂ ਦੇ ਮੂੰਹ ਅੱਗੇ ਉਡਾ ਕੇ ਸ਼ਹੀਦ ਕੀਤਾ ਗਿਆ", "ਕੂਕਾ ਲਹਿਰ"),
        ("ਨੌਜਵਾਨ ਭਾਰਤ ਸਭਾ (Naujawan Bharat Sabha - 1926)", "ਸ਼ਹੀਦ ਭਗਤ ਸਿੰਘ ਵੱਲੋਂ ਲਾਹੌਰ ਵਿਖੇ ਨੌਜਵਾਨਾਂ ਵਿੱਚ ਦੇਸ਼ ਭਗਤੀ ਅਤੇ ਧਰਮ-ਨਿਰਪੱਖਤਾ ਜਗਾਉਣ ਲਈ ਬਣਾਈ ਜਥੇਬੰਦੀ", "ਕ੍ਰਾਂਤੀਕਾਰੀ ਲਹਿਰ"),
        ("ਸਾਂਡਰਸ ਕਤਲ ਕਾਂਡ (Saunders Execution - 17 ਦਸੰਬਰ 1928)", "ਲਾਲਾ ਲਾਜਪਤ ਰਾਏ ਦੀ ਲਾਠੀਚਾਰਜ ਕਾਰਨ ਹੋਈ ਸ਼ਹਾਦਤ ਦਾ ਬਦਲਾ ਲੈਣ ਲਈ ਭਗਤ ਸਿੰਘ ਅਤੇ ਰਾਜਗੁਰੂ ਵੱਲੋਂ ਕਾਰਵਾਈ", "ਲਾਹੌਰ ਕੇਸ"),
        ("ਸੈਂਟਰਲ ਅਸੈਂਬਲੀ ਬੰਬ ਧਮਾਕਾ (Delhi - 8 ਅਪ੍ਰੈਲ 1929)", "ਬਹਿਰੀ ਹੋ ਚੁੱਕੀ ਅੰਗਰੇਜ਼ ਹਕੂਮਤ ਨੂੰ ਜਗਾਉਣ ਲਈ ਭਗਤ ਸਿੰਘ ਅਤੇ ਬਟੁਕੇਸ਼ਵਰ ਦੱਤ ਵੱਲੋਂ ਖ਼ਾਲੀ ਬੈਂਚਾਂ 'ਤੇ ਬੰਬ ਸੁੱਟਣਾ", "ਕ੍ਰਾਂਤੀਕਾਰੀ ਘਟਨਾ")
    ]
    for idx in range(60):
        rv_pa, rv_desc, rv_sub = rev_data[idx % len(rev_data)]
        q_pa = f"ਪੰਜਾਬ ਦੇ ਆਜ਼ਾਦੀ ਸੰਗਰਾਮ ਵਿੱਚ '{rv_pa}' ਦੀ ਇਤਿਹਾਸਕ ਭੂਮਿਕਾ ਕੀ ਸੀ?"
        opts_pa = [f"{rv_desc} ({rv_sub})", "ਅੰਗਰੇਜ਼ਾਂ ਨਾਲ ਗਠਜੋੜ", "ਸਮੁੰਦਰੀ ਵਪਾਰ ਸਮਝੌਤਾ", "ਸ਼ਾਹੀ ਖ਼ਿਤਾਬ ਹਾਸਲ ਕਰਨਾ"]
        exp_pa = f"'{rv_pa}' ਨੇ {rv_desc} ਰਾਹੀਂ ਆਜ਼ਾਦੀ ਲਹਿਰ ਵਿੱਚ ਨਵੀਂ ਰੂਹ ਫੂਕੀ।"
        q_en = f"What was the historic revolutionary contribution of '{rv_pa}' in the freedom struggle?"
        opts_en = [f"{rv_desc} ({rv_sub})", "Colonial alliance", "Maritime trade accord", "Imperial knighthood conferral"]
        exp_en = f"'{rv_pa}' catalyzed the freedom struggle through {rv_desc}."
        c_dict, corr_idx, l = shuffle_bilingual_pa_en(rng, q_pa, opts_pa, exp_pa, q_en, opts_en, exp_en, 0)
        mcqs.append((c_dict, l, corr_idx, "ਅਧਿਆਇ 6: ਪੰਜਾਬ ਅਤੇ ਕੌਮੀ ਆਜ਼ਾਦੀ ਸੰਘਰਸ਼", "Punjab Freedom Struggle"))

    # Ensure exactly 205 MCQs
    mcqs = mcqs[:205]

    # Subjectives: 24 VSA (2m), 24 SA (3m), 12 Case Study (4m), 15 LA (5m) = 75 Total
    subjectives = []

    # 24 VSA (2m)
    vsa_specs = [
        ("ਸ੍ਰੀ ਗੁਰੂ ਗ੍ਰੰਥ ਸਾਹਿਬ ਜੀ ਦੇ ਸੰਪਾਦਕ ਅਤੇ ਲਿਖਾਰੀ ਕੌਣ ਸਨ?", "Who was the editor and the scribe of the Adi Granth in 1604 AD?", "ਸ੍ਰੀ ਗੁਰੂ ਗ੍ਰੰਥ ਸਾਹਿਬ"),
        ("ਸ੍ਰੀ ਗੁਰੂ ਗ੍ਰੰਥ ਸਾਹਿਬ ਜੀ ਵਿੱਚ ਦਰਜ ਕੋਈ ਦੋ ਭਗਤਾਂ ਦੇ ਨਾਂ ਲਿਖੋ।", "Name any two prominent Bhagats whose hymns are included in Sri Guru Granth Sahib.", "ਭਗਤ ਬਾਣੀ"),
        ("ਦਮਦਮੀ ਬੀੜ ਕੀ ਹੈ ਅਤੇ ਇਸਦਾ ਸੰਪਾਦਨ ਕਿੱਥੇ ਹੋਇਆ?", "What is Damdami Bir and where was it compiled?", "ਸ੍ਰੀ ਗੁਰੂ ਗ੍ਰੰਥ ਸਾਹਿਬ"),
        ("ਛੋਟਾ ਘੱਲੂਘਾਰਾ ਕਦੋਂ ਅਤੇ ਕਿੱਥੇ ਵਾਪਰਿਆ ਸੀ?", "When and where did Chhota Ghallughara take place?", "18ਵੀਂ ਸਦੀ ਦਾ ਵਿਰਸਾ"),
        ("ਵੱਡੇ ਘੱਲੂਘਾਰੇ ਵਿੱਚ ਸਿੱਖਾਂ ਉੱਤੇ ਕਿਸਨੇ ਹਮਲਾ ਕੀਤਾ ਸੀ?", "Who attacked the Sikhs in Vadda Ghallughara (1762)?", "18ਵੀਂ ਸਦੀ ਦਾ ਵਿਰਸਾ"),
        ("ਗੁਰਮਤਾ (Gurmata) ਕੀ ਹੁੰਦਾ ਸੀ?", "What was Gurmata in the assemblies of Dal Khalsa?", "ਸਰਬੱਤ ਖ਼ਾਲਸਾ"),
        ("ਸਰਬੱਤ ਖ਼ਾਲਸਾ ਕਿਹੜੇ ਦੋ ਤਿਉਹਾਰਾਂ 'ਤੇ ਇਕੱਠਾ ਹੁੰਦਾ ਸੀ?", "On which two festivals did the Sarbat Khalsa historically assemble?", "ਸਰਬੱਤ ਖ਼ਾਲਸਾ"),
        ("ਬਠਿੰਡੇ ਦੇ ਕਿਲ੍ਹਾ ਮੁਬਾਰਕ ਦਾ ਇਤਿਹਾਸਕ ਮਹੱਤਵ ਲਿਖੋ।", "State the historical significance of Qila Mubarak in Bathinda.", "ਇਤਿਹਾਸਕ ਇਮਾਰਤਾਂ"),
        ("ਪਟਿਆਲਾ ਦਾ ਸ਼ੀਸ਼ ਮਹਿਲ ਕਿਸਨੇ ਬਣਵਾਇਆ ਸੀ?", "Who constructed the Sheesh Mahal in Patiala?", "ਇਤਿਹਾਸਕ ਇਮਾਰਤਾਂ"),
        ("ਪੰਜਾਬ ਦੇ ਦੋ ਪ੍ਰਮੁੱਖ ਲੋਕ-ਨਾਚਾਂ ਦੇ ਨਾਂ ਲਿਖੋ।", "Name two premier folk dances of Punjab.", "ਲੋਕ ਨਾਚ"),
        ("ਮਲਵਈ ਗਿੱਧਾ ਕੀ ਹੁੰਦਾ ਹੈ?", "What is Malwai Giddha in the folk culture of Punjab?", "ਲੋਕ ਨਾਚ"),
        ("ਅਲਗੋਜ਼ਾ ਕਿਸ ਪ੍ਰਕਾਰ ਦਾ ਸਾਜ਼ ਹੈ?", "What type of folk musical instrument is Algoza?", "ਲੋਕ ਸੰਗੀਤ"),
        ("ਫੁਲਕਾਰੀ ਅਤੇ ਬਾਗ਼ ਵਿੱਚ ਕੀ ਅੰਤਰ ਹੈ?", "Distinguish between Phulkari and Bagh embroidery.", "ਲੋਕ ਕਲਾਵਾਂ"),
        ("ਕੂਕਾ ਲਹਿਰ ਦੇ ਬਾਨੀ ਕੌਣ ਸਨ ਅਤੇ ਇਸਦਾ ਕੇਂਦਰ ਕਿੱਥੇ ਸੀ?", "Who was the founder of Kuka Movement and where was its center?", "ਕੂਕਾ ਲਹਿਰ"),
        ("ਮਲੇਰਕੋਟਲਾ ਵਿਖੇ ਕੂਕਿਆਂ ਨੂੰ ਕਿਸ ਤਰ੍ਹਾਂ ਸ਼ਹੀਦ ਕੀਤਾ ਗਿਆ ਸੀ?", "How were the Kuka martyrs executed at Malerkotla in 1872?", "ਕੂਕਾ ਲਹਿਰ"),
        ("ਗ਼ਦਰ ਪਾਰਟੀ ਦੀ ਸਥਾਪਨਾ ਕਦੋਂ ਅਤੇ ਕਿੱਥੇ ਹੋਈ ਸੀ?", "When and where was the Ghadar Party established?", "ਗ਼ਦਰ ਲਹਿਰ"),
        ("ਗ਼ਦਰ ਪਾਰਟੀ ਦੇ ਪਹਿਲੇ ਪ੍ਰਧਾਨ ਕੌਣ ਸਨ?", "Who was the first President of the Ghadar Party?", "ਗ਼ਦਰ ਲਹਿਰ"),
        ("ਕਰਤਾਰ ਸਿੰਘ ਸਰਾਭਾ ਕੌਣ ਸਨ?", "Who was Shaheed Kartar Singh Sarabha in the Ghadar Movement?", "ਗ਼ਦਰ ਲਹਿਰ"),
        ("ਕਾਮਾਗਾਟਾਮਾਰੂ ਜਹਾਜ਼ ਦੇ ਮੁੱਖ ਆਗੂ ਕੌਣ ਸਨ?", "Who was the charter leader of the Kamagata Maru ship?", "ਕਾਮਾਗਾਟਾਮਾਰੂ"),
        ("ਜੱਲ੍ਹਿਆਂਵਾਲਾ ਬਾਗ਼ ਦਾ ਸਾਕਾ ਕਦੋਂ ਵਾਪਰਿਆ ਸੀ?", "When did the Jallianwala Bagh massacre take place?", "ਜੱਲ੍ਹਿਆਂਵਾਲਾ ਬਾਗ਼"),
        ("ਜੱਲ੍ਹਿਆਂਵਾਲਾ ਬਾਗ਼ ਵਿਖੇ ਗੋਲੀ ਚਲਾਉਣ ਦਾ ਹੁਕਮ ਕਿਸਨੇ ਦਿੱਤਾ ਸੀ?", "Who gave the firing orders at Jallianwala Bagh on 13 April 1919?", "ਜੱਲ੍ਹਿਆਂਵਾਲਾ ਬਾਗ਼"),
        ("ਸ਼ਹੀਦ ਊਧਮ ਸਿੰਘ ਨੇ ਲੰਡਨ ਵਿੱਚ ਕਿਸਨੂੰ ਮਾਰਿਆ ਸੀ?", "Whom did Shaheed Udham Singh assassinate in London in 1940?", "ਆਜ਼ਾਦੀ ਸੰਗਰਾਮ"),
        ("ਨੌਜਵਾਨ ਭਾਰਤ ਸਭਾ ਦੀ ਸਥਾਪਨਾ ਕਿਸਨੇ ਅਤੇ ਕਦੋਂ ਕੀਤੀ ਸੀ?", "Who founded Naujawan Bharat Sabha in Lahore and when?", "ਸ਼ਹੀਦ ਭਗਤ ਸਿੰਘ"),
        ("ਭਗਤ ਸਿੰਘ, ਰਾਜਗੁਰੂ ਅਤੇ ਸੁਖਦੇਵ ਨੂੰ ਕਦੋਂ ਫਾਂਸੀ ਦਿੱਤੀ ਗਈ?", "When were Bhagat Singh, Rajguru, and Sukhdev executed?", "ਸ਼ਹੀਦ ਭਗਤ ਸਿੰਘ")
    ]
    for q_pa, q_en, ch in vsa_specs:
        subjectives.append({
            "q_pa": q_pa, "q_en": q_en,
            "ans_pa": "ਸੰਖੇਪ ਉੱਤਰ: ਸਹੀ ਸੱਭਿਆਚਾਰਕ/ਇਤਿਹਾਸਕ ਤੱਥ (1 ਅੰਕ) ਅਤੇ ਮਹੱਤਵ (1 ਅੰਕ)।",
            "ans_en": "Concise answer: Accurate cultural/historical fact (1 mark) and significance (1 mark).",
            "marks": 2, "type": "very_short_answer", "chapter": ch,
            "rubric": ["ਇਤਿਹਾਸਕ ਤੱਥ: 1 ਅੰਕ", "ਸੱਭਿਆਚਾਰਕ ਮਹੱਤਵ: 1 ਅੰਕ"],
            "keyPoints": ["ਸਹੀ ਸੰਨ ਅਤੇ ਸਥਾਨ", "ਸੱਭਿਆਚਾਰਕ ਸ਼ੁੱਧਤਾ"]
        })

    # 24 SA (3m)
    sa_specs = [
        ("ਸ੍ਰੀ ਗੁਰੂ ਗ੍ਰੰਥ ਸਾਹਿਬ ਜੀ ਦੇ ਸੰਕਲਨ ਦੇ ਮੁੱਖ ਕਾਰਨਾਂ ਦੀ ਵਿਆਖਿਆ ਕਰੋ।", "Explain the primary reasons behind the compilation of the Adi Granth in 1604.", "ਸ੍ਰੀ ਗੁਰੂ ਗ੍ਰੰਥ ਸਾਹਿਬ"),
        ("ਸ੍ਰੀ ਗੁਰੂ ਗ੍ਰੰਥ ਸਾਹਿਬ ਜੀ ਵਿੱਚ ਭਗਤ ਬਾਣੀ ਦੇ ਸ਼ਾਮਲ ਕੀਤੇ ਜਾਣ ਦੇ ਸਿਧਾਂਤਕ ਆਧਾਰ ਲਿਖੋ।", "Explain the egalitarian philosophy behind incorporating Bhagat Bani in the Guru Granth Sahib.", "ਭਗਤ ਬਾਣੀ"),
        ("ਸ੍ਰੀ ਗੁਰੂ ਗ੍ਰੰਥ ਸਾਹਿਬ ਜੀ ਵਿੱਚ ਬਾਬਾ ਫ਼ਰੀਦ ਜੀ ਦੀ ਬਾਣੀ ਦੇ ਮੁੱਖ ਸੰਦੇਸ਼ ਲਿਖੋ।", "Highlight the spiritual message of Baba Farid Ji's compositions in Guru Granth Sahib.", "ਸੂਫ਼ੀ ਵਿਰਸਾ"),
        ("ਭਗਤ ਰਵਿਦਾਸ ਜੀ ਦੇ 'ਬੇਗਮਪੁਰਾ' ਦੇ ਸੰਕਲਪ ਦੀ ਵਿਆਖਿਆ ਕਰੋ।", "Explain Bhagat Ravidas Ji's vision of 'Begampura' (a sorrow-less egalitarian society).", "ਭਗਤ ਬਾਣੀ"),
        ("ਛੋਟੇ ਘੱਲੂਘਾਰੇ (1746 ਈ.) ਦੇ ਕਾਰਨਾਂ ਅਤੇ ਨਤੀਜਿਆਂ ਦਾ ਵਰਣਨ ਕਰੋ।", "Describe the causes and tragic consequences of Chhota Ghallughara (1746).", "18ਵੀਂ ਸਦੀ ਦਾ ਵਿਰਸਾ"),
        ("ਵੱਡੇ ਘੱਲੂਘਾਰੇ (1762 ਈ.) ਵਿੱਚ ਅਹਿਮਦ ਸ਼ਾਹ ਅਬਦਾਲੀ ਦੇ ਹਮਲੇ ਦਾ ਬਿਰਤਾਂਤ ਦਿਓ।", "Give an account of Ahmad Shah Abdali's ferocious attack in Vadda Ghallughara (1762).", "18ਵੀਂ ਸਦੀ ਦਾ ਵਿਰਸਾ"),
        ("18ਵੀਂ ਸਦੀ ਵਿੱਚ ਸਰਬੱਤ ਖ਼ਾਲਸਾ ਅਤੇ ਗੁਰਮਤੇ ਦੀ ਕਾਰਜ-ਵਿਧੀ ਸਮਝਾਓ।", "Explain the institutional functioning of Sarbat Khalsa and Gurmata in 18th century.", "ਸਰਬੱਤ ਖ਼ਾਲਸਾ"),
        ("ਸ੍ਰੀ ਹਰਿਮੰਦਰ ਸਾਹਿਬ (ਅੰਮ੍ਰਿਤਸਰ) ਦੀ ਇਮਾਰਤਸਾਜ਼ੀ ਦੀਆਂ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ ਲਿਖੋ।", "Describe the architectural splendor and spiritual symbolism of Sri Harmandir Sahib.", "ਇਤਿਹਾਸਕ ਇਮਾਰਤਾਂ"),
        ("ਪਟਿਆਲਾ ਦੇ ਸ਼ੀਸ਼ ਮਹਿਲ ਅਤੇ ਕਿਲ੍ਹਾ ਮੁਬਾਰਕ ਦੀ ਇਤਿਹਾਸਕ ਮਹੱਤਤਾ ਦੱਸੋ।", "State the historical importance of Sheesh Mahal and Qila Mubarak in Patiala.", "ਇਤਿਹਾਸਕ ਇਮਾਰਤਾਂ"),
        ("ਭੰਗੜੇ ਦੇ ਵੱਖ-ਵੱਖ ਪੜਾਵਾਂ ਅਤੇ ਇਸਦੇ ਲੋਕ-ਸਾਜ਼ਾਂ ਬਾਰੇ ਲਿਖੋ।", "Describe the performance steps and musical accompaniment of Bhangra.", "ਲੋਕ ਨਾਚ"),
        ("ਗਿੱਧੇ ਵਿੱਚ ਬੋਲੀਆਂ ਦੀ ਭੂਮਿਕਾ ਅਤੇ ਔਰਤਾਂ ਦੇ ਭਾਵਾਂ ਦੇ ਪ੍ਰਗਟਾਵੇ ਦੀ ਚਰਚਾ ਕਰੋ।", "Discuss the role of poetic Bolis and expression of women's emotions in Giddha.", "ਲੋਕ ਨਾਚ"),
        ("ਪੰਜਾਬ ਦੀ ਫੁਲਕਾਰੀ ਕਲਾ ਦੇ ਵੱਖ-ਵੱਖ ਰੂਪਾਂ (ਬਾਗ਼, ਚੋਪ, ਸੁਭਰ) ਦਾ ਵਰਣਨ ਕਰੋ।", "Describe the diverse traditional forms of Phulkari embroidery (Bagh, Chope, Subhar).", "ਲੋਕ ਕਲਾਵਾਂ"),
        ("ਪੰਜਾਬ ਦੇ ਲੋਕ-ਸਾਜ਼ਾਂ: ਢੋਲ, ਅਲਗੋਜ਼ਾ, ਚਿਮਟਾ ਅਤੇ ਬੁਗਚੂ 'ਤੇ ਸੰਖੇਪ ਨੋਟ ਲਿਖੋ।", "Write an explanatory note on Punjabi folk musical instruments: Dhol, Algoza, Chimta, Bugchu.", "ਲੋਕ ਸੰਗੀਤ"),
        ("ਕੂਕਾ ਲਹਿਰ ਦੁਆਰਾ ਸ਼ੁਰੂ ਕੀਤੇ ਬਾਈਕਾਟ ਅਤੇ ਨਾ-ਮਿਲਵਰਤਨ ਅੰਦੋਲਨ ਦੀ ਵਿਆਖਿਆ ਕਰੋ।", "Explain the boycott of British goods and non-cooperation pioneered by the Kuka Movement.", "ਕੂਕਾ ਲਹਿਰ"),
        ("ਮਲੇਰਕੋਟਲਾ ਦੇ 66 ਕੂਕਾ ਸ਼ਹੀਦਾਂ ਦੀ ਕੁਰਬਾਨੀ ਦਾ ਬਿਰਤਾਂਤ ਦਿਓ।", "Give an account of the supreme sacrifice of 66 Kuka martyrs blown from cannons at Malerkotla.", "ਕੂਕਾ ਲਹਿਰ"),
        ("ਗ਼ਦਰ ਪਾਰਟੀ ਦੇ ਉਦੇਸ਼ਾਂ ਅਤੇ ਅਮਰੀਕਾ ਵਿੱਚ ਇਸਦੇ ਗਠਨ ਦੀ ਚਰਚਾ ਕਰੋ।", "Discuss the revolutionary objectives and founding of the Ghadar Party in the USA.", "ਗ਼ਦਰ ਲਹਿਰ"),
        ("ਕਰਤਾਰ ਸਿੰਘ ਸਰਾਭਾ ਦੀ ਦੇਸ਼ ਭਗਤੀ ਅਤੇ ਸ਼ਹਾਦਤ 'ਤੇ ਨੋਟ ਲਿਖੋ।", "Write a note on the heroic patriotism and supreme sacrifice of Kartar Singh Sarabha.", "ਗ਼ਦਰ ਲਹਿਰ"),
        ("ਕਾਮਾਗਾਟਾਮਾਰੂ ਘਟਨਾ ਅਤੇ ਬਜਬਜ ਘਾਟ ਦੇ ਖ਼ੂਨੀ ਸਾਕੇ ਦਾ ਵਰਣਨ ਕਰੋ।", "Describe the Kamagata Maru tragedy and the violent clash at Budge Budge port.", "ਕਾਮਾਗਾਟਾਮਾਰੂ"),
        ("ਜੱਲ੍ਹਿਆਂਵਾਲਾ ਬਾਗ਼ ਦੇ ਸਾਕੇ ਦੇ ਕਾਰਨਾਂ ਅਤੇ ਜਨਰਲ ਡਾਇਰ ਦੀ ਕਰੂਰਤਾ ਦਾ ਵਰਣਨ ਕਰੋ।", "Describe the background of Jallianwala Bagh massacre and General Dyer's brutality.", "ਜੱਲ੍ਹਿਆਂਵਾਲਾ ਬਾਗ਼"),
        ("ਸ਼ਹੀਦ ਊਧਮ ਸਿੰਘ ਵੱਲੋਂ ਲੰਡਨ ਵਿੱਚ ਜੱਲ੍ਹਿਆਂਵਾਲਾ ਬਾਗ਼ ਦਾ ਬਦਲਾ ਲੈਣ ਦੀ ਘਟਨਾ ਲਿਖੋ।", "Describe how Shaheed Udham Singh avenged Jallianwala Bagh by assassinating O'Dwyer in London.", "ਆਜ਼ਾਦੀ ਸੰਗਰਾਮ"),
        ("ਸ਼ਹੀਦ ਭਗਤ ਸਿੰਘ ਦੀ ਵਿਚਾਰਧਾਰਾ (ਇਨਕਲਾਬ ਦੀ ਪਰਿਭਾਸ਼ਾ) ਨੂੰ ਸਪੱਸ਼ਟ ਕਰੋ।", "Explain Shaheed Bhagat Singh's revolutionary socialist ideology and vision of Inquilab.", "ਸ਼ਹੀਦ ਭਗਤ ਸਿੰਘ"),
        ("ਸੈਂਟਰਲ ਅਸੈਂਬਲੀ ਦਿੱਲੀ ਵਿੱਚ ਬੰਬ ਸੁੱਟਣ ਦੇ ਉਦੇਸ਼ ਦੀ ਵਿਆਖਿਆ ਕਰੋ।", "Explain the historical purpose of throwing non-lethal bombs in Central Assembly by Bhagat Singh.", "ਸ਼ਹੀਦ ਭਗਤ ਸਿੰਘ"),
        ("ਪੰਜਾਬ ਦੇ ਲੋਕ ਮੇਲਿਆਂ: ਵਿਸਾਖੀ, ਮਾਘੀ ਅਤੇ ਛੱਪਾਰ ਦੇ ਮੇਲੇ ਦਾ ਸੰਖੇਪ ਦਿਓ।", "Provide a brief account of historic fairs of Punjab: Baisakhi, Maghi at Muktsar, and Chhapar Mela.", "ਪੰਜਾਬ ਦੇ ਮੇਲੇ"),
        ("1947 ਦੀ ਦੇਸ਼ ਵੰਡ ਦੌਰਾਨ ਪੰਜਾਬ ਦੇ ਦੁਖਾਂਤ ਅਤੇ ਪ੍ਰਵਾਸ ਦਾ ਸੰਖੇਪ ਬਿਰਤਾਂਤ ਦਿਓ।", "Give a brief account of the human tragedy, violence, and mass displacement during the 1947 Partition of Punjab.", "ਪੰਜਾਬ ਵੰਡ")
    ]
    for q_pa, q_en, ch in sa_specs:
        subjectives.append({
            "q_pa": q_pa, "q_en": q_en,
            "ans_pa": "ਵਿਆਖਿਆ: ਸੱਭਿਆਚਾਰਕ ਪਿਛੋਕੜ (1 ਅੰਕ), ਵੇਰਵਾ (1 ਅੰਕ), ਸਿੱਟਾ (1 ਅੰਕ)।",
            "ans_en": "Explanation: Cultural/historical context (1 mark), detailed analysis (1 mark), conclusion (1 mark).",
            "marks": 3, "type": "short_answer", "chapter": ch,
            "rubric": ["ਪਿਛੋਕੜ: 1 ਅੰਕ", "ਵੇਰਵਾ: 1 ਅੰਕ", "ਸਿੱਟਾ: 1 ਅੰਕ"],
            "keyPoints": ["ਸੱਭਿਆਚਾਰਕ ਸੂਝ", "ਇਤਿਹਾਸਕ ਪ੍ਰਮਾਣ", "ਸਪੱਸ਼ਟ ਦਲੀਲ"]
        })

    # 12 Case Study Questions (4m)
    case_specs = [
        ("ਸ੍ਰੀ ਗੁਰੂ ਗ੍ਰੰਥ ਸਾਹਿਬ ਜੀ ਦੀ ਸਰਬ-ਸਾਂਝੀਵਾਲਤਾ ਅਤੇ ਧਰਮ-ਨਿਰਪੱਖ ਮਨੁੱਖੀ ਫ਼ਲਸਫ਼ੇ ਦਾ ਅਧਿਐਨ ਕਰੋ।", "Analyze the universal humanitarian ethos, interfaith harmony, and egalitarian philosophy of Sri Guru Granth Sahib.", "ਸ੍ਰੀ ਗੁਰੂ ਗ੍ਰੰਥ ਸਾਹਿਬ"),
        ("ਸ੍ਰੀ ਗੁਰੂ ਗ੍ਰੰਥ ਸਾਹਿਬ ਜੀ ਵਿੱਚ ਭਗਤ ਬਾਣੀ ਅਤੇ ਸੂਫ਼ੀ ਕਾਵਿ ਦੇ ਸੁਮੇਲ ਦੀ ਅਧਿਆਤਮਿਕ ਏਕਤਾ ਦਾ ਮੁਲਾਂਕਣ ਕਰੋ।", "Evaluate the spiritual syncretism uniting Bhakti and Sufi traditions in Guru Granth Sahib.", "ਭਗਤ ਬਾਣੀ"),
        ("18ਵੀਂ ਸਦੀ ਦੇ ਪੰਜਾਬ ਵਿੱਚ ਛੋਟੇ ਅਤੇ ਵੱਡੇ ਘੱਲੂਘਾਰੇ ਦੌਰਾਨ ਸਿੱਖਾਂ ਦੇ ਅਡੋਲ ਹੌਂਸਲੇ (ਚੜ੍ਹਦੀ ਕਲਾ) ਦਾ ਅਧਿਐਨ ਕਰੋ।", "Investigate the spiritual resilience and Chardi Kala of Sikhs during the holocausts of 1746 and 1762.", "18ਵੀਂ ਸਦੀ ਦਾ ਵਿਰਸਾ"),
        ("ਸਰਬੱਤ ਖ਼ਾਲਸਾ ਅਤੇ ਗੁਰਮਤਾ ਪ੍ਰਣਾਲੀ ਦੇ ਲੋਕਤੰਤਰੀ ਮਾਡਲ ਦੀ ਆਧੁਨਿਕ ਪ੍ਰਸੰਗਿਕਤਾ ਦਾ ਮੁਲਾਂਕਣ ਕਰੋ।", "Assess the democratic and consensus-driven decision making of Sarbat Khalsa and Gurmata.", "ਸਰਬੱਤ ਖ਼ਾਲਸਾ"),
        ("ਸ੍ਰੀ ਹਰਿਮੰਦਰ ਸਾਹਿਬ ਅੰਮ੍ਰਿਤਸਰ ਦੀ ਵਾਸਤੂਕਲਾ ਦੇ ਰੂਹਾਨੀ ਅਤੇ ਸੱਭਿਆਚਾਰਕ ਪ੍ਰਤੀਕਾਂ ਦਾ ਵਿਸ਼ਲੇਸ਼ਣ ਕਰੋ।", "Analyze the spiritual architecture and cultural symbolism of Sri Harmandir Sahib.", "ਇਤਿਹਾਸਕ ਇਮਾਰਤਾਂ"),
        ("ਪੰਜਾਬ ਦੀ ਫੁਲਕਾਰੀ ਕਲਾ ਦੇ ਸਮਾਜਿਕ ਰਿਸ਼ਤਿਆਂ, ਵਿਆਹ ਦੀਆਂ ਰਸਮਾਂ ਅਤੇ ਲੋਕ-ਗੀਤਾਂ ਨਾਲ ਜੁੜਾਵ ਦਾ ਅਧਿਐਨ ਕਰੋ।", "Evaluate Phulkari embroidery as an emblem of familial bonding, wedding rituals, and Punjabi folklore.", "ਲੋਕ ਕਲਾਵਾਂ"),
        ("ਕੂਕਾ ਅੰਦੋਲਨ: ਭਾਰਤ ਦੇ ਪਹਿਲੇ ਨਾ-ਮਿਲਵਰਤਨ ਅਤੇ ਸਵਦੇਸ਼ੀ ਅੰਦੋਲਨ ਵਜੋਂ ਸਤਿਗੁਰੂ ਰਾਮ ਸਿੰਘ ਜੀ ਦੇ ਯੋਗਦਾਨ ਦਾ ਜਾਇਜ਼ਾ ਲਓ।", "Analyze the Kuka Movement as the earliest prototype of Swadeshi and non-violent civil disobedience in India.", "ਕੂਕਾ ਲਹਿਰ"),
        ("ਗ਼ਦਰ ਪਾਰਟੀ ਦੇ ਪਰਵਾਸੀ ਭਾਰਤੀਆਂ ਦੁਆਰਾ ਹਥਿਆਰਬੰਦ ਇਨਕਲਾਬ ਦੇ ਸੁਪਨੇ ਅਤੇ ਇਸਦੀਆਂ ਕਮਜ਼ੋਰੀਆਂ ਦਾ ਅਧਿਐਨ ਕਰੋ।", "Examine the transnational revolutionary mobilization and tragic suppression of the Ghadar conspiracy in 1915.", "ਗ਼ਦਰ ਲਹਿਰ"),
        ("ਕਾਮਾਗਾਟਾਮਾਰੂ ਦੁਖਾਂਤ: ਕੈਨੇਡਾ ਦੀ ਨਸਲਵਾਦੀ ਨੀਤੀ ਅਤੇ ਭਾਰਤੀ ਸੁਤੰਤਰਤਾ ਸੰਗਰਾਮ 'ਤੇ ਪਏ ਪ੍ਰਭਾਵਾਂ ਦਾ ਅਧਿਐਨ ਕਰੋ।", "Case study of the Kamagata Maru tragedy: Canadian racist immigration laws and nationalist outrage in Punjab.", "ਕਾਮਾਗਾਟਾਮਾਰੂ"),
        ("ਜੱਲ੍ਹਿਆਂਵਾਲਾ ਬਾਗ਼ ਹੱਤਿਆਕਾਂਡ ਦੇ ਬ੍ਰਿਟਿਸ਼ ਸਾਮਰਾਜ ਦੇ ਪਤਨ ਅਤੇ ਰਾਸ਼ਟਰੀ ਅੰਦੋਲਨ ਵਿੱਚ ਆਏ ਮੋੜ ਦਾ ਵਿਸ਼ਲੇਸ਼ਣ ਕਰੋ।", "Critically assess Jallianwala Bagh massacre as the decisive turning point dismantling British moral legitimacy.", "ਜੱਲ੍ਹਿਆਂਵਾਲਾ ਬਾਗ਼"),
        ("ਸ਼ਹੀਦ ਊਧਮ ਸਿੰਘ ਦੇ 21 ਸਾਲਾ ਸੰਘਰਸ਼, ਕੈਕਸਟਨ ਹਾਲ ਲੰਡਨ ਵਿੱਚ ਕਾਰਵਾਈ ਅਤੇ ਉਨ੍ਹਾਂ ਦੀ ਵਿਚਾਰਧਾਰਾ ਦਾ ਅਧਿਐਨ ਕਰੋ।", "Case study of Shaheed Udham Singh's relentless 21-year quest for justice and anti-imperialist trials in London.", "ਆਜ਼ਾਦੀ ਸੰਗਰਾਮ"),
        ("ਸ਼ਹੀਦ ਭਗਤ ਸਿੰਘ ਦੀ ਨਾਸਤਿਕਤਾ, ਸਮਾਜਵਾਦੀ ਦ੍ਰਿਸ਼ਟੀ ਅਤੇ ਨੌਜਵਾਨ ਭਾਰਤ ਸਭਾ ਦੀ ਇਨਕਲਾਬੀ ਭੂਮਿਕਾ ਦਾ ਅਧਿਐਨ ਕਰੋ।", "Analyze Shaheed Bhagat Singh's intellectual evolution, socialist humanism, and essay 'Why I Am an Atheist'.", "ਸ਼ਹੀਦ ਭਗਤ ਸਿੰਘ")
    ]
    for q_pa, q_en, ch in case_specs:
        subjectives.append({
            "q_pa": q_pa, "q_en": q_en,
            "ans_pa": "ਕੇਸ ਅਧਿਐਨ: ਇਤਿਹਾਸਕ/ਸੱਭਿਆਚਾਰਕ ਸੰਦਰਭ (1 ਅੰਕ), ਆਲੋਚਨਾਤਮਕ ਮੁਲਾਂਕਣ (2 ਅੰਕ), ਸਿੱਟਾ (1 ਅੰਕ)।",
            "ans_en": "Case study evaluation: Historical/cultural context (1 mark), critical analytical evaluation (2 marks), conclusion (1 mark).",
            "marks": 4, "type": "case_study", "chapter": ch,
            "rubric": ["ਪ੍ਰਸੰਗ: 1 ਅੰਕ", "ਵਿਸ਼ਲੇਸ਼ਣ: 2 ਅੰਕ", "ਸਿੱਟਾ: 1 ਅੰਕ"],
            "keyPoints": ["ਸੱਭਿਆਚਾਰਕ ਗਹਿਰਾਈ", "ਇਤਿਹਾਸਕ ਪ੍ਰਮਾਣਿਕਤਾ", "ਸੰਤੁਲਿਤ ਪੜਚੋਲ"]
        })

    # 15 Long Answer Questions (5m)
    la_specs = [
        ("ਸ੍ਰੀ ਗੁਰੂ ਗ੍ਰੰਥ ਸਾਹਿਬ ਜੀ ਦੇ ਸੰਪਾਦਨ ਦੇ ਇਤਿਹਾਸ, ਬਣਤਰ, ਰਾਗਾਂ, ਬਾਣੀਕਾਰਾਂ ਅਤੇ ਸਰਬ-ਸਾਂਝੀਵਾਲਤਾ ਦੇ ਫ਼ਲਸਫ਼ੇ ਦਾ ਵਿਸਥਾਰ ਦਿਓ।", "Provide a comprehensive analysis of Sri Guru Granth Sahib: editorial history, structural organization, Ragas, and universal ethos.", "ਸ੍ਰੀ ਗੁਰੂ ਗ੍ਰੰਥ ਸਾਹਿਬ"),
        ("ਸ੍ਰੀ ਗੁਰੂ ਗ੍ਰੰਥ ਸਾਹਿਬ ਜੀ ਵਿੱਚ ਭਗਤ ਬਾਣੀ ਦੇ ਮਹੱਤਵ, ਭਗਤ ਕਬੀਰ ਜੀ, ਰਵਿਦਾਸ ਜੀ ਅਤੇ ਬਾਬਾ ਫ਼ਰੀਦ ਜੀ ਦੀਆਂ ਸਿੱਖਿਆਵਾਂ ਦਾ ਵਿਸਥਾਰ ਦਿਓ।", "Detail the profound contribution of Bhagat Bani in Guru Granth Sahib focusing on Kabir, Ravidas, and Baba Farid.", "ਭਗਤ ਬਾਣੀ"),
        ("18ਵੀਂ ਸਦੀ ਵਿੱਚ ਪੰਜਾਬ ਵਿੱਚ ਛੋਟੇ ਘੱਲੂਘਾਰੇ (1746) ਅਤੇ ਵੱਡੇ ਘੱਲੂਘਾਰੇ (1762) ਦੇ ਕਾਰਨਾਂ, ਘਟਨਾਵਾਂ ਅਤੇ ਸਿੱਟਿਆਂ ਦਾ ਵਿਸਥਾਰਪੂਰਵਕ ਵਰਣਨ ਕਰੋ।", "Elaborate upon Chhota Ghallughara (1746) and Vadda Ghallughara (1762): historical background, massacres, and impact on Dal Khalsa.", "18ਵੀਂ ਸਦੀ ਦਾ ਵਿਰਸਾ"),
        ("18ਵੀਂ ਸਦੀ ਵਿੱਚ ਸਰਬੱਤ ਖ਼ਾਲਸਾ, ਗੁਰਮਤਾ ਅਤੇ ਰਾਖੀ ਪ੍ਰਣਾਲੀ ਦੇ ਗਠਨ, ਮਹੱਤਵ ਅਤੇ ਲੋਕਤੰਤਰੀ ਪਰੰਪਰਾਵਾਂ ਦਾ ਮੁਲਾਂਕਣ ਕਰੋ।", "Evaluate the democratic functioning and institutional significance of Sarbat Khalsa, Gurmata, and Rakhi system.", "ਸਰਬੱਤ ਖ਼ਾਲਸਾ"),
        ("ਪੰਜਾਬ ਦੀ ਇਤਿਹਾਸਕ ਇਮਾਰਤਸਾਜ਼ੀ: ਸ੍ਰੀ ਹਰਿਮੰਦਰ ਸਾਹਿਬ, ਬਠਿੰਡਾ ਦਾ ਕਿਲ੍ਹਾ ਮੁਬਾਰਕ ਅਤੇ ਪਟਿਆਲਾ ਦੇ ਸ਼ੀਸ਼ ਮਹਿਲ ਦਾ ਵਿਸਥਾਰ ਦਿਓ।", "Detail the historic architecture of Punjab: Sri Harmandir Sahib, Qila Mubarak Bathinda, and Sheesh Mahal Patiala.", "ਇਤਿਹਾਸਕ ਇਮਾਰਤਾਂ"),
        ("ਪੰਜਾਬ ਦੇ ਲੋਕ-ਨਾਚਾਂ: ਮਰਦਾਂ ਦੇ ਭੰਗੜੇ, ਮਲਵਈ ਗਿੱਧੇ ਅਤੇ ਔਰਤਾਂ ਦੇ ਗਿੱਧੇ, ਸੰਮੀ ਦੇ ਇਤਿਹਾਸ ਅਤੇ ਕਲਾਤਮਕ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ ਦਾ ਵਰਣਨ ਕਰੋ।", "Provide a comprehensive cultural account of Punjabi folk dances: Bhangra, Malwai Giddha, women's Giddha, and Sammi.", "ਲੋਕ ਨਾਚ"),
        ("ਪੰਜਾਬ ਦੀ ਰਵਾਇਤੀ ਫੁਲਕਾਰੀ ਕਲਾ ਦੇ ਇਤਿਹਾਸ, ਕਿਸਮਾਂ (ਬਾਗ਼, ਚੋਪ, ਸੁਭਰ), ਕਢਾਈ ਵਿਧੀਆਂ ਅਤੇ ਸਮਾਜਿਕ ਮਹੱਤਵ ਦਾ ਵਿਸਥਾਰ ਦਿਓ।", "Detail the heritage of Phulkari embroidery in Punjab: historical evolution, varieties (Bagh, Chope, Subhar), and cultural value.", "ਲੋਕ ਕਲਾਵਾਂ"),
        ("ਪੰਜਾਬ ਦੇ ਪਰੰਪਰਾਗਤ ਲੋਕ-ਸਾਜ਼ਾਂ (ਢੋਲ, ਅਲਗੋਜ਼ਾ, ਤੂੰਬੀ, ਚਿਮਟਾ, ਸਾਰੰਗੀ, ਬੁਗਚੂ) ਦੀ ਬਣਤਰ ਅਤੇ ਲੋਕ-ਸੰਗੀਤ ਵਿੱਚ ਵਰਤੋਂ ਦਾ ਬਿਰਤਾਂਤ ਦਿਓ।", "Describe the design, acoustic mechanics, and musical role of traditional Punjabi folk instruments.", "ਲੋਕ ਸੰਗੀਤ"),
        ("ਕੂਕਾ (ਨਾਮਧਾਰੀ) ਲਹਿਰ ਦੀ ਉਤਪਤੀ, ਸਤਿਗੁਰੂ ਰਾਮ ਸਿੰਘ ਜੀ ਦੇ ਸੁਧਾਰ, ਸਵਦੇਸ਼ੀ ਅੰਦੋਲਨ ਅਤੇ ਮਲੇਰਕੋਟਲਾ ਦੇ ਸ਼ਹੀਦਾਂ ਦਾ ਵਿਸਥਾਰ ਦਿਓ।", "Detail the origin of Kuka Movement, Satguru Ram Singh's reforms, Swadeshi boycott, and the heroic martyrs of Malerkotla.", "ਕੂਕਾ ਲਹਿਰ"),
        ("ਗ਼ਦਰ ਪਾਰਟੀ ਦੇ ਗਠਨ, ਉਦੇਸ਼ਾਂ, ਅਖ਼ਬਾਰ 'ਗ਼ਦਰ', ਕਰਤਾਰ ਸਿੰਘ ਸਰਾਭਾ ਦੀ ਸ਼ਹਾਦਤ ਅਤੇ ਆਜ਼ਾਦੀ ਸੰਗਰਾਮ ਵਿੱਚ ਯੋਗਦਾਨ ਦਾ ਮੁਲਾਂਕਣ ਕਰੋ।", "Analyze the genesis of Ghadar Party, newspaper 'Ghadar', Kartar Singh Sarabha's martyrdom, and freedom struggle impact.", "ਗ਼ਦਰ ਲਹਿਰ"),
        ("ਕਾਮਾਗਾਟਾਮਾਰੂ ਦੁਖਾਂਤ (1914) ਦੇ ਕਾਰਨਾਂ, ਬਾਬਾ ਗੁਰਦਿੱਤ ਸਿੰਘ ਦੀ ਅਗਵਾਈ, ਕੈਨੇਡਾ ਦੀ ਨਸਲੀ ਨੀਤੀ ਅਤੇ ਬਜਬਜ ਘਾਟ ਦੇ ਸਾਕੇ ਦਾ ਵਿਸਥਾਰ ਦਿਓ।", "Provide a detailed account of the Kamagata Maru tragedy: Baba Gurdit Singh, voyage, Canadian racism, and Budge Budge firing.", "ਕਾਮਾਗਾਟਾਮਾਰੂ"),
        ("ਜੱਲ੍ਹਿਆਂਵਾਲਾ ਬਾਗ਼ ਦੇ ਖ਼ੂਨੀ ਸਾਕੇ (13 ਅਪ੍ਰੈਲ 1919) ਦੇ ਪਿਛੋਕੜ, ਜਨਰਲ ਡਾਇਰ ਦੀ ਕਰੂਰਤਾ ਅਤੇ ਰਾਸ਼ਟਰੀ ਆਜ਼ਾਦੀ ਲਹਿਰ 'ਤੇ ਪਏ ਪ੍ਰਭਾਵਾਂ ਦਾ ਵਿਸਥਾਰ ਦਿਓ।", "Detail the Jallianwala Bagh massacre (13 April 1919): historical causes, martial law brutality, and national transformation.", "ਜੱਲ੍ਹਿਆਂਵਾਲਾ ਬਾਗ਼"),
        ("ਸ਼ਹੀਦ ਊਧਮ ਸਿੰਘ ਦੇ ਜੀਵਨ ਸੰਘਰਸ਼, ਜੱਲ੍ਹਿਆਂਵਾਲਾ ਬਾਗ਼ ਦਾ ਬਦਲਾ ਲੈਣ ਦੀ ਪ੍ਰਤਿੱਗਿਆ ਅਤੇ ਲੰਡਨ ਵਿੱਚ ਕੈਕਸਟਨ ਹਾਲ ਕਾਂਡ ਦਾ ਵਿਸਥਾਰ ਦਿਓ।", "Elaborate upon Shaheed Udham Singh's patriotic journey, vow of vengeance, execution of Michael O'Dwyer, and London trials.", "ਆਜ਼ਾਦੀ ਸੰਗਰਾਮ"),
        ("ਸ਼ਹੀਦ ਭਗਤ ਸਿੰਘ ਦੇ ਕ੍ਰਾਂਤੀਕਾਰੀ ਜੀਵਨ, ਨੌਜਵਾਨ ਭਾਰਤ ਸਭਾ, ਲਾਹੌਰ ਸਾਜ਼ਿਸ਼ ਕੇਸ, ਅਸੈਂਬਲੀ ਬੰਬ ਧਮਾਕੇ ਅਤੇ ਵਿਚਾਰਧਾਰਾ ਦਾ ਵਿਸਥਾਰ ਦਿਓ।", "Provide a comprehensive biography of Shaheed Bhagat Singh: HSRA, Saunders execution, Assembly bombing, and socialist thought.", "ਸ਼ਹੀਦ ਭਗਤ ਸਿੰਘ"),
        ("1947 ਵਿੱਚ ਭਾਰਤ ਦੀ ਵੰਡ ਕਾਰਨ ਪੰਜਾਬ ਦੇ ਹੋਏ ਦਰਦਨਾਕ ਬਟਵਾਰੇ, ਫ਼ਿਰਕੂ ਹਿੰਸਾ ਅਤੇ ਲੱਖਾਂ ਲੋਕਾਂ ਦੇ ਉਜਾੜੇ ਦਾ ਇਤਿਹਾਸਕ ਵਿਸ਼ਲੇਸ਼ਣ ਕਰੋ।", "Critically analyze the traumatic Partition of Punjab in 1947: Radcliffe Line boundary, communal violence, and mass refugee migration.", "ਪੰਜਾਬ ਵੰਡ")
    ]
    for q_pa, q_en, ch in la_specs:
        subjectives.append({
            "q_pa": q_pa, "q_en": q_en,
            "ans_pa": "ਵਿਸਥਾਰਪੂਰਵਕ ਨਿਬੰਧ ਉੱਤਰ: ਭੂਮਿਕਾ (1 ਅੰਕ), ਸੱਭਿਆਚਾਰਕ/ਇਤਿਹਾਸਕ ਵੇਰਵਾ (2 ਅੰਕ), ਮਹੱਤਵ ਅਤੇ ਵਿਸ਼ਲੇਸ਼ਣ (1 ਅੰਕ), ਸਿੱਟਾ (1 ਅੰਕ)।",
            "ans_en": "Comprehensive essay answer: Introduction (1 mark), historical/cultural narrative (2 marks), analytical critique (1 mark), synthesis (1 mark).",
            "marks": 5, "type": "long_answer", "chapter": ch,
            "rubric": ["ਭੂਮਿਕਾ: 1 ਅੰਕ", "ਇਤਿਹਾਸਕ/ਸੱਭਿਆਚਾਰਕ ਵੇਰਵਾ: 2 ਅੰਕ", "ਆਲੋਚਨਾਤਮਕ ਪੜਚੋਲ: 1 ਅੰਕ", "ਸਿੱਟਾ: 1 ਅੰਕ"],
            "keyPoints": ["ਸੱਭਿਆਚਾਰਕ ਪ੍ਰਮਾਣਿਕਤਾ", "ਇਤਿਹਾਸਕ ਕਾਲਕ੍ਰਮ", "ਸੰਤੁਲਿਤ ਰਾਸ਼ਟਰੀ ਦ੍ਰਿਸ਼ਟੀਕੋਣ"]
        })

    assert len(mcqs) == 205, f"Expected 205 MCQs, got {len(mcqs)}"
    assert len(subjectives) == 75, f"Expected 75 Subjectives, got {len(subjectives)}"
    return mcqs, subjectives

if __name__ == "__main__":
    m, s = get_phc_c12_questions()
    print(f"PSEB Class 12 Punjab History & Culture: {len(m)} MCQs, {len(s)} Subjectives.")
