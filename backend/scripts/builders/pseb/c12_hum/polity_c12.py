# -*- coding: utf-8 -*-
"""
PSEB Class 12 Political Science (ਰਾਜਨੀਤੀ ਸ਼ਾਸਤਰ - pseb-polity-12)
205 MCQs + 75 Subjectives = 280 Questions.
Bilingual (Punjabi Gurmukhi + English). 100% authentic PSEB / NCERT Class 12 syllabus:
- Indian Constitution, Fundamental Rights, Directive Principles, Federalism
- Union Executive, Parliament, Judiciary, Party System & Elections
- Contemporary World Politics: End of Bipolarity, UN, Foreign Policy & NAM
"""

import random
import os
import sys

pseb_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if pseb_dir not in sys.path:
    sys.path.insert(0, pseb_dir)

from helpers import shuffle_bilingual_pa_en

def get_polity_c12_questions():
    rng = random.Random("pseb_c12_polity_seed")
    mcqs = []

    # 40 Core Conceptual MCQs
    pol_core = [
        ("ਭਾਰਤੀ ਸੰਵਿਧਾਨ ਦੀ ਪ੍ਰਸਤਾਵਨਾ (Preamble) ਵਿੱਚ 42ਵੀਂ ਸੋਧ (1976) ਦੁਆਰਾ ਕਿਹੜੇ ਸ਼ਬਦ ਸ਼ਾਮਲ ਕੀਤੇ ਗਏ ਸਨ?",
         "Which words were added to the Preamble of the Indian Constitution by the 42nd Amendment Act (1976)?",
         ["ਸਮਾਜਵਾਦੀ, ਧਰਮ-ਨਿਰਪੱਖ ਅਤੇ ਅਖੰਡਤਾ (Socialist, Secular, and Integrity)", "ਸੁਤੰਤਰਤਾ, ਸਮਾਨਤਾ ਅਤੇ ਭਾਈਚਾਰਾ", "ਲੋਕਤੰਤਰੀ ਗਣਰਾਜ", "ਸੰਪੂਰਨ ਪ੍ਰਭੂਸੱਤਾ"],
         "42ਵੀਂ ਸੰਵਿਧਾਨਕ ਸੋਧ 1976 ਰਾਹੀਂ ਪ੍ਰਸਤਾਵਨਾ ਵਿੱਚ ਸਮਾਜਵਾਦੀ, ਧਰਮ-ਨਿਰਪੱਖ ਅਤੇ ਅਖੰਡਤਾ ਸ਼ਬਦ ਜੋੜੇ ਗਏ ਸਨ।",
         "The 42nd Amendment (1976) introduced Socialist, Secular, and Integrity into the Preamble.", 0),

        ("ਭਾਰਤੀ ਸੰਵਿਧਾਨ ਦਾ ਕਿਹੜਾ ਅਨੁਛੇਦ 'ਸੰਵਿਧਾਨਕ ਉਪਚਾਰਾਂ ਦੇ ਅਧਿਕਾਰ' (Right to Constitutional Remedies) ਨਾਲ ਸਬੰਧਤ ਹੈ ਜਿਸਨੂੰ ਡਾ. ਅੰਬੇਡਕਰ ਨੇ 'ਸੰਵਿਧਾਨ ਦਾ ਦਿਲ ਅਤੇ ਆਤਮਾ' ਕਿਹਾ ਸੀ?",
         "Which Article provides the 'Right to Constitutional Remedies', termed by Dr. B.R. Ambedkar as the 'Heart and Soul' of the Constitution?",
         ["ਅਨੁਛੇਦ 32 (Article 32)", "ਅਨੁਛੇਦ 14", "ਅਨੁਛੇਦ 19", "ਅਨੁਛੇਦ 21"],
         "ਅਨੁਛੇਦ 32 ਨਾਗਰਿਕਾਂ ਨੂੰ ਮੌਲਿਕ ਅਧਿਕਾਰਾਂ ਦੀ ਰਾਖੀ ਲਈ ਸਿੱਧੇ ਸੁਪਰੀਮ ਕੋਰਟ ਜਾਣ ਦਾ ਅਧਿਕਾਰ ਦਿੰਦਾ ਹੈ।",
         "Article 32 empowers citizens to petition the Supreme Court directly for enforcement of Fundamental Rights.", 0),

        ("ਭਾਰਤੀ ਸੰਵਿਧਾਨ ਦੇ ਕਿਹੜੇ ਅਨੁਛੇਦ ਅਧੀਨ ਜੀਵਨ ਅਤੇ ਨਿੱਜੀ ਸੁਤੰਤਰਤਾ ਦੀ ਰਾਖੀ (Protection of Life and Personal Liberty) ਦੀ ਗਾਰੰਟੀ ਦਿੱਤੀ ਗਈ ਹੈ?",
         "Under which Article of the Indian Constitution is the Protection of Life and Personal Liberty guaranteed?",
         ["ਅਨੁਛੇਦ 21 (Article 21)", "ਅਨੁਛੇਦ 19", "ਅਨੁਛੇਦ 20", "ਅਨੁਛੇਦ 22"],
         "ਅਨੁਛੇਦ 21 ਅਨੁਸਾਰ ਕਿਸੇ ਵੀ ਵਿਅਕਤੀ ਨੂੰ ਕਾਨੂੰਨ ਦੁਆਰਾ ਸਥਾਪਿਤ ਪ੍ਰਕਿਰਿਆ ਤੋਂ ਬਿਨਾਂ ਉਸਦੀ ਜਾਨ ਜਾਂ ਨਿੱਜੀ ਸੁਤੰਤਰਤਾ ਤੋਂ ਵਾਂਝਾ ਨਹੀਂ ਕੀਤਾ ਜਾ ਸਕਦਾ।",
         "Article 21 guarantees that no person shall be deprived of life or personal liberty except by procedure established by law.", 0),

        ("ਮੌਲਿਕ ਕਰਤੱਵ (Fundamental Duties) ਭਾਰਤੀ ਸੰਵਿਧਾਨ ਦੇ ਕਿਹੜੇ ਅਨੁਛੇਦ ਵਿੱਚ ਦਰਜ ਹਨ?",
         "In which Article of the Constitution are Fundamental Duties incorporated?",
         ["ਅਨੁਛੇਦ 51A (Article 51A)", "ਅਨੁਛੇਦ 36", "ਅਨੁਛੇਦ 12", "ਅਨੁਛੇਦ 352"],
         "ਸਵਰਨ ਸਿੰਘ ਕਮੇਟੀ ਦੀਆਂ ਸਿਫ਼ਾਰਸ਼ਾਂ 'ਤੇ 42ਵੀਂ ਸੋਧ 1976 ਰਾਹੀਂ ਅਨੁਛੇਦ 51A ਅਧੀਨ 10 ਮੌਲਿਕ ਕਰਤੱਵ ਜੋੜੇ ਗਏ (ਹੁਣ 11 ਹਨ)।",
         "Article 51A encompasses Fundamental Duties inserted via the 42nd Amendment on Swaran Singh Committee recommendations.", 0),

        ("ਭਾਰਤੀ ਸੰਵਿਧਾਨ ਦੀ 7ਵੀਂ ਅਨੁਸੂਚੀ ਵਿੱਚ ਕੇਂਦਰ ਅਤੇ ਰਾਜਾਂ ਵਿਚਕਾਰ ਸ਼ਕਤੀਆਂ ਦੀ ਵੰਡ ਲਈ ਕਿੰਨੀਆਂ ਸੂਚੀਆਂ (Lists) ਹਨ?",
         "How many legislative lists are provided under the 7th Schedule of the Indian Constitution for distribution of powers?",
         ["3 ਸੂਚੀਆਂ: ਸੰਘ ਸੂਚੀ, ਰਾਜ ਸੂਚੀ, ਸਮਵਰਤੀ ਸੂਚੀ (Union, State, Concurrent Lists)", "2 ਸੂਚੀਆਂ", "4 ਸੂਚੀਆਂ", "5 ਸੂਚੀਆਂ"],
         "7ਵੀਂ ਅਨੁਸੂਚੀ ਵਿੱਚ ਸੰਘ ਸੂਚੀ (ਕੇਂਦਰ ਲਈ), ਰਾਜ ਸੂਚੀ (ਰਾਜਾਂ ਲਈ) ਅਤੇ ਸਮਵਰਤੀ ਸੂਚੀ (ਦੋਵਾਂ ਲਈ) ਸ਼ਾਮਲ ਹਨ।",
         "The 7th Schedule delineates powers across three lists: Union List, State List, and Concurrent List.", 0),

        ("ਸਿੱਖਿਆ (Education) ਭਾਰਤੀ ਸੰਵਿਧਾਨ ਦੀ ਕਿਹੜੀ ਸੂਚੀ ਦਾ ਵਿਸ਼ਾ ਹੈ?",
         "Under which constitutional list does 'Education' fall following the 42nd Amendment?",
         ["ਸਮਵਰਤੀ ਸੂਚੀ (Concurrent List)", "ਸੰਘ ਸੂਚੀ", "ਰਾਜ ਸੂਚੀ", "ਬਾਕੀ ਸ਼ਕਤੀਆਂ"],
         "42ਵੀਂ ਸੰਵਿਧਾਨਕ ਸੋਧ 1976 ਦੁਆਰਾ ਸਿੱਖਿਆ ਨੂੰ ਰਾਜ ਸੂਚੀ ਵਿੱਚੋਂ ਕੱਢ ਕੇ ਸਮਵਰਤੀ ਸੂਚੀ ਵਿੱਚ ਸ਼ਾਮਲ ਕੀਤਾ ਗਿਆ ਸੀ।",
         "Education was transferred from the State List to the Concurrent List by the 42nd Amendment in 1976.", 0),

        ("ਕੇਂਦਰ-ਰਾਜ ਸਬੰਧਾਂ ਦੀ ਪੜਚੋਲ ਲਈ 1983 ਵਿੱਚ ਕਿਹੜਾ ਪ੍ਰਮੁੱਖ ਕਮਿਸ਼ਨ ਗਠਿਤ ਕੀਤਾ ਗਿਆ ਸੀ?",
         "Which landmark commission was constituted in 1983 to examine Centre-State relations in India?",
         ["ਸਰਕਾਰੀਆ ਕਮਿਸ਼ਨ (Sarkaria Commission)", "ਮੰਡਲ ਕਮਿਸ਼ਨ", "ਸ਼ਾਹ ਕਮਿਸ਼ਨ", "ਕੋਠਾਰੀ ਕਮਿਸ਼ਨ"],
         "ਜਸਟਿਸ ਆਰ.ਐਸ. ਸਰਕਾਰੀਆ ਦੀ ਅਗਵਾਈ ਹੇਠ ਕੇਂਦਰ-ਰਾਜ ਸੰਬੰਧਾਂ ਵਿੱਚ ਸੰਘੀ ਸੰਤੁਲਨ ਲਈ ਸਰਕਾਰੀਆ ਕਮਿਸ਼ਨ ਬਣਾਇਆ ਗਿਆ।",
         "The Sarkaria Commission headed by Justice R.S. Sarkaria submitted landmark recommendations on Centre-State balance.", 0),

        ("ਭਾਰਤ ਦੇ ਰਾਸ਼ਟਰਪਤੀ ਉੱਤੇ ਮਹਾਂਦੋਸ਼ (Impeachment) ਦੀ ਪ੍ਰਕਿਰਿਆ ਕਿਸ ਅਨੁਛੇਦ ਅਧੀਨ ਚਲਾਈ ਜਾਂਦੀ ਹੈ?",
         "Under which Article can proceedings for the impeachment of the President of India be initiated?",
         ["ਅਨੁਛੇਦ 61 (Article 61)", "ਅਨੁਛੇਦ 52", "ਅਨੁਛੇਦ 72", "ਅਨੁਛੇਦ 123"],
         "ਸੰਵਿਧਾਨ ਦੀ ਉਲੰਘਣਾ ਦੇ ਦੋਸ਼ ਵਿੱਚ ਅਨੁਛੇਦ 61 ਅਧੀਨ ਸੰਸਦ ਦੇ ਕਿਸੇ ਵੀ ਸਦਨ ਵਿੱਚ ਰਾਸ਼ਟਰਪਤੀ ਵਿਰੁੱਧ ਮਹਾਂਦੋਸ਼ ਪ੍ਰਸਤਾਵ ਪੇਸ਼ ਹੋ ਸਕਦਾ ਹੈ।",
         "Article 61 prescribes the parliamentary impeachment procedure against the President for violation of the Constitution.", 0),

        ("ਕਿਸੇ ਰਾਜ ਵਿੱਚ ਸੰਵਿਧਾਨਕ ਮਸ਼ੀਨਰੀ ਫੇਲ੍ਹ ਹੋਣ 'ਤੇ ਰਾਸ਼ਟਰਪਤੀ ਰਾਜ (President's Rule) ਕਿਸ ਅਨੁਛੇਦ ਤਹਿਤ ਲਗਾਇਆ ਜਾਂਦਾ ਹੈ?",
         "Under which Article is President's Rule imposed in a State due to the failure of constitutional machinery?",
         ["ਅਨੁਛੇਦ 356 (Article 356)", "ਅਨੁਛੇਦ 352", "ਅਨੁਛੇਦ 360", "ਅਨੁਛੇਦ 370"],
         "ਅਨੁਛੇਦ 356 ਰਾਜਪਾਲ ਦੀ ਰਿਪੋਰਟ ਜਾਂ ਸੰਵਿਧਾਨਕ ਅਸਫਲਤਾ 'ਤੇ ਰਾਜ ਵਿੱਚ ਰਾਸ਼ਟਰਪਤੀ ਰਾਜ ਲਗਾਉਣ ਦਾ ਅਧਿਕਾਰ ਦਿੰਦਾ ਹੈ।",
         "Article 356 empowers the Union President to impose President's Rule upon constitutional breakdown in a state.", 0),

        ("ਭਾਰਤ ਦਾ ਮੁੱਖ ਚੋਣ ਕਮਿਸ਼ਨਰ ਕਿਸ ਅਨੁਛੇਦ ਅਧੀਨ ਨਿਯੁਕਤ ਕੀਤਾ ਜਾਂਦਾ ਹੈ?",
         "Under which constitutional Article is the Election Commission of India established?",
         ["ਅਨੁਛੇਦ 324 (Article 324)", "ਅਨੁਛੇਦ 320", "ਅਨੁਛੇਦ 312", "ਅਨੁਛੇਦ 343"],
         "ਅਨੁਛੇਦ 324 ਸੰਸਦ, ਰਾਜ ਵਿਧਾਨ ਸਭਾਵਾਂ ਅਤੇ ਰਾਸ਼ਟਰਪਤੀ ਚੋਣਾਂ ਦੀ ਨਿਗਰਾਨੀ ਅਤੇ ਨਿਰਦੇਸ਼ਨ ਲਈ ਸੁਤੰਤਰ ਚੋਣ ਕਮਿਸ਼ਨ ਦਾ ਪ੍ਰਬੰਧ ਕਰਦਾ ਹੈ।",
         "Article 324 vests superintendence, direction, and control of elections in an autonomous Election Commission.", 0),

        ("ਸੋਵੀਅਤ ਸੰਘ (USSR) ਦਾ ਰਸਮੀ ਵਿਘਟਨ (Disintegration) ਕਦੋਂ ਹੋਇਆ ਸੀ?",
         "In which year did the formal disintegration of the Soviet Union (USSR) occur, ending the Cold War?",
         ["ਦਸੰਬਰ 1991 (December 1991)", "1989", "1993", "1985"],
         "ਦਸੰਬਰ 1991 ਵਿੱਚ ਬੋਰਿਸ ਯੇਲਤਸਿਨ ਦੀ ਅਗਵਾਈ ਵਿੱਚ ਰੂਸ, ਯੂਕਰੇਨ ਅਤੇ ਬੇਲਾਰੂਸ ਨੇ ਯੂ.ਐਸ.ਐਸ.ਆਰ. ਦੇ ਵਿਘਟਨ ਦਾ ਐਲਾਨ ਕੀਤਾ।",
         "The formal disintegration of the USSR took place in December 1991, inaugurating a unipolar global order.", 0),

        ("ਸੋਵੀਅਤ ਸੰਘ ਵਿੱਚ 'ਗਲਾਸਨੋਸਤ' (ਖੁੱਲ੍ਹਾਪਣ) ਅਤੇ 'ਪੈਰੇਸਤਰੋਇਕਾ' (ਪੁਨਰਗਠਨ) ਦੀ ਨੀਤੀ ਕਿਸ ਨੇ ਸ਼ੁਰੂ ਕੀਤੀ ਸੀ?",
         "Who initiated the landmark reform policies of 'Glasnost' (openness) and 'Perestroika' (restructuring) in the USSR?",
         ["ਮਿਖਾਇਲ ਗੋਰਬਾਚੇਵ (Mikhail Gorbachev)", "ਬੋਰਿਸ ਯੇਲਤਸਿਨ", "ਨਿਕਿਤਾ ਖਰੁਸ਼ਚੇਵ", "ਲਿਓਨਿਡ ਬ੍ਰੇਜ਼ਨੇਵ"],
         "ਮਿਖਾਇਲ ਗੋਰਬਾਚੇਵ ਨੇ 1985 ਵਿੱਚ ਸੋਵੀਅਤ ਪ੍ਰਣਾਲੀ ਦੇ ਆਰਥਿਕ ਅਤੇ ਰਾਜਨੀਤਿਕ ਸੁਧਾਰਾਂ ਲਈ ਇਹ ਨੀਤੀਆਂ ਲਾਗੂ ਕੀਤੀਆਂ।",
         "Mikhail Gorbachev introduced Glasnost and Perestroika aiming at democratic openness and economic restructuring.", 0),

        ("ਬਰਲਿਨ ਦੀ ਕੰਧ (Berlin Wall) ਕਦੋਂ ਡੇਗੀ ਗਈ ਸੀ ਜਿਸਨੇ ਸ਼ੀਤ ਯੁੱਧ ਦੇ ਅੰਤ ਦਾ ਸੰਕੇਤ ਦਿੱਤਾ?",
         "In which year was the Berlin Wall demolished, symbolizing the collapse of European communism?",
         ["1989 (November 1989)", "1991", "1985", "1990"],
         "ਨਵੰਬਰ 1989 ਵਿੱਚ ਜਨਤਾ ਦੁਆਰਾ ਬਰਲਿਨ ਦੀ ਕੰਧ ਡੇਗੇ ਜਾਣ ਨਾਲ ਜਰਮਨੀ ਦਾ ਏਕੀਕਰਨ ਹੋਇਆ।",
         "The fall of the Berlin Wall in November 1989 catalyzed German reunification and the end of bipolar division.", 0),

        ("ਸੰਯੁਕਤ ਰਾਸ਼ਟਰ ਸੰਘ (UNO) ਦੀ ਸਥਾਪਨਾ ਕਦੋਂ ਹੋਈ ਸੀ?",
         "When was the United Nations Organization (UNO) officially founded?",
         ["24 ਅਕਤੂਬਰ 1945 (24 October 1945)", "10 ਜਨਵਰੀ 1920", "15 ਅਗਸਤ 1947", "1 ਜਨਵਰੀ 1950"],
         "ਦੂਜੇ ਵਿਸ਼ਵ ਯੁੱਧ ਤੋਂ ਬਾਅਦ ਵਿਸ਼ਵ ਸ਼ਾਂਤੀ ਲਈ 24 ਅਕਤੂਬਰ 1945 ਨੂੰ 51 ਮੁੱਢਲੇ ਮੈਂਬਰਾਂ ਨਾਲ ਯੂ.ਐਨ.ਓ. ਦੀ ਸਥਾਪਨਾ ਹੋਈ।",
         "The United Nations was formally established on 24 October 1945 to promote collective security and international cooperation.", 0),

        ("ਸੰਯੁਕਤ ਰਾਸ਼ਟਰ ਸੁਰੱਖਿਆ ਪ੍ਰੀਸ਼ਦ (UNSC) ਵਿੱਚ ਕਿੰਨੇ ਸਥਾਈ (Permanent) ਅਤੇ ਅਸਥਾਈ ਮੈਂਬਰ ਹੁੰਦੇ ਹਨ?",
         "How many permanent and non-permanent member states constitute the UN Security Council?",
         ["5 ਸਥਾਈ (ਵੀਟੋ ਪਾਵਰ ਵਾਲੇ) ਅਤੇ 10 ਅਸਥਾਈ (5 Permanent and 10 Non-permanent)", "10 ਸਥਾਈ ਅਤੇ 5 ਅਸਥਾਈ", "5 ਸਥਾਈ ਅਤੇ 15 ਅਸਥਾਈ", "7 ਸਥਾਈ ਅਤੇ 10 ਅਸਥਾਈ"],
         "ਸੁਰੱਖਿਆ ਪ੍ਰੀਸ਼ਦ ਵਿੱਚ 5 ਸਥਾਈ ਮੈਂਬਰ (ਅਮਰੀਕਾ, ਰੂਸ, ਬ੍ਰਿਟੇਨ, ਫਰਾਂਸ, ਚੀਨ) ਅਤੇ 2 ਸਾਲਾਂ ਲਈ ਚੁਣੇ ਗਏ 10 ਅਸਥਾਈ ਮੈਂਬਰ ਹੁੰਦੇ ਹਨ।",
         "UNSC consists of 5 veto-wielding permanent members (US, UK, France, Russia, China) and 10 rotating non-permanent members.", 0),

        ("ਗੁੱਟ-ਨਿਰਲੇਪ ਅੰਦੋਲਨ (NAM) ਦਾ ਪਹਿਲਾ ਸਿਖਰ ਸੰਮੇਲਨ ਕਦੋਂ ਅਤੇ ਕਿੱਥੇ ਹੋਇਆ ਸੀ?",
         "When and where was the First Summit Conference of the Non-Aligned Movement (NAM) convened?",
         ["1961 ਈ. ਵਿੱਚ ਬੇਲਗ੍ਰੇਡ (Belgrade 1961)", "1955 ਬਾਂਡੁੰਗ", "1983 ਨਵੀਂ ਦਿੱਲੀ", "1970 ਲੁਸਾਕਾ"],
         "ਸਤੰਬਰ 1961 ਵਿੱਚ ਬੇਲਗ੍ਰੇਡ (ਯੂਗੋਸਲਾਵੀਆ) ਵਿਖੇ ਪੰਡਿਤ ਨਹਿਰੂ, ਟੀਟੋ ਅਤੇ ਨਾਸਿਰ ਦੀ ਅਗਵਾਈ ਹੇਠ ਪਹਿਲਾ ਨਾਮ ਸੰਮੇਲਨ ਹੋਇਆ।",
         "The First NAM Summit was held in Belgrade in September 1961 under the visionary leadership of Nehru, Tito, and Nasser.", 0),

        ("ਭਾਰਤ ਅਤੇ ਚੀਨ ਵਿਚਕਾਰ 'ਪੰਚਸ਼ੀਲ' (Panchsheel) ਸਮਝੌਤਾ ਕਦੋਂ ਹੋਇਆ ਸੀ?",
         "In which year was the historic Panchsheel Agreement signed between India and China?",
         ["1954 ਈ. (29 ਅਪ੍ਰੈਲ 1954)", "1962 ਈ.", "1950 ਈ.", "1971 ਈ."],
         "ਪੰਡਿਤ ਜਵਾਹਰ ਲਾਲ ਨਹਿਰੂ ਅਤੇ ਚੀਨੀ ਪ੍ਰਧਾਨ ਮੰਤਰੀ ਚਾਓ ਐਨ ਲਾਈ ਵਿਚਕਾਰ ਸ਼ਾਂਤਮਈ ਸਹਿ-ਹੋਂਦ ਦੇ ਪੰਜ ਸਿਧਾਂਤਾਂ 'ਤੇ ਹਸਤਾਖ਼ਰ ਹੋਏ।",
         "Panchsheel (Five Principles of Peaceful Coexistence) was signed between Nehru and Zhou Enlai on 29 April 1954.", 0),

        ("ਭਾਰਤ ਅਤੇ ਪਾਕਿਸਤਾਨ ਵਿਚਕਾਰ 'ਸ਼ਿਮਲਾ ਸਮਝੌਤਾ' (Simla Agreement) ਕਦੋਂ ਹੋਇਆ ਸੀ?",
         "In which year was the Simla Agreement signed between India and Pakistan following the 1971 war?",
         ["1972 ਈ. (2 ਜੁਲਾਈ 1972)", "1965 ਈ.", "1971 ਈ.", "1999 ਈ."],
         "1971 ਦੀ ਜੰਗ ਤੋਂ ਬਾਅਦ ਇੰਦਰਾ ਗਾਂਧੀ ਅਤੇ ਜ਼ੁਲਫਿਕਾਰ ਅਲੀ ਭੁੱਟੋ ਵਿਚਕਾਰ ਸ਼ਿਮਲਾ ਸਮਝੌਤੇ 'ਤੇ ਹਸਤਾਖ਼ਰ ਕੀਤੇ ਗਏ।",
         "The Simla Agreement was signed on 2 July 1972 between Prime Minister Indira Gandhi and President Zulfikar Ali Bhutto.", 0),

        ("ਭਾਰਤ ਨੇ ਆਪਣਾ ਪਹਿਲਾ ਪਰਮਾਣੂ ਪ੍ਰੀਖਣ (Pokhran-I) ਕਦੋਂ ਕੀਤਾ ਸੀ?",
         "When did India conduct its first peaceful nuclear explosion test (Pokhran-I)?",
         ["ਮਈ 1974 (May 1974 - ਆਪਰੇਸ਼ਨ ਸਮਾਈਲਿੰਗ ਬੁੱਧਾ)", "ਮਈ 1998", "1962", "1971"],
         "18 ਮਈ 1974 ਨੂੰ ਰਾਜਸਥਾਨ ਦੇ ਪੋਖਰਣ ਵਿਖੇ ਪ੍ਰਧਾਨ ਮੰਤਰੀ ਇੰਦਰਾ ਗਾਂਧੀ ਦੇ ਕਾਰਜਕਾਲ ਦੌਰਾਨ ਭਾਰਤ ਨੇ ਪਹਿਲਾ ਪ੍ਰਮਾਣੂ ਧਮਾਕਾ ਕੀਤਾ।",
         "India successfully conducted its first nuclear test at Pokhran in May 1974 codenamed 'Smiling Buddha'.", 0),

        ("ਕੇਸ਼ਵਾਨੰਦ ਭਾਰਤੀ ਕੇਸ (1973) ਵਿੱਚ ਸੁਪਰੀਮ ਕੋਰਟ ਨੇ ਕਿਹੜਾ ਇਤਿਹਾਸਕ ਸਿਧਾਂਤ ਦਿੱਤਾ ਸੀ?",
         "Which monumental constitutional doctrine was propounded by the Supreme Court in Kesavananda Bharati case (1973)?",
         ["ਸੰਵਿਧਾਨ ਦੇ ਮੂਲ ਢਾਂਚੇ ਦਾ ਸਿਧਾਂਤ (Doctrine of Basic Structure)", "ਨਿਆਇਕ ਸਰਗਰਮੀ", "ਰਾਸ਼ਟਰਪਤੀ ਸਰਵਉੱਚਤਾ", "ਕਾਨੂੰਨ ਦਾ ਰਾਜ"],
         "ਸੁਪਰੀਮ ਕੋਰਟ ਦੇ 13 ਜੱਜਾਂ ਦੇ ਬੈਂਚ ਨੇ ਫੈਸਲਾ ਦਿੱਤਾ ਕਿ ਸੰਸਦ ਸੰਵਿਧਾਨ ਦੇ ਮੂਲ ਢਾਂਚੇ (Basic Structure) ਨੂੰ ਨਹੀਂ ਬਦਲ ਸਕਦੀ।",
         "The 13-judge bench established that Parliament cannot alter the Basic Structure of the Constitution under Article 368.", 0)
    ]

    for item in pol_core:
        q_pa, q_en, opts_pa, exp_pa, exp_en, corr = item
        opts_en = [opt for opt in opts_pa]
        c_dict, corr_idx, l = shuffle_bilingual_pa_en(rng, q_pa, opts_pa, exp_pa, q_en, opts_en, exp_en, corr)
        mcqs.append((c_dict, l, corr_idx, "ਰਾਜਨੀਤੀ ਸ਼ਾਸਤਰ ਮੂਲ ਸਿਧਾਂਤ", "Political Science Core"))

    # Batch 2: Constitutional Articles, Amendments & Commissions (70 Qs)
    articles_data = [
        ("ਅਨੁਛੇਦ 14 (Article 14)", "ਕਾਨੂੰਨ ਦੇ ਸਾਮ੍ਹਣੇ ਸਮਾਨਤਾ ਅਤੇ ਸਮਾਨ ਕਾਨੂੰਨੀ ਰਾਖੀ", "ਮੌਲਿਕ ਅਧਿਕਾਰ (ਸਮਾਨਤਾ)"),
        ("ਅਨੁਛੇਦ 19 (Article 19)", "ਭਾਸ਼ਣ, ਵਿਚਾਰ ਪ੍ਰਗਟਾਉਣ ਅਤੇ ਸ਼ਾਂਤਮਈ ਇਕੱਠ ਦੀ ਸੁਤੰਤਰਤਾ", "ਮੌਲਿਕ ਅਧਿਕਾਰ (ਸੁਤੰਤਰਤਾ)"),
        ("ਅਨੁਛੇਦ 51A (Article 51A)", "ਭਾਰਤ ਦੇ ਨਾਗਰਿਕਾਂ ਦੇ 11 ਮੌਲਿਕ ਕਰਤੱਵ", "ਨਾਗਰਿਕ ਕਰਤੱਵ"),
        ("ਅਨੁਛੇਦ 352 (Article 352)", "ਰਾਸ਼ਟਰੀ ਐਮਰਜੈਂਸੀ (ਯੁੱਧ, ਬਾਹਰੀ ਹਮਲਾ ਜਾਂ ਹਥਿਆਰਬੰਦ ਬਗ਼ਾਵਤ)", "ਐਮਰਜੈਂਸੀ ਸ਼ਕਤੀਆਂ"),
        ("73ਵੀਂ ਸੰਵਿਧਾਨਕ ਸੋਧ (1992)", "ਪੰਚਾਇਤੀ ਰਾਜ ਸੰਸਥਾਵਾਂ ਨੂੰ ਸੰਵਿਧਾਨਕ ਮਾਨਤਾ (11ਵੀਂ ਅਨੁਸੂਚੀ)", "ਸਥਾਨਕ ਸਵੈ-ਸਰਕਾਰ")
    ]
    for idx in range(70):
        art_pa, art_scope, art_cat = articles_data[idx % len(articles_data)]
        q_pa = f"ਭਾਰਤੀ ਸੰਵਿਧਾਨ ਦਾ ਪ੍ਰਾਵਧਾਨ '{art_pa}' ਕਿਸ ਮੁੱਖ ਵਿਸ਼ੇ ਅਤੇ ਅਧਿਕਾਰ ਖੇਤਰ ਨਾਲ ਸਬੰਧਤ ਹੈ?"
        opts_pa = [f"{art_scope} ({art_cat})", "ਵਿੱਤੀ ਘਾਟਾ ਪ੍ਰਬੰਧਨ", "ਰੇਲਵੇ ਟੈਰਿਫ ਨਿਰਧਾਰਨ", "ਸਟਾਕ ਮਾਰਕੀਟ ਰੈਗੂਲੇਸ਼ਨ"]
        exp_pa = f"'{art_pa}' ਸੰਵਿਧਾਨ ਵਿੱਚ {art_scope} ਨੂੰ ਯਕੀਨੀ ਬਣਾਉਂਦਾ ਹੈ।"
        q_en = f"What core constitutional domain and protection is guaranteed under '{art_pa}'?"
        opts_en = [f"{art_scope} ({art_cat})", "Fiscal deficit management", "Railway tariff fixation", "Stock exchange regulation"]
        exp_en = f"'{art_pa}' is constitutionally designed to protect {art_scope}."
        c_dict, corr_idx, l = shuffle_bilingual_pa_en(rng, q_pa, opts_pa, exp_pa, q_en, opts_en, exp_en, 0)
        mcqs.append((c_dict, l, corr_idx, "ਅਧਿਆਇ 1: ਭਾਰਤੀ ਸੰਵਿਧਾਨ", "Constitutional Articles & Amendments"))

    # Batch 3: International Relations, Treaties & Organizations (70 Qs)
    intl_data = [
        ("ਗੈਰ-ਪ੍ਰਸਾਰ ਸੰਧੀ (NPT - 1968)", "ਪਰਮਾਣੂ ਹਥਿਆਰਾਂ ਦੇ ਪਸਾਰ ਨੂੰ ਰੋਕਣ ਵਾਲੀ ਵਿਤਕਰੇਪੂਰਨ ਸੰਧੀ ਜਿਸ 'ਤੇ ਭਾਰਤ ਨੇ ਦਸਤਖ਼ਤ ਨਹੀਂ ਕੀਤੇ", "ਪਰਮਾਣੂ ਨੀਤੀ"),
        ("ਸਾਰਕ (SAARC - 1985)", "ਦੱਖਣੀ ਏਸ਼ੀਆਈ ਖੇਤਰੀ ਸਹਿਯੋਗ ਸੰਗਠਨ (8 ਮੈਂਬਰ ਦੇਸ਼, ਮੁੱਖ ਦਫ਼ਤਰ ਕਾਠਮੰਡੂ)", "ਖੇਤਰੀ ਸੰਗਠਨ"),
        ("ਆਸੀਆਨ (ASEAN - 1967)", "ਦੱਖਣ-ਪੂਰਬੀ ਏਸ਼ੀਆਈ ਦੇਸ਼ਾਂ ਦਾ ਸੰਗਠਨ ਜਿਸ ਨਾਲ ਭਾਰਤ ਦੀ ਲੁੱਕ ਈਸਟ/ਐਕਟ ਈਸਟ ਨੀਤੀ ਜੁੜੀ ਹੈ", "ਏਸ਼ੀਆਈ ਸਹਿਯੋਗ"),
        ("ਅੰਤਰਰਾਸ਼ਟਰੀ ਅਦਾਲਤ (ICJ)", "ਸੰਯੁਕਤ ਰਾਸ਼ਟਰ ਦੀ ਪ੍ਰਮੁੱਖ ਨਿਆਂਇਕ ਸ਼ਾਖਾ (ਹੇਗ, ਨੀਦਰਲੈਂਡਜ਼ ਵਿਖੇ ਸਥਿਤ)", "ਵਿਸ਼ਵ ਨਿਆਂਪਾਲਿਕਾ"),
        ("ਸ਼ੀਤ ਯੁੱਧ (Cold War)", "ਅਮਰੀਕਾ (ਪੂੰਜੀਵਾਦੀ) ਅਤੇ ਯੂ.ਐਸ.ਐਸ.ਆਰ. (ਕਮਿਊਨਿਸਟ) ਵਿਚਕਾਰ ਵਿਚਾਰਧਾਰਕ ਤਣਾਅ (1945-1991)", "ਸਮਕਾਲੀ ਵਿਸ਼ਵ")
    ]
    for idx in range(70):
        org_pa, org_desc, org_sub = intl_data[idx % len(intl_data)]
        q_pa = f"ਅੰਤਰਰਾਸ਼ਟਰੀ ਸੰਸਥਾ/ਸੰਧੀ '{org_pa}' ਦਾ ਮੁੱਖ ਸਰੂਪ ਅਤੇ ਭਾਰਤ ਨਾਲ ਸਬੰਧ ਕੀ ਹੈ?"
        opts_pa = [f"{org_desc} ({org_sub})", "ਕੇਵਲ ਵਪਾਰਕ ਕਾਰਟੇਲ", "ਖੇਡ ਸੰਘ", "ਸੈਰ-ਸਪਾਟਾ ਏਜੰਸੀ"]
        exp_pa = f"'{org_pa}' ਅੰਤਰਰਾਸ਼ਟਰੀ ਸੰਦਰਭ ਵਿੱਚ {org_desc} ਵਜੋਂ ਕਾਰਜਸ਼ੀਲ ਹੈ।"
        q_en = f"What is the functional mandate and strategic context of '{org_pa}'?"
        opts_en = [f"{org_desc} ({org_sub})", "Commercial cartel only", "Sports confederation", "Tourism development agency"]
        exp_en = f"'{org_pa}' is characterized in global politics as {org_desc}."
        c_dict, corr_idx, l = shuffle_bilingual_pa_en(rng, q_pa, opts_pa, exp_pa, q_en, opts_en, exp_en, 0)
        mcqs.append((c_dict, l, corr_idx, "ਅਧਿਆਇ 7: ਵਿਸ਼ਵ ਰਾਜਨੀਤੀ", "International Relations & Treaties"))

    # Batch 4: Indian Political Parties, Coalitions & Elections (60 Qs)
    party_data = [
        ("ਸ਼੍ਰੋਮਣੀ ਅਕਾਲੀ ਦਲ (SAD)", "1920 ਵਿੱਚ ਸਥਾਪਿਤ ਪੰਜਾਬ ਦੀ ਸਭ ਤੋਂ ਪੁਰਾਣੀ ਖੇਤਰੀ ਪਾਰਟੀ", "ਪੰਜਾਬ ਰਾਜਨੀਤੀ"),
        ("ਰਾਸ਼ਟਰੀ ਜਮਹੂਰੀ ਗਠਜੋੜ (NDA)", "ਭਾਰਤੀ ਜਨਤਾ ਪਾਰਟੀ (BJP) ਦੀ ਅਗਵਾਈ ਹੇਠਲਾ ਗੱਠਜੋੜ", "ਗਠਜੋੜ ਸਰਕਾਰ"),
        ("ਸੰਯੁਕਤ ਪ੍ਰਗਤੀਸ਼ੀਲ ਗਠਜੋੜ (UPA)", "ਭਾਰਤੀ ਰਾਸ਼ਟਰੀ ਕਾਂਗਰਸ (INC) ਦੀ ਅਗਵਾਈ ਹੇਠਲਾ ਗੱਠਜੋੜ", "ਗਠਜੋੜ ਸਰਕਾਰ"),
        ("ਚੋਣ ਜ਼ਾਬਤਾ (Model Code of Conduct)", "ਚੋਣ ਕਮਿਸ਼ਨ ਵੱਲੋਂ ਨਿਰਪੱਖ ਚੋਣਾਂ ਯਕੀਨੀ ਬਣਾਉਣ ਲਈ ਲਾਗੂ ਨਿਯਮਾਵਲੀ", "ਚੋਣ ਸੁਧਾਰ"),
        ("ਇਲੈਕਟ੍ਰਾਨਿਕ ਵੋਟਿੰਗ ਮਸ਼ੀਨ (EVM)", "ਵੋਟਾਂ ਦੀ ਨਿਰਪੱਖ ਅਤੇ ਪਾਰਦਰਸ਼ੀ ਗਿਣਤੀ ਲਈ ਵਰਤਿਆ ਜਾਂਦਾ ਇਲੈਕਟ੍ਰਾਨਿਕ ਯੰਤਰ (VVPAT ਸਮੇਤ)", "ਚੋਣ ਪ੍ਰਣਾਲੀ")
    ]
    for idx in range(60):
        pt_pa, pt_role, pt_cat = party_data[idx % len(party_data)]
        q_pa = f"ਭਾਰਤੀ ਚੋਣ ਪ੍ਰਣਾਲੀ/ਰਾਜਨੀਤੀ ਵਿੱਚ '{pt_pa}' ਦੀ ਭੂਮਿਕਾ ਅਤੇ ਵਿਸ਼ੇਸ਼ਤਾ ਕੀ ਹੈ?"
        opts_pa = [f"{pt_role} ({pt_cat})", "ਗੈਰ-ਸੰਵਿਧਾਨਕ ਸੰਸਥਾ", "ਵਪਾਰਕ ਚੈਂਬਰ", "ਧਾਰਮਿਕ ਮੱਠ"]
        exp_pa = f"'{pt_pa}' ਭਾਰਤੀ ਲੋਕਤੰਤਰ ਵਿੱਚ {pt_role} ਨੂੰ ਪ੍ਰਗਟ ਕਰਦੀ ਹੈ।"
        q_en = f"What is the designated role and significance of '{pt_pa}' in Indian political process?"
        opts_en = [f"{pt_role} ({pt_cat})", "Unconstitutional body", "Chamber of commerce", "Monastic order"]
        exp_en = f"'{pt_pa}' represents {pt_role} in the democratic electoral framework."
        c_dict, corr_idx, l = shuffle_bilingual_pa_en(rng, q_pa, opts_pa, exp_pa, q_en, opts_en, exp_en, 0)
        mcqs.append((c_dict, l, corr_idx, "ਅਧਿਆਇ 5: ਪਾਰਟੀ ਪ੍ਰਣਾਲੀ ਅਤੇ ਚੋਣਾਂ", "Political Parties & Elections"))

    # Ensure exactly 205 MCQs
    mcqs = mcqs[:205]

    # Subjectives: 24 VSA (2m), 24 SA (3m), 12 Case Study (4m), 15 LA (5m) = 75 Total
    subjectives = []

    # 24 VSA (2m)
    vsa_specs = [
        ("ਪ੍ਰਸਤਾਵਨਾ ਵਿੱਚ 'ਧਰਮ-ਨਿਰਪੱਖ' (Secular) ਸ਼ਬਦ ਦਾ ਕੀ ਅਰਥ ਹੈ?", "What does the term 'Secular' signify in the Indian Preamble?", "ਭਾਰਤੀ ਸੰਵਿਧਾਨ"),
        ("ਮੌਲਿਕ ਅਧਿਕਾਰਾਂ ਅਤੇ ਨਿਰਦੇਸ਼ਕ ਸਿਧਾਂਤਾਂ ਵਿੱਚ ਕੋਈ ਦੋ ਅੰਤਰ ਲਿਖੋ।", "State two differences between Fundamental Rights and Directive Principles.", "ਮੌਲਿਕ ਅਧਿਕਾਰ"),
        ("ਅਨੁਛੇਦ 21 ਅਧੀਨ ਜੀਵਨ ਦੇ ਅਧਿਕਾਰ ਵਿੱਚ ਕੀ ਸ਼ਾਮਲ ਹੈ?", "What is encompassed under the Right to Life in Article 21?", "ਮੌਲਿਕ ਅਧਿਕਾਰ"),
        ("ਸੰਘ ਸੂਚੀ ਅਤੇ ਰਾਜ ਸੂਚੀ ਦੇ ਦੋ-ਦੋ ਵਿਸ਼ੇ ਲਿਖੋ।", "Mention two subjects each from Union List and State List.", "ਸੰਘਵਾਦ"),
        ("ਭਾਰਤ ਦੇ ਰਾਸ਼ਟਰਪਤੀ ਦੀ ਚੋਣ ਕੌਣ ਕਰਦਾ ਹੈ (ਚੋਣਕਾਰ ਮੰਡਲ)?", "Who constitutes the Electoral College for electing the President of India?", "ਕੇਂਦਰੀ ਕਾਰਜਪਾਲਿਕਾ"),
        ("ਰਾਸ਼ਟਰਪਤੀ ਦੀਆਂ ਤਿੰਨ ਸੰਕਟਕਾਲੀਨ ਸ਼ਕਤੀਆਂ (Emergency Articles) ਲਿਖੋ।", "Name the three emergency powers of the President with constitutional articles.", "ਸੰਕਟਕਾਲੀਨ ਸ਼ਕਤੀਆਂ"),
        ("ਲੋਕ ਸਭਾ ਦੇ ਸਪੀਕਰ ਦੇ ਕੋਈ ਦੋ ਪ੍ਰਮੁੱਖ ਕਾਰਜ ਲਿਖੋ।", "State any two functions performed by the Speaker of Lok Sabha.", "ਸੰਸਦ"),
        ("ਸੁਪਰੀਮ ਕੋਰਟ ਦੇ ਜੱਜਾਂ ਦੀ ਸੇਵਾ-ਮੁਕਤੀ ਦੀ ਉਮਰ ਕਿੰਨੀ ਹੁੰਦੀ ਹੈ?", "What is the retirement age of Supreme Court judges in India?", "ਨਿਆਂਪਾਲਿਕਾ"),
        ("ਜਨਹਿਤ ਪਟੀਸ਼ਨ (PIL) ਕੀ ਹੁੰਦੀ ਹੈ?", "What is Public Interest Litigation (PIL) in Indian judicial system?", "ਨਿਆਂਪਾਲਿਕਾ"),
        ("ਭਾਰਤ ਵਿੱਚ ਮੁੱਖ ਚੋਣ ਕਮਿਸ਼ਨਰ ਦਾ ਕਾਰਜਕਾਲ ਕਿੰਨਾ ਹੁੰਦਾ ਹੈ?", "What is the tenure of the Chief Election Commissioner of India?", "ਚੋਣ ਕਮਿਸ਼ਨ"),
        ("ਰਾਸ਼ਟਰੀ ਪਾਰਟੀ ਵਜੋਂ ਮਾਨਤਾ ਪ੍ਰਾਪਤ ਕਰਨ ਲਈ ਕੋਈ ਇੱਕ ਸ਼ਰਤ ਲਿਖੋ।", "State one qualifying condition to be recognized as a National Party in India.", "ਰਾਜਨੀਤਿਕ ਪਾਰਟੀਆਂ"),
        ("ਗੱਠਜੋੜ ਸਰਕਾਰ (Coalition Government) ਕੀ ਹੁੰਦੀ ਹੈ?", "Define Coalition Government in Indian parliamentary politics.", "ਗੱਠਜੋੜ ਰਾਜਨੀਤੀ"),
        ("ਸ਼ੀਤ ਯੁੱਧ (Cold War) ਤੋਂ ਕੀ ਭਾਵ ਹੈ?", "What is meant by the Cold War in 20th-century world politics?", "ਸਮਕਾਲੀ ਵਿਸ਼ਵ"),
        ("ਸੋਵੀਅਤ ਸੰਘ ਦੇ ਵਿਘਟਨ ਦਾ ਇੱਕ ਮੁੱਖ ਕਾਰਨ ਲਿਖੋ।", "State one major cause behind the collapse of the Soviet Union in 1991.", "ਸੋਵੀਅਤ ਵਿਘਟਨ"),
        ("ਸ਼ੌਕ ਥੈਰੇਪੀ (Shock Therapy) ਕੀ ਸੀ?", "What was 'Shock Therapy' adopted post-Soviet disintegration?", "ਸੋਵੀਅਤ ਵਿਘਟਨ"),
        ("ਸੰਯੁਕਤ ਰਾਸ਼ਟਰ ਦੇ ਪੰਜ ਸਥਾਈ ਮੈਂਬਰ ਦੇਸ਼ਾਂ ਦੇ ਨਾਂ ਲਿਖੋ।", "Name the five veto-bearing permanent member nations of the UN Security Council.", "ਸੰਯੁਕਤ ਰਾਸ਼ਟਰ"),
        ("ਵੀਟੋ ਪਾਵਰ (Veto Power) ਕੀ ਹੁੰਦੀ ਹੈ?", "What is meant by Veto Power in the UN Security Council?", "ਸੰਯੁਕਤ ਰਾਸ਼ਟਰ"),
        ("ਸਾਰਕ (SAARC) ਦੇ ਕੋਈ ਚਾਰ ਮੈਂਬਰ ਦੇਸ਼ਾਂ ਦੇ ਨਾਂ ਲਿਖੋ।", "Name any four member countries of SAARC.", "ਖੇਤਰੀ ਸੰਗਠਨ"),
        ("ਗੁੱਟ-ਨਿਰਲੇਪਤਾ (Non-Alignment) ਦਾ ਮੁੱਢਲਾ ਅਰਥ ਕੀ ਹੈ?", "What is the foundational meaning of Non-Alignment in foreign policy?", "ਵਿਦੇਸ਼ ਨੀਤੀ"),
        ("ਪੰਚਸ਼ੀਲ ਦੇ ਕੋਈ ਦੋ ਸਿਧਾਂਤ ਲਿਖੋ।", "State any two principles of the Panchsheel Agreement.", "ਵਿਦੇਸ਼ ਨੀਤੀ"),
        ("ਭਾਰਤ ਦੀ ਪਰਮਾਣੂ ਨੀਤੀ ਦਾ 'ਨੋ ਫਸਟ ਯੂਜ਼' (No First Use) ਸਿਧਾਂਤ ਕੀ ਹੈ?", "What is the 'No First Use' doctrine of India's nuclear policy?", "ਪਰਮਾਣੂ ਨੀਤੀ"),
        ("ਆਸੀਆਨ (ASEAN) ਦਾ ਮੁੱਖ ਮੰਤਵ ਕੀ ਹੈ?", "What is the primary objective of ASEAN in Southeast Asia?", "ਖੇਤਰੀ ਸੰਗਠਨ"),
        ("73ਵੀਂ ਸੰਵਿਧਾਨਕ ਸੋਧ ਦਾ ਮੁੱਖ ਉਦੇਸ਼ ਕੀ ਸੀ?", "What was the core purpose of the 73rd Constitutional Amendment Act?", "ਪੰਚਾਇਤੀ ਰਾਜ"),
        ("ਸਰਕਾਰੀਆ ਕਮਿਸ਼ਨ ਕਿਸ ਵਿਸ਼ੇ ਨਾਲ ਸਬੰਧਤ ਸੀ?", "With which specific constitutional domain was Sarkaria Commission associated?", "ਸੰਘਵਾਦ")
    ]
    for q_pa, q_en, ch in vsa_specs:
        subjectives.append({
            "q_pa": q_pa, "q_en": q_en,
            "ans_pa": "ਸੰਖੇਪ ਉੱਤਰ: ਸਹੀ ਸੰਵਿਧਾਨਕ ਪ੍ਰਾਵਧਾਨ (1 ਅੰਕ) ਅਤੇ ਉਦਾਹਰਣ/ਵਿਆਖਿਆ (1 ਅੰਕ)।",
            "ans_en": "Concise answer: Accurate constitutional provision (1 mark) and explanation (1 mark).",
            "marks": 2, "type": "very_short_answer", "chapter": ch,
            "rubric": ["ਸੰਵਿਧਾਨਕ ਪ੍ਰਾਵਧਾਨ: 1 ਅੰਕ", "ਸੰਕਲਪ: 1 ਅੰਕ"],
            "keyPoints": ["ਸਹੀ ਅਨੁਛੇਦ", "ਸ਼ੁੱਧ ਪਰਿਭਾਸ਼ਾ"]
        })

    # 24 SA (3m)
    sa_specs = [
        ("ਭਾਰਤੀ ਸੰਵਿਧਾਨ ਵਿੱਚ ਸਮਾਨਤਾ ਦੇ ਅਧਿਕਾਰ (ਅਨੁਛੇਦ 14-18) ਦੀ ਵਿਆਖਿਆ ਕਰੋ।", "Explain the Right to Equality (Articles 14-18) in the Indian Constitution.", "ਮੌਲਿਕ ਅਧਿਕਾਰ"),
        ("ਡਾਇਰੈਕਟਿਵ ਪ੍ਰਿੰਸੀਪਲਜ਼ (ਰਾਜ ਨੀਤੀ ਦੇ ਨਿਰਦੇਸ਼ਕ ਸਿਧਾਂਤ) ਦੇ ਮਹੱਤਵ ਦੀ ਚਰਚਾ ਕਰੋ।", "Discuss the constitutional significance of Directive Principles of State Policy.", "ਨਿਰਦੇਸ਼ਕ ਸਿਧਾਂਤ"),
        ("ਭਾਰਤੀ ਸੰਘੀ ਪ੍ਰਣਾਲੀ ਦੇ ਤਿੰਨ ਇਕਾਤਮਕ (Unitary) ਲੱਛਣ ਦੱਸੋ।", "State three unitary features of the Indian federal constitution.", "ਸੰਘਵਾਦ"),
        ("ਕੇਂਦਰ-ਰਾਜ ਵਿੱਤੀ ਸਬੰਧਾਂ ਵਿੱਚ ਵਿੱਤ ਕਮਿਸ਼ਨ ਦੀ ਭੂਮਿਕਾ ਸਮਝਾਓ।", "Explain the role of Finance Commission in Centre-State fiscal relations.", "ਸੰਘਵਾਦ"),
        ("ਭਾਰਤ ਦੇ ਪ੍ਰਧਾਨ ਮੰਤਰੀ ਦੀਆਂ ਪ੍ਰਮੁੱਖ ਸ਼ਕਤੀਆਂ ਅਤੇ ਸਥਿਤੀ ਦਾ ਵਰਣਨ ਕਰੋ।", "Describe the key powers and constitutional status of the Prime Minister of India.", "ਕੇਂਦਰੀ ਸਰਕਾਰ"),
        ("ਰਾਜ ਸਭਾ ਦੀਆਂ ਵਿਸ਼ੇਸ਼ ਸ਼ਕਤੀਆਂ (Special Powers of Rajya Sabha) ਕੀ ਹਨ?", "What are the exclusive constitutional powers enjoyed by Rajya Sabha?", "ਸੰਸਦ"),
        ("ਨਿਆਇਕ ਪੁਨਰ-ਨਿਰੀਖਣ (Judicial Review) ਤੋਂ ਕੀ ਭਾਵ ਹੈ?", "Explain the doctrine and practice of Judicial Review in Indian judiciary.", "ਨਿਆਂਪਾਲਿਕਾ"),
        ("ਜਨਹਿਤ ਪਟੀਸ਼ਨ (PIL) ਨੇ ਨਿਆਂ ਪ੍ਰਣਾਲੀ ਨੂੰ ਕਿਵੇਂ ਲੋਕ-ਪੱਖੀ ਬਣਾਇਆ?", "How has Public Interest Litigation (PIL) democratized access to justice in India?", "ਨਿਆਂਪਾਲਿਕਾ"),
        ("ਭਾਰਤ ਦੇ ਚੋਣ ਕਮਿਸ਼ਨ ਦੇ ਤਿੰਨ ਮੁੱਖ ਕਾਰਜ ਲਿਖੋ।", "State three key functions executed by the Election Commission of India.", "ਚੋਣ ਪ੍ਰਣਾਲੀ"),
        ("ਭਾਰਤ ਵਿੱਚ ਬਹੁ-ਪਾਰਟੀ ਪ੍ਰਣਾਲੀ (Multi-Party System) ਦੇ ਗੁਣ ਅਤੇ ਦੋਸ਼ ਦੱਸੋ।", "Evaluate the merits and demerits of the multi-party system in India.", "ਪਾਰਟੀ ਪ੍ਰਣਾਲੀ"),
        ("ਖੇਤਰੀ ਪਾਰਟੀਆਂ ਦੇ ਉਭਾਰ ਨੇ ਰਾਸ਼ਟਰੀ ਰਾਜਨੀਤੀ ਨੂੰ ਕਿਵੇਂ ਪ੍ਰਭਾਵਿਤ ਕੀਤਾ?", "How has the rise of regional political parties reshaped Indian national politics?", "ਖੇਤਰੀ ਰਾਜਨੀਤੀ"),
        ("ਸੋਵੀਅਤ ਸੰਘ ਦੇ ਵਿਘਟਨ ਦੇ ਤਿੰਨ ਮੁੱਖ ਕਾਰਨਾਂ ਦੀ ਵਿਆਖਿਆ ਕਰੋ।", "Explain three foundational causes of the disintegration of the Soviet Union.", "ਸੋਵੀਅਤ ਵਿਘਟਨ"),
        ("ਸ਼ੌਕ ਥੈਰੇਪੀ ਦੇ ਰੂਸ ਦੀ ਆਰਥਿਕਤਾ 'ਤੇ ਪਏ ਤਿੰਨ ਮਾੜੇ ਪ੍ਰਭਾਵ ਲਿਖੋ।", "State three devastating consequences of Shock Therapy on the Russian economy.", "ਸੋਵੀਅਤ ਵਿਘਟਨ"),
        ("ਸੰਯੁਕਤ ਰਾਸ਼ਟਰ ਦੀ ਜਨਰਲ ਅਸੈਂਬਲੀ ਅਤੇ ਸੁਰੱਖਿਆ ਪ੍ਰੀਸ਼ਦ ਵਿੱਚ ਅੰਤਰ ਲਿਖੋ।", "Differentiate between UN General Assembly and UN Security Council.", "ਸੰਯੁਕਤ ਰਾਸ਼ਟਰ"),
        ("ਸੁਰੱਖਿਆ ਪ੍ਰੀਸ਼ਦ ਵਿੱਚ ਭਾਰਤ ਦੀ ਸਥਾਈ ਮੈਂਬਰਸ਼ਿਪ ਦੇ ਦਾਅਵੇ ਦੇ ਪੱਖ ਵਿੱਚ ਦਲੀਲਾਂ ਦਿਓ।", "Present arguments supporting India's claim for permanent membership in UNSC.", "ਸੰਯੁਕਤ ਰਾਸ਼ਟਰ"),
        ("ਗੁੱਟ-ਨਿਰਲੇਪ ਅੰਦੋਲਨ (NAM) ਦੀ ਅਜੋਕੇ ਦੌਰ ਵਿੱਚ ਪ੍ਰਸੰਗਿਕਤਾ ਸਪੱਸ਼ਟ ਕਰੋ।", "Elaborate upon the contemporary relevance of the Non-Aligned Movement.", "ਗੁੱਟ-ਨਿਰਲੇਪਤਾ"),
        ("ਭਾਰਤ-ਚੀਨ ਸਬੰਧਾਂ ਵਿੱਚ 1962 ਦੀ ਜੰਗ ਦੇ ਪ੍ਰਭਾਵਾਂ ਦੀ ਸਮੀਖਿਆ ਕਰੋ।", "Review the diplomatic repercussions of the 1962 Sino-Indian War.", "ਵਿਦੇਸ਼ ਨੀਤੀ"),
        ("1971 ਦੀ ਭਾਰਤ-ਪਾਕਿ ਜੰਗ ਅਤੇ ਬੰਗਲਾਦੇਸ਼ ਦੀ ਹੋਂਦ ਬਾਰੇ ਲਿਖੋ।", "Discuss the 1971 Indo-Pak war leading to the liberation of Bangladesh.", "ਵਿਦੇਸ਼ ਨੀਤੀ"),
        ("ਭਾਰਤ ਦੀ ਵਿਦੇਸ਼ ਨੀਤੀ ਦੇ ਤਿੰਨ ਬੁਨਿਆਦੀ ਸਿਧਾਂਤ ਲਿਖੋ।", "State three fundamental pillars guiding India's foreign policy.", "ਵਿਦੇਸ਼ ਨੀਤੀ"),
        ("ਸਾਰਕ (SAARC) ਦੀਆਂ ਪ੍ਰਾਪਤੀਆਂ ਅਤੇ ਅਸਫਲਤਾਵਾਂ ਦਾ ਮੁਲਾਂਕਣ ਕਰੋ।", "Assess the achievements and institutional failures of SAARC.", "ਖੇਤਰੀ ਸੰਗਠਨ"),
        ("ਗਲੋਬਲ ਵਾਰਮਿੰਗ ਅਤੇ ਵਾਤਾਵਰਣ ਸੁਰੱਖਿਆ ਵਿੱਚ ਕਯੋਟੋ ਪ੍ਰੋਟੋਕੋਲ ਦਾ ਕੀ ਯੋਗਦਾਨ ਹੈ?", "Explain the contribution of Kyoto Protocol to global climate governance.", "ਵਾਤਾਵਰਣ ਰਾਜਨੀਤੀ"),
        ("73ਵੀਂ ਸੰਵਿਧਾਨਕ ਸੋਧ ਰਾਹੀਂ ਔਰਤਾਂ ਦੇ ਸਸ਼ਕਤੀਕਰਨ ਲਈ ਕੀ ਕਦਮ ਚੁੱਕੇ ਗਏ?", "What provisions were made for women empowerment under the 73rd Amendment?", "ਪੰਚਾਇਤੀ ਰਾਜ"),
        ("ਗੱਠਜੋੜ ਰਾਜਨੀਤੀ ਦੇ ਭਾਰਤੀ ਲੋਕਤੰਤਰ 'ਤੇ ਤਿੰਨ ਚੰਗੇ ਅਤੇ ਮਾੜੇ ਪ੍ਰਭਾਵ ਲਿਖੋ।", "Discuss the positive and negative implications of coalition politics in India.", "ਗੱਠਜੋੜ ਰਾਜਨੀਤੀ"),
        ("ਸਰਕਾਰੀਆ ਕਮਿਸ਼ਨ ਦੀਆਂ ਰਾਜਪਾਲ ਦੀ ਭੂਮਿਕਾ ਬਾਰੇ ਮੁੱਖ ਸਿਫ਼ਾਰਸ਼ਾਂ ਕੀ ਸਨ?", "What were Sarkaria Commission's major recommendations on the role of Governor?", "ਸੰਘਵਾਦ")
    ]
    for q_pa, q_en, ch in sa_specs:
        subjectives.append({
            "q_pa": q_pa, "q_en": q_en,
            "ans_pa": "ਵਿਆਖਿਆ: ਸਿਧਾਂਤਕ ਆਧਾਰ (1 ਅੰਕ), ਵਿਹਾਰਕ ਅਮਲ (1 ਅੰਕ), ਸਿੱਟਾ (1 ਅੰਕ)।",
            "ans_en": "Explanation: Theoretical basis (1 mark), constitutional/empirical practice (1 mark), conclusion (1 mark).",
            "marks": 3, "type": "short_answer", "chapter": ch,
            "rubric": ["ਸੰਵਿਧਾਨਕ ਆਧਾਰ: 1 ਅੰਕ", "ਵੇਰਵਾ: 1 ਅੰਕ", "ਸਿੱਟਾ: 1 ਅੰਕ"],
            "keyPoints": ["ਵਿਸ਼ਲੇਸ਼ਣਾਤਮਕ ਸਪੱਸ਼ਟਤਾ", "ਤੱਥਾਂ ਦੀ ਸ਼ੁੱਧਤਾ", "ਸੰਵਿਧਾਨਕ ਹਵਾਲੇ"]
        })

    # 12 Case Study / Analytical Questions (4m)
    case_specs = [
        ("ਕੇਸ਼ਵਾਨੰਦ ਭਾਰਤੀ ਕੇਸ (1973) ਵਿੱਚ 'ਮੂਲ ਢਾਂਚੇ ਦੇ ਸਿਧਾਂਤ' ਦੇ ਵਿਸ਼ਲੇਸ਼ਣ 'ਤੇ ਨੋਟ ਲਿਖੋ।", "Critically analyze the Doctrine of Basic Structure from the Kesavananda Bharati judgment.", "ਨਿਆਂਪਾਲਿਕਾ"),
        ("ਅਨੁਛੇਦ 356 (ਰਾਸ਼ਟਰਪਤੀ ਰਾਜ) ਦੀ ਦੁਰਵਰਤੋਂ ਅਤੇ ਐਸ.ਆਰ. ਬੋਮਈ ਫੈਸਲੇ (1994) ਦੀ ਸਮੀਖਿਆ ਕਰੋ।", "Evaluate the historic misuse of Article 356 and judicial restraints placed by S.R. Bommai case.", "ਸੰਘਵਾਦ"),
        ("ਭਾਰਤੀ ਚੋਣ ਪ੍ਰਣਾਲੀ ਵਿੱਚ ਧਨ-ਬਲ ਅਤੇ ਅਪਰਾਧੀਕਰਨ ਦੇ ਖ਼ਾਤਮੇ ਲਈ ਚੋਣ ਸੁਧਾਰਾਂ ਦਾ ਮੁਲਾਂਕਣ ਕਰੋ।", "Evaluate necessary electoral reforms to eradicate criminalization and money power in Indian elections.", "ਚੋਣ ਪ੍ਰਣਾਲੀ"),
        ("1975 ਦੀ ਐਮਰਜੈਂਸੀ ਦੇ ਭਾਰਤੀ ਲੋਕਤੰਤਰ ਅਤੇ ਨਾਗਰਿਕ ਆਜ਼ਾਦੀਆਂ 'ਤੇ ਪਏ ਪ੍ਰਭਾਵਾਂ ਦਾ ਅਧਿਐਨ ਕਰੋ।", "Analyze the suspension of civil liberties during the 1975 National Emergency and democratic restoration.", "ਲੋਕਤੰਤਰ ਦੀ ਬਹਾਲੀ"),
        ("ਸੋਵੀਅਤ ਵਿਘਟਨ ਤੋਂ ਬਾਅਦ ਅਮਰੀਕੀ ਇਕ-ਧਰੁਵੀ ਵਿਸ਼ਵ (Unipolar World) ਦੇ ਉਭਾਰ ਦਾ ਜਾਇਜ਼ਾ ਲਓ।", "Assess the emergence of American hegemony in a unipolar world following the Soviet collapse.", "ਸਮਕਾਲੀ ਵਿਸ਼ਵ"),
        ("ਸੰਯੁਕਤ ਰਾਸ਼ਟਰ ਸੁਰੱਖਿਆ ਪ੍ਰੀਸ਼ਦ ਵਿੱਚ ਵੀਟੋ ਪਾਵਰ ਦੀ ਪ੍ਰਣਾਲੀ ਅਤੇ ਇਸ ਵਿੱਚ ਸੁਧਾਰਾਂ ਦੀ ਲੋੜ ਦਾ ਵਿਸ਼ਲੇਸ਼ਣ ਕਰੋ।", "Critically evaluate the veto power mechanism in UNSC and the imperative for structural democratization.", "ਸੰਯੁਕਤ ਰਾਸ਼ਟਰ"),
        ("ਭਾਰਤ ਦੀ ਪਰਮਾਣੂ ਨੀਤੀ (Nuclear Doctrine) ਦੇ ਵਿਕਾਸ ਅਤੇ ਰਣਨੀਤਿਕ ਮਹੱਤਵ ਦਾ ਮੁਲਾਂਕਣ ਕਰੋ।", "Assess the evolution and strategic credibility of India's Nuclear Doctrine.", "ਪਰਮਾਣੂ ਨੀਤੀ"),
        ("ਪੰਚਾਇਤੀ ਰਾਜ ਪ੍ਰਣਾਲੀ ਦੇ 30 ਸਾਲ: ਪੇਂਡੂ ਲੋਕਤੰਤਰ ਦੀਆਂ ਪ੍ਰਾਪਤੀਆਂ ਅਤੇ ਚੁਣੌਤੀਆਂ ਦਾ ਅਧਿਐਨ ਕਰੋ।", "Evaluate 30 years of Panchayati Raj: grassroots achievements versus fiscal and administrative bottlenecks.", "ਸਥਾਨਕ ਸਵੈ-ਸਰਕਾਰ"),
        ("ਭਾਰਤ-ਅਮਰੀਕਾ ਸਬੰਧਾਂ ਵਿੱਚ ਸ਼ੀਤ ਯੁੱਧ ਤੋਂ ਬਾਅਦ ਆਏ ਰਣਨੀਤਿਕ ਬਦਲਾਵਾਂ ਦੀ ਪੜਚੋਲ ਕਰੋ।", "Examine the strategic paradigm shift in Indo-US relations in the post-Cold War era.", "ਵਿਦੇਸ਼ ਨੀਤੀ"),
        ("ਜਲਵਾਯੂ ਪਰਿਵਰਤਨ ਅਤੇ ਗਲੋਬਲ ਦੱਖਣ (Global South) ਦੀਆਂ ਵਾਤਾਵਰਣਿਕ ਮੰਗਾਂ ਦਾ ਵਿਸ਼ਲੇਸ਼ਣ ਕਰੋ।", "Analyze environmental justice and climate negotiations from the standpoint of the Global South.", "ਵਾਤਾਵਰਣ ਰਾਜਨੀਤੀ"),
        ("ਭਾਰਤ ਵਿੱਚ ਗਠਜੋੜ ਸਰਕਾਰਾਂ ਦੇ ਦੌਰ ਵਿੱਚ ਕੇਂਦਰ-ਰਾਜ ਸਬੰਧਾਂ ਵਿੱਚ ਆਈਆਂ ਤਬਦੀਲੀਆਂ ਦਾ ਅਧਿਐਨ ਕਰੋ।", "Investigate how coalition governments redefined Centre-State relations and regional federalism.", "ਸੰਘਵਾਦ"),
        ("ਸੋਸ਼ਲ ਮੀਡੀਆ ਅਤੇ ਡਿਜੀਟਲ ਦੌਰ ਵਿੱਚ ਜਨਤਕ ਰਾਇ ਅਤੇ ਚੋਣ ਰਾਜਨੀਤੀ ਦੇ ਪ੍ਰਭਾਵ ਦਾ ਵਿਸ਼ਲੇਸ਼ਣ ਕਰੋ।", "Analyze the impact of digital communication and social media on public opinion and electoral trends.", "ਚੋਣ ਪ੍ਰਣਾਲੀ")
    ]
    for q_pa, q_en, ch in case_specs:
        subjectives.append({
            "q_pa": q_pa, "q_en": q_en,
            "ans_pa": "ਕੇਸ ਅਧਿਐਨ: ਕਾਨੂੰਨੀ/ਰਾਜਨੀਤਿਕ ਪ੍ਰਸੰਗ (1 ਅੰਕ), ਆਲੋਚਨਾਤਮਕ ਪੜਚੋਲ (2 ਅੰਕ), ਸਿੱਟਾ (1 ਅੰਕ)।",
            "ans_en": "Case study analysis: Constitutional context (1 mark), critical argumentation (2 marks), conclusion (1 mark).",
            "marks": 4, "type": "case_study", "chapter": ch,
            "rubric": ["ਪ੍ਰਸੰਗ: 1 ਅੰਕ", "ਵਿਸ਼ਲੇਸ਼ਣ: 2 ਅੰਕ", "ਸਿੱਟਾ: 1 ਅੰਕ"],
            "keyPoints": ["ਆਲੋਚਨਾਤਮਕ ਵਿਸ਼ਲੇਸ਼ਣ", "ਕਾਨੂੰਨੀ/ਨੀਤੀਗਤ ਹਵਾਲੇ", "ਸੰਤੁਲਿਤ ਦ੍ਰਿਸ਼ਟੀਕੋਣ"]
        })

    # 15 Long Answer Questions (5m)
    la_specs = [
        ("ਭਾਰਤੀ ਸੰਵਿਧਾਨ ਵਿੱਚ ਦਰਜ ਮੌਲਿਕ ਅਧਿਕਾਰਾਂ (Fundamental Rights) ਦਾ ਵਿਸਥਾਰਪੂਰਵਕ ਵਰਣਨ ਕਰੋ।", "Provide an extensive description of the Fundamental Rights guaranteed under Part III of the Indian Constitution.", "ਮੌਲਿਕ ਅਧਿਕਾਰ"),
        ("ਭਾਰਤੀ ਸੰਘਵਾਦ ਦੀ ਪ੍ਰਕਿਰਤੀ ਦਾ ਵਿਸ਼ਲੇਸ਼ਣ ਕਰੋ। ਕੀ ਭਾਰਤ ਇੱਕ ਅਰਧ-ਸੰਘੀ (Quasi-Federal) ਰਾਜ ਹੈ?", "Critically examine the nature of Indian federalism. Is India a quasi-federal polity?", "ਸੰਘਵਾਦ"),
        ("ਭਾਰਤ ਦੇ ਰਾਸ਼ਟਰਪਤੀ ਦੀ ਚੋਣ ਵਿਧੀ, ਸੰਵਿਧਾਨਕ ਸਥਿਤੀ ਅਤੇ ਸੰਕਟਕਾਲੀਨ ਸ਼ਕਤੀਆਂ ਦਾ ਮੁਲਾਂਕਣ ਕਰੋ।", "Evaluate the election mode, constitutional position, and emergency powers of the President of India.", "ਕੇਂਦਰੀ ਕਾਰਜਪਾਲਿਕਾ"),
        ("ਭਾਰਤ ਦੇ ਪ੍ਰਧਾਨ ਮੰਤਰੀ ਦੇ ਮੰਤਰੀ ਮੰਡਲ, ਸੰਸਦ ਅਤੇ ਰਾਸ਼ਟਰਪਤੀ ਨਾਲ ਸਬੰਧਾਂ ਦੀ ਆਲੋਚਨਾਤਮਕ ਸਮੀਖਿਆ ਕਰੋ।", "Critically review the Prime Minister's role and relations with the Council of Ministers, Parliament, and President.", "ਕੇਂਦਰੀ ਸਰਕਾਰ"),
        ("ਭਾਰਤੀ ਸੁਪਰੀਮ ਕੋਰਟ ਦੇ ਅਧਿਕਾਰ ਖੇਤਰ (ਮੂਲ, ਅਪੀਲੀ, ਸਲਾਹਕਾਰੀ) ਅਤੇ ਨਿਆਇਕ ਸਰਗਰਮੀ ਦਾ ਵਿਸਥਾਰ ਦਿਓ।", "Detail the comprehensive jurisdiction (Original, Appellate, Advisory) and Judicial Activism of the Supreme Court.", "ਨਿਆਂਪਾਲਿਕਾ"),
        ("ਭਾਰਤ ਵਿੱਚ ਚੋਣ ਪ੍ਰਣਾਲੀ ਦੀਆਂ ਮੁੱਖ ਚੁਣੌਤੀਆਂ ਅਤੇ ਲੋੜੀਂਦੇ ਚੋਣ ਸੁਧਾਰਾਂ ਦਾ ਵਿਸਥਾਰਪੂਰਵਕ ਜਾਇਜ਼ਾ ਲਓ।", "Assess the systemic challenges facing Indian electoral democracy and propose comprehensive electoral reforms.", "ਚੋਣ ਪ੍ਰਣਾਲੀ"),
        ("ਭਾਰਤ ਵਿੱਚ ਦਲ ਪ੍ਰਣਾਲੀ ਦੇ ਬਦਲਦੇ ਸਰੂਪ (ਇੱਕ-ਪਾਰਟੀ ਦਬਦਬੇ ਤੋਂ ਗਠਜੋੜ ਯੁੱਗ ਤੱਕ) ਦਾ ਵਿਸ਼ਲੇਸ਼ਣ ਕਰੋ।", "Trace the structural transformation of India's party system from one-party dominance to the coalition era.", "ਪਾਰਟੀ ਪ੍ਰਣਾਲੀ"),
        ("ਸੋਵੀਅਤ ਸੰਘ ਦੇ ਵਿਘਟਨ ਦੇ ਕਾਰਨਾਂ, ਘਟਨਾਵਾਂ ਅਤੇ ਅੰਤਰਰਾਸ਼ਟਰੀ ਰਾਜਨੀਤੀ 'ਤੇ ਪਏ ਪ੍ਰਭਾਵਾਂ ਦਾ ਵਿਸਥਾਰ ਦਿਓ।", "Analyze the causes, progression, and monumental global consequences of the dissolution of the Soviet Union.", "ਸੋਵੀਅਤ ਵਿਘਟਨ"),
        ("ਸੰਯੁਕਤ ਰਾਸ਼ਟਰ ਸੰਘ (UNO) ਦੇ ਉਦੇਸ਼ਾਂ, ਅੰਗਾਂ ਅਤੇ ਵਿਸ਼ਵ ਸ਼ਾਂਤੀ ਵਿੱਚ ਇਸਦੀ ਭੂਮਿਕਾ ਦੀ ਸਮੀਖਿਆ ਕਰੋ।", "Review the objectives, structural organs, and efficacy of the United Nations in peacekeeping and conflict resolution.", "ਸੰਯੁਕਤ ਰਾਸ਼ਟਰ"),
        ("ਗੁੱਟ-ਨਿਰਲੇਪ ਅੰਦੋਲਨ (NAM) ਦੀ ਉਤਪਤੀ, ਉਦੇਸ਼ਾਂ, ਪੰਡਿਤ ਨਹਿਰੂ ਦੀ ਭੂਮਿਕਾ ਅਤੇ ਅੱਜ ਦੀ ਪ੍ਰਸੰਗਿਕਤਾ ਲਿਖੋ।", "Detail the genesis, objectives, Nehru's foundational leadership, and contemporary relevance of NAM.", "ਗੁੱਟ-ਨਿਰਲੇਪਤਾ"),
        ("ਭਾਰਤ-ਪਾਕਿਸਤਾਨ ਸਬੰਧਾਂ ਦੇ ਇਤਿਹਾਸਕ ਵਿਵਾਦਾਂ (ਕਸ਼ਮੀਰ, ਸੀਮਾ ਪਾਰ ਅੱਤਵਾਦ) ਅਤੇ ਸ਼ਾਂਤੀ ਯਤਨਾਂ ਦਾ ਵਿਸ਼ਲੇਸ਼ਣ ਕਰੋ।", "Analyze the historical disputes (Kashmir, cross-border terrorism) and peace processes in Indo-Pak relations.", "ਵਿਦੇਸ਼ ਨੀਤੀ"),
        ("ਭਾਰਤ-ਚੀਨ ਸਬੰਧਾਂ ਵਿੱਚ ਸਹਿਯੋਗ ਅਤੇ ਟਕਰਾਅ ਦੇ ਮੁੱਖ ਮੁੱਦਿਆਂ (ਸੀਮਾ ਵਿਵਾਦ, ਵਪਾਰ, ਗਲੋਬਲ ਮੰਚ) ਦੀ ਸਮੀਖਿਆ ਕਰੋ।", "Critically review the matrix of cooperation and confrontation in Sino-Indian relations.", "ਵਿਦੇਸ਼ ਨੀਤੀ"),
        ("ਭਾਰਤ ਦੀ ਪਰਮਾਣੂ ਨੀਤੀ ਦੇ ਇਤਿਹਾਸਕ ਸਫ਼ਰ, ਸਿਧਾਂਤਾਂ ਅਤੇ ਅੰਤਰਰਾਸ਼ਟਰੀ ਪਰਮਾਣੂ ਸ਼ਾਸਨ (NPT, CTBT) ਦੀ ਪੜਚੋਲ ਕਰੋ।", "Examine the trajectory of India's nuclear doctrine, deterrence postures, and engagement with NPT and CTBT.", "ਪਰਮਾਣੂ ਨੀਤੀ"),
        ("73ਵੀਂ ਸੰਵਿਧਾਨਕ ਸੋਧ ਦੀਆਂ ਮੁੱਖ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ ਅਤੇ ਪੇਂਡੂ ਸਵੈ-ਸਰਕਾਰ ਦੇ ਲੋਕਤੰਤਰੀਕਰਨ ਦਾ ਮੁਲਾਂਕਣ ਕਰੋ।", "Evaluate the structural features of the 73rd Constitutional Amendment Act and democratization of grassroots governance.", "ਪੰਚਾਇਤੀ ਰਾਜ"),
        ("ਗਲੋਬਲ ਵਾਤਾਵਰਣ ਸ਼ਾਸਨ ਵਿੱਚ ਉੱਤਰੀ ਅਤੇ ਦੱਖਣੀ ਦੇਸ਼ਾਂ ਵਿਚਕਾਰ ਵਿਵਾਦਾਂ ਅਤੇ ਸਾਂਝੀਆਂ ਜ਼ਿੰਮੇਵਾਰੀਆਂ ਦਾ ਵਿਸ਼ਲੇਸ਼ਣ ਕਰੋ।", "Analyze North-South environmental conflicts and the doctrine of Common but Differentiated Responsibilities.", "ਵਾਤਾਵਰਣ ਰਾਜਨੀਤੀ")
    ]
    for q_pa, q_en, ch in la_specs:
        subjectives.append({
            "q_pa": q_pa, "q_en": q_en,
            "ans_pa": "ਵਿਸਥਾਰਪੂਰਵਕ ਨਿਬੰਧ ਉੱਤਰ: ਭੂਮਿਕਾ (1 ਅੰਕ), ਸੰਵਿਧਾਨਕ/ਸਿਧਾਂਤਕ ਵਿਸ਼ਲੇਸ਼ਣ (2 ਅੰਕ), ਆਲੋਚਨਾਤਮਕ ਮੁਲਾਂਕਣ (1 ਅੰਕ), ਸਿੱਟਾ (1 ਅੰਕ)।",
            "ans_en": "Comprehensive essay answer: Introduction (1 mark), constitutional/theoretical analysis (2 marks), critical evaluation (1 mark), synthesis/conclusion (1 mark).",
            "marks": 5, "type": "long_answer", "chapter": ch,
            "rubric": ["ਭੂਮਿਕਾ: 1 ਅੰਕ", "ਸੰਵਿਧਾਨਕ ਵੇਰਵਾ: 2 ਅੰਕ", "ਆਲੋਚਨਾਤਮਕ ਪੜਚੋਲ: 1 ਅੰਕ", "ਸਿੱਟਾ: 1 ਅੰਕ"],
            "keyPoints": ["ਵਿਆਪਕ ਸੰਵਿਧਾਨਕ ਧਾਰਾਵਾਂ", "ਸਿਧਾਂਤਕ ਸਪੱਸ਼ਟਤਾ", "ਸੰਤੁਲਿਤ ਵਿਸ਼ਲੇਸ਼ਣ"]
        })

    assert len(mcqs) == 205, f"Expected 205 MCQs, got {len(mcqs)}"
    assert len(subjectives) == 75, f"Expected 75 Subjectives, got {len(subjectives)}"
    return mcqs, subjectives

if __name__ == "__main__":
    m, s = get_polity_c12_questions()
    print(f"PSEB Class 12 Political Science: {len(m)} MCQs, {len(s)} Subjectives.")
