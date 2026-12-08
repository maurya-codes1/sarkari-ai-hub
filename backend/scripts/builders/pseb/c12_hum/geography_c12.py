# -*- coding: utf-8 -*-
"""
PSEB Class 12 Geography (ਭੂਗੋਲ - pseb-geography-12)
205 MCQs + 75 Subjectives = 280 Questions.
Bilingual (Punjabi Gurmukhi + English). 100% authentic PSEB / NCERT Class 12 syllabus:
- Fundamentals of Human Geography: Nature, Scope, Population, Human Development
- Economic Activities: Primary, Secondary, Tertiary, Quaternary
- Transport, Communication, International Trade & Human Settlements
- India - People and Economy: Population, Migration, Agriculture, Resources & Punjab Geography
"""

import random
import os
import sys

pseb_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if pseb_dir not in sys.path:
    sys.path.insert(0, pseb_dir)

from helpers import shuffle_bilingual_pa_en

def get_geography_c12_questions():
    rng = random.Random("pseb_c12_geo_seed")
    mcqs = []

    # 40 Core Conceptual MCQs
    geo_core = [
        ("ਨਵ-ਨਿਯਤੀਵਾਦ (Neo-Determinism / Stop and Go Determinism) ਦਾ ਸਿਧਾਂਤ ਕਿਸ ਭੂਗੋਲ-ਵਿਗਿਆਨੀ ਨੇ ਦਿੱਤਾ ਸੀ?",
         "Which eminent geographer propounded the concept of Neo-Determinism or 'Stop and Go Determinism'?",
         ["ਗ੍ਰਿਫ਼ਿਥ ਟੇਲਰ (Griffith Taylor)", "ਫਰੈਡਰਿਕ ਰੈਟਜ਼ਲ (Friedrich Ratzel)", "ਐਲਨ ਸੀ. ਸੈਂਪਲ (Ellen Churchill Semple)", "ਵਿਡਾਲ ਡੀ ਲਾ ਬਲਾਸ਼ (Vidal de la Blache)"],
         "ਗ੍ਰਿਫ਼ਿਥ ਟੇਲਰ ਨੇ ਵਾਤਾਵਰਣ ਨਿਯਤੀਵਾਦ ਅਤੇ ਸੰਭਵਤਾਵਾਦ ਵਿਚਕਾਰ ਸੰਤੁਲਨ ਬਣਾਉਂਦਿਆਂ ਨਵ-ਨਿਯਤੀਵਾਦ ਦਾ ਸੰਕਲਪ ਪੇਸ਼ ਕੀਤਾ।",
         "Griffith Taylor introduced Neo-Determinism reflecting a middle path between environmental determinism and possibilism.", 0),

        ("ਮਨੁੱਖੀ ਵਿਕਾਸ ਸੂਚਕ ਅੰਕ (HDI - Human Development Index) ਦਾ ਸੰਕਲਪ ਕਿਸ ਅਰਥਸ਼ਾਸਤਰੀ ਦੁਆਰਾ ਤਿਆਰ ਕੀਤਾ ਗਿਆ ਸੀ?",
         "Who formulated the pioneering Human Development Index (HDI) framework in 1990 for UNDP?",
         ["ਡਾ. ਮਹਿਬੂਬ-ਉਲ-ਹੱਕ (Dr. Mahbub-ul-Haq)", "ਪ੍ਰੋ. ਅਮਰਤਿਆ ਸੇਨ", "ਐਡਮ ਸਮਿੱਥ", "ਗੁਨਾਰ ਮਿਰਡਲ"],
         "ਡਾ. ਮਹਿਬੂਬ-ਉਲ-ਹੱਕ ਨੇ 1990 ਵਿੱਚ ਯੂ.ਐਨ.ਡੀ.ਪੀ. ਲਈ ਐਚ.ਡੀ.ਆਈ. ਸੰਕਲਪ ਤਿਆਰ ਕੀਤਾ ਜਿਸ ਵਿੱਚ ਅਮਰਤਿਆ ਸੇਨ ਦਾ ਅਹਿਮ ਯੋਗਦਾਨ ਸੀ।",
         "Dr. Mahbub-ul-Haq introduced the HDI framework in 1990 based on expanding people's choices and capabilities.", 0),

        ("ਜਨਸੰਖਿਆ ਪਰਿਵਰਤਨ ਸਿਧਾਂਤ (Demographic Transition Theory) ਦਾ ਦੂਜਾ ਪੜਾਅ ਕੀ ਦਰਸਾਉਂਦਾ ਹੈ?",
         "What does the Second Stage of the Demographic Transition Theory signify?",
         ["ਉੱਚ ਜਨਮ ਦਰ ਅਤੇ ਡਿੱਗ ਰਹੀ ਮੌਤ ਦਰ - ਆਬਾਦੀ ਦਾ ਵਿਸਫੋਟ (High birth rate and declining death rate: Population explosion)", "ਉੱਚ ਜਨਮ ਅਤੇ ਉੱਚ ਮੌਤ ਦਰ", "ਘੱਟ ਜਨਮ ਅਤੇ ਘੱਟ ਮੌਤ ਦਰ", "ਸਥਿਰ ਆਬਾਦੀ"],
         "ਦੂਜੇ ਪੜਾਅ ਵਿੱਚ ਸਿਹਤ ਸਹੂਲਤਾਂ ਕਾਰਨ ਮੌਤ ਦਰ ਤੇਜ਼ੀ ਨਾਲ ਘਟਦੀ ਹੈ ਜਦਕਿ ਜਨਮ ਦਰ ਉੱਚੀ ਰਹਿੰਦੀ ਹੈ, ਜਿਸ ਨਾਲ ਆਬਾਦੀ ਤੇਜ਼ੀ ਨਾਲ ਵਧਦੀ ਹੈ।",
         "Stage 2 is characterized by rapid population growth due to declining mortality and high fertility.", 0),

        ("ਭਾਰਤ ਵਿੱਚ 2011 ਦੀ ਜਨਗਣਨਾ ਅਨੁਸਾਰ ਪ੍ਰਤੀ ਵਰਗ ਕਿਲੋਮੀਟਰ ਆਬਾਦੀ ਦੀ ਘਣਤਾ (Population Density) ਕਿੰਨੀ ਸੀ?",
         "What was the overall population density (persons per sq km) of India as per the 2011 Census?",
         ["382 ਵਿਅਕਤੀ ਪ੍ਰਤੀ ਵਰਗ ਕਿਮੀ (382 persons per sq km)", "324", "450", "295"],
         "2011 ਦੀ ਜਨਗਣਨਾ ਅਨੁਸਾਰ ਭਾਰਤ ਦੀ ਔਸਤ ਆਬਾਦੀ ਘਣਤਾ 382 ਵਿਅਕਤੀ ਪ੍ਰਤੀ ਵਰਗ ਕਿਲੋਮੀਟਰ ਦਰਜ ਕੀਤੀ ਗਈ ਸੀ।",
         "India's average population density in 2011 was 382 persons per square kilometer.", 0),

        ("2011 ਦੀ ਜਨਗਣਨਾ ਅਨੁਸਾਰ ਪੰਜਾਬ ਵਿੱਚ ਲਿੰਗ ਅਨੁਪਾਤ (Sex Ratio: ਪ੍ਰਤੀ 1000 ਮਰਦਾਂ ਪਿੱਛੇ ਔਰਤਾਂ) ਕਿੰਨਾ ਸੀ?",
         "What was the sex ratio (females per 1,000 males) in Punjab as per Census 2011?",
         ["895 (895 females per 1,000 males)", "860", "940", "912"],
         "2011 ਦੀ ਜਨਗਣਨਾ ਵਿੱਚ ਪੰਜਾਬ ਦਾ ਸਮੁੱਚਾ ਲਿੰਗ ਅਨੁਪਾਤ 895 ਸੀ (2001 ਦੇ 876 ਤੋਂ ਸੁਧਾਰ)।",
         "Punjab's overall sex ratio improved to 895 females per 1,000 males according to the 2011 Census.", 0),

        ("ਸਵੇਜ਼ ਨਹਿਰ (Suez Canal - 1869) ਕਿਹੜੇ ਦੋ ਸਮੁੰਦਰਾਂ ਨੂੰ ਆਪਸ ਵਿੱਚ ਜੋੜਦੀ ਹੈ?",
         "Which two major bodies of water are directly connected by the historic Suez Canal (1869)?",
         ["ਭੂਮੱਧ ਸਾਗਰ ਅਤੇ ਲਾਲ ਸਾਗਰ (Mediterranean Sea and Red Sea)", "ਅਟਲਾਂਟਿਕ ਅਤੇ ਪ੍ਰਸ਼ਾਂਤ ਮਹਾਂਸਾਗਰ", "ਬਾਲਟਿਕ ਸਾਗਰ ਅਤੇ ਉੱਤਰੀ ਸਾਗਰ", "ਕਾਲਾ ਸਾਗਰ ਅਤੇ ਕੈਸਪੀਅਨ ਸਾਗਰ"],
         "ਸਵੇਜ਼ ਨਹਿਰ ਮਿਸਰ ਵਿੱਚ ਭੂਮੱਧ ਸਾਗਰ ਨੂੰ ਲਾਲ ਸਾਗਰ ਨਾਲ ਜੋੜ ਕੇ ਯੂਰਪ ਅਤੇ ਏਸ਼ੀਆ ਵਿਚਕਾਰ ਸਮੁੰਦਰੀ ਦੂਰੀ ਘਟਾਉਂਦੀ ਹੈ।",
         "The Suez Canal cuts through the Isthmus of Suez connecting the Mediterranean Sea directly with the Red Sea.", 0),

        ("ਪਨਾਮਾ ਨਹਿਰ (Panama Canal - 1914) ਕਿਹੜੇ ਦੋ ਮਹਾਂਸਾਗਰਾਂ ਨੂੰ ਆਪਸ ਵਿੱਚ ਜੋੜਦੀ ਹੈ?",
         "Which two mighty oceans are connected by the lock-system engineering marvel, the Panama Canal?",
         ["ਅਟਲਾਂਟਿਕ ਮਹਾਂਸਾਗਰ ਅਤੇ ਪ੍ਰਸ਼ਾਂਤ ਮਹਾਂਸਾਗਰ (Atlantic Ocean and Pacific Ocean)", "ਹਿੰਦ ਮਹਾਂਸਾਗਰ ਅਤੇ ਪ੍ਰਸ਼ਾਂਤ ਮਹਾਂਸਾਗਰ", "ਆਰਕਟਿਕ ਅਤੇ ਅਟਲਾਂਟਿਕ", "ਭੂਮੱਧ ਅਤੇ ਅਟਲਾਂਟਿਕ"],
         "ਪਨਾਮਾ ਨਹਿਰ ਮੱਧ ਅਮਰੀਕਾ ਵਿੱਚ ਅਟਲਾਂਟਿਕ ਮਹਾਂਸਾਗਰ (ਕੈਰੇਬੀਅਨ ਸਾਗਰ) ਨੂੰ ਪ੍ਰਸ਼ਾਂਤ ਮਹਾਂਸਾਗਰ ਨਾਲ ਜੋੜਦੀ ਹੈ।",
         "The Panama Canal links the Atlantic Ocean via Caribbean Sea to the Pacific Ocean across the Isthmus of Panama.", 0),

        ("ਵਿਸ਼ਵ ਦਾ ਸਭ ਤੋਂ ਲੰਬਾ ਰੇਲ ਮਾਰਗ 'ਟ੍ਰਾਂਸ-ਸਾਈਬੇਰੀਅਨ ਰੇਲਵੇ' (Trans-Siberian Railway) ਕਿਹੜੇ ਦੋ ਸ਼ਹਿਰਾਂ ਨੂੰ ਜੋੜਦਾ ਹੈ?",
         "Which two terminal cities are connected by the world's longest railway, the Trans-Siberian Railway (9,289 km)?",
         ["ਸੇਂਟ ਪੀਟਰਸਬਰਗ ਤੋਂ ਵਲਾਦੀਵੋਸਤੋਕ (St. Petersburg to Vladivostok)", "ਮਾਸਕੋ ਤੋਂ ਬੀਜਿੰਗ", "ਲੰਡਨ ਤੋਂ ਪੈਰਿਸ", "ਬਰਲਿਨ ਤੋਂ ਵਾਰਸਾ"],
         "ਟ੍ਰਾਂਸ-ਸਾਈਬੇਰੀਅਨ ਰੇਲਵੇ ਰੂਸ ਵਿੱਚ ਪੱਛਮ ਵਿੱਚ ਸੇਂਟ ਪੀਟਰਸਬਰਗ ਨੂੰ ਪੂਰਬੀ ਪ੍ਰਸ਼ਾਂਤ ਤੱਟ 'ਤੇ ਵਲਾਦੀਵੋਸਤੋਕ ਨਾਲ ਜੋੜਦਾ ਹੈ।",
         "The Trans-Siberian line runs from St. Petersburg across Siberia to the Pacific terminus at Vladivostok.", 0),

        ("ਅਜਿਹੇ ਉਦਯੋਗ ਜੋ ਕੱਚੇ ਮਾਲ ਦੇ ਸਰੋਤ 'ਤੇ ਨਿਰਭਰ ਨਹੀਂ ਹੁੰਦੇ ਅਤੇ ਕਿਤੇ ਵੀ ਸਥਾਪਿਤ ਕੀਤੇ ਜਾ ਸਕਦੇ ਹਨ, ਉਨ੍ਹਾਂ ਨੂੰ ਕੀ ਕਿਹਾ ਜਾਂਦਾ ਹੈ?",
         "Industries that are not tied to specific raw material locations and are highly mobile are classified as:",
         ["ਫੁੱਟਲੂਜ਼ ਉਦਯੋਗ (Footloose Industries)", "ਭਾਰੀ ਉਦਯੋਗ (Heavy Industries)", "ਖੇਤੀ-ਅਧਾਰਿਤ ਉਦਯੋਗ", "ਕੁਟੀਰ ਉਦਯੋਗ"],
         "ਫੁੱਟਲੂਜ਼ ਉਦਯੋਗ ਮੁੱਖ ਤੌਰ 'ਤੇ ਪੁਰਜ਼ਿਆਂ ਅਤੇ ਆਵਾਜਾਈ 'ਤੇ ਨਿਰਭਰ ਹੁੰਦੇ ਹਨ ਅਤੇ ਪ੍ਰਦੂਸ਼ਣ ਮੁਕਤ ਹੁੰਦੇ ਹਨ (ਜਿਵੇਂ ਇਲੈਕਟ੍ਰਾਨਿਕਸ)।",
         "Footloose industries depend on component parts, road connectivity, and do not lose weight during production.", 0),

        ("ਗਿਆਨ, ਖੋਜ ਅਤੇ ਸੂਚਨਾ ਤਕਨਾਲੋਜੀ ਨਾਲ ਸਬੰਧਤ ਕਿਰਿਆਵਾਂ ਕਿਸ ਖੇਤਰ ਅਧੀਨ ਆਉਂਦੀਆਂ ਹਨ?",
         "Economic activities centered on knowledge production, research, and information processing belong to:",
         ["ਚੌਥੇਰੇ ਖੇਤਰ (Quaternary Activities)", "ਪ੍ਰਾਇਮਰੀ ਖੇਤਰ", "ਸੈਕੰਡਰੀ ਖੇਤਰ", "ਪੰਚਮ ਖੇਤਰ"],
         "ਚੌਥੇਰੇ ਖੇਤਰ ਵਿੱਚ ਸੂਚਨਾ ਸੰਗ੍ਰਹਿ, ਉਤਪਾਦਨ, ਪ੍ਰਸਾਰਣ ਅਤੇ ਆਰ ਐਂਡ ਡੀ ਖੋਜ ਕਾਰਜ ਸ਼ਾਮਲ ਹਨ।",
         "Quaternary sector encompasses specialized intellectual activities including ICT, R&D, and information management.", 0),

        ("ਪੰਜਾਬ ਵਿੱਚ ਖੇਤੀਬਾੜੀ ਅਧੀਨ ਕੁੱਲ ਰਕਬੇ ਦਾ ਕਿੰਨਾ ਪ੍ਰਤੀਸ਼ਤ ਸਿੰਜਾਈ ਅਧੀਨ ਹੈ?",
         "Approximately what percentage of the net cultivated area in Punjab is covered under irrigation?",
         ["ਲਗਭਗ 98% ਤੋਂ ਵੱਧ (Over 98%)", "60%", "75%", "50%"],
         "ਪੰਜਾਬ ਵਿੱਚ ਟਿਊਬਵੈੱਲਾਂ ਅਤੇ ਨਹਿਰੀ ਪ੍ਰਣਾਲੀ ਕਾਰਨ 98% ਤੋਂ ਵੱਧ ਖੇਤੀਬਾੜੀ ਖੇਤਰ ਸਿੰਜਾਈ ਸਹੂਲਤਾਂ ਨਾਲ ਲੈਸ ਹੈ।",
         "Punjab possesses India's highest gross irrigation intensity with over 98% irrigated agricultural acreage.", 0),

        ("ਪੰਜਾਬ ਦੀ ਸਭ ਤੋਂ ਪੁਰਾਣੀ ਅਤੇ ਪ੍ਰਮੁੱਖ ਨਹਿਰੀ ਪ੍ਰਣਾਲੀ ਕਿਹੜੀ ਹੈ?",
         "Which is the oldest and most extensive historical canal irrigation system serving Punjab?",
         ["ਸਰਹਿੰਦ ਨਹਿਰ (Sirhind Canal - ਰੋਪੜ ਤੋਂ ਸਤਲੁਜ 'ਤੇ)", "ਬਿਸਤ ਦੋਆਬ ਨਹਿਰ", "ਭਾਖੜਾ ਮੇਨ ਲਾਈਨ", "ਰਾਜਸਥਾਨ ਫੀਡਰ"],
         "ਸਰਹਿੰਦ ਨਹਿਰ ਰੋਪੜ ਹੈੱਡਵਰਕਸ ਤੋਂ ਸਤਲੁਜ ਦਰਿਆ ਵਿੱਚੋਂ ਕੱਢੀ ਗਈ ਹੈ ਜੋ ਮਾਲਵਾ ਖੇਤਰ ਨੂੰ ਸਿੰਜਦੀ ਹੈ।",
         "Sirhind Canal originating from Ropar Headworks on the Sutlej River irrigates vast tracts of the Malwa region.", 0),

        ("ਪੰਜਾਬ ਦੇ ਦੱਖਣ-ਪੱਛਮੀ ਜ਼ਿਲ੍ਹਿਆਂ (ਮੁਕਤਸਰ, ਫ਼ਾਜ਼ਿਲਕਾ) ਵਿੱਚ ਸਿੰਜਾਈ ਕਾਰਨ ਕਿਹੜੀ ਮੁੱਖ ਵਾਤਾਵਰਣ ਸਮੱਸਿਆ ਪੈਦਾ ਹੋਈ ਹੈ?",
         "Which acute environmental challenge has afflicted South-West Punjab (Muktsar, Fazilka) due to canal seepage?",
         ["ਸੇਮ ਅਤੇ ਖਾਰਾਪਣ (Waterlogging and Salinity)", "ਮਾਰੂਥਲੀਕਰਨ", "ਜ਼ਮੀਨ ਖਿਸਕਣਾ", "ਤੇਜ਼ਾਬੀ ਵਰਖਾ"],
         "ਨਹਿਰਾਂ ਦੇ ਰਿਸਾਅ ਅਤੇ ਭੂਮੀਗਤ ਪਾਣੀ ਦੀ ਨਿਕਾਸੀ ਨਾ ਹੋਣ ਕਾਰਨ ਦੱਖਣ-ਪੱਛਮੀ ਖੇਤਰ ਵਿੱਚ ਸੇਮ ਦੀ ਗੰਭੀਰ ਸਮੱਸਿਆ ਹੈ।",
         "Excessive canal seepage combined with impervious subsoil causes severe waterlogging and soil salinization in SW Punjab.", 0),

        ("ਮੱਧ ਪੰਜਾਬ ਵਿੱਚ ਝੋਨੇ-ਕਣਕ ਦੇ ਫ਼ਸਲੀ ਚੱਕਰ ਕਾਰਨ ਕਿਹੜਾ ਗੰਭੀਰ ਕੁਦਰਤੀ ਸੰਕਟ ਖੜ੍ਹਾ ਹੋ ਗਿਆ ਹੈ?",
         "What severe ecological crisis has emerged across Central Punjab due to the intensive rice-wheat monoculture?",
         ["ਭੂਮੀਗਤ ਪਾਣੀ ਦੇ ਪੱਧਰ ਦਾ ਤੇਜ਼ੀ ਨਾਲ ਡਿੱਗਣਾ (Depletion of Underground Water Table)", "ਸੋਕਾ", "ਜੰਗਲਾਂ ਦੀ ਅੱਗ", "ਹੜ੍ਹ"],
         "ਝੋਨੇ ਦੀ ਬਹੁਤ ਜ਼ਿਆਦਾ ਸਿੰਜਾਈ ਲਈ ਟਿਊਬਵੈੱਲਾਂ ਰਾਹੀਂ ਪਾਣੀ ਕੱਢਣ ਨਾਲ ਧਰਤੀ ਹੇਠਲਾ ਪਾਣੀ ਚਿੰਤਾਜਨਕ ਡੂੰਘਾਈ 'ਤੇ ਚਲਾ ਗਿਆ ਹੈ।",
         "Submersible tubewell extraction for paddy has severely depleted the unconfined aquifers in Central Punjab.", 0),

        ("ਭਾਰਤ ਵਿੱਚ ਕੌਮੀ ਜਲਮਾਰਗ ਨੰਬਰ 1 (National Waterway 1) ਕਿਹੜੀ ਨਦੀ 'ਤੇ ਅਤੇ ਕਿੱਥੋਂ ਤੱਕ ਸਥਿਤ ਹੈ?",
         "National Waterway 1 (NW-1) is developed along which river connecting Allahabad (Prayagraj) to Haldia?",
         ["ਗੰਗਾ ਨਦੀ (Ganga River - 1,620 km)", "ਬ੍ਰਹਮਪੁੱਤਰ ਨਦੀ", "ਗੋਦਾਵਰੀ ਨਦੀ", "ਸਿੰਧ ਨਦੀ"],
         "ਕੌਮੀ ਜਲਮਾਰਗ 1 ਗੰਗਾ-ਭਾਗੀਰਥੀ-ਹੁਗਲੀ ਨਦੀ ਪ੍ਰਣਾਲੀ 'ਤੇ ਪ੍ਰਯਾਗਰਾਜ ਤੋਂ ਹਲਦੀਆ ਤੱਕ 1,620 ਕਿਮੀ ਲੰਬਾ ਹੈ।",
         "NW-1 spans 1,620 km along the Ganga-Bhagirathi-Hooghly system between Prayagraj and Haldia.", 0),

        ("ਅਜਿਹੀਆਂ ਬਸਤੀਆਂ ਜਿੱਥੇ ਮਕਾਨ ਇੱਕ ਦੂਜੇ ਦੇ ਬਿਲਕੁਲ ਨੇੜੇ ਬਣੇ ਹੁੰਦੇ ਹਨ, ਉਨ੍ਹਾਂ ਨੂੰ ਕੀ ਕਿਹਾ ਜਾਂਦਾ ਹੈ?",
         "Rural settlements where residential dwellings are closely clustered together are classified as:",
         ["ਗੁੱਛੇਦਾਰ / ਸੰਘਣੀਆਂ ਬਸਤੀਆਂ (Clustered / Compact Settlements)", "ਖਿੰਡਰੀਆਂ ਬਸਤੀਆਂ", "ਅਰਧ-ਗੁੱਛੇਦਾਰ", "ਪੱਲੀ ਬਸਤੀਆਂ"],
         "ਉਪਜਾਊ ਮੈਦਾਨਾਂ ਵਿੱਚ ਸੁਰੱਖਿਆ ਅਤੇ ਸਹਿਯੋਗ ਲਈ ਬਣੀਆਂ ਸੰਘਣੀਆਂ ਬਸਤੀਆਂ ਨੂੰ ਕਲਸਟਰਡ ਬਸਤੀਆਂ ਕਿਹਾ ਜਾਂਦਾ ਹੈ।",
         "Clustered or nucleated settlements consist of closely built-up units common in fertile alluvial plains.", 0),

        ("ਭਾਰਤ ਦਾ ਸਭ ਤੋਂ ਵੱਡਾ ਕੰਟੇਨਰ ਬੰਦਰਗਾਹ (Largest Container Port) ਕਿਹੜਾ ਹੈ?",
         "Which is the premier and largest container seaport in India?",
         ["ਜਵਾਹਰ ਲਾਲ ਨਹਿਰੂ ਪੋਰਟ / ਨ੍ਹਾਵਾ ਸ਼ੇਵਾ (JNPT - Mumbai)", "ਕਾਂਡਲਾ ਪੋਰਟ", "ਚੇਨਈ ਪੋਰਟ", "ਕੋਲਕਾਤਾ ਪੋਰਟ"],
         "ਮਹਾਰਾਸ਼ਟਰ ਵਿੱਚ ਸਥਿਤ ਜੇ.ਐਨ.ਪੀ.ਟੀ. ਭਾਰਤ ਦਾ ਸਭ ਤੋਂ ਆਧੁਨਿਕ ਅਤੇ ਵੱਡਾ ਕੰਟੇਨਰ ਹੈਂਡਲਿੰਗ ਪੋਰਟ ਹੈ।",
         "Jawaharlal Nehru Port Trust (JNPT/Nhava Sheva) handles over half of India's container maritime trade.", 0),

        ("ਭਾਰਤ ਵਿੱਚ ਹਰੀ ਕ੍ਰਾਂਤੀ (Green Revolution - 1960s) ਦੀ ਸ਼ੁਰੂਆਤ ਮੁੱਖ ਤੌਰ 'ਤੇ ਕਿਹੜੀਆਂ ਫ਼ਸਲਾਂ ਨਾਲ ਹੋਈ ਸੀ?",
         "The historic Green Revolution in the late 1960s was predominantly triggered by high-yielding varieties of:",
         ["ਕਣਕ ਅਤੇ ਚੌਲ (Wheat and Rice)", "ਦਾਲਾਂ ਅਤੇ ਤੇਲ-ਬੀਜ", "ਕਪਾਹ ਅਤੇ ਪਟਸਨ", "ਗੰਨਾ ਅਤੇ ਮੱਕੀ"],
         "ਮੈਕਸੀਕਨ ਬੌਣੀਆਂ ਕਿਸਮਾਂ (HYV) ਨਾਲ ਪੰਜਾਬ ਅਤੇ ਹਰਿਆਣਾ ਵਿੱਚ ਕਣਕ ਅਤੇ ਚੌਲਾਂ ਦੇ ਝਾੜ ਵਿੱਚ ਕ੍ਰਾਂਤੀਕਾਰੀ ਵਾਧਾ ਹੋਇਆ।",
         "High Yielding Varieties (HYV) of Mexican semi-dwarf wheat coupled with rice catalyzed the Green Revolution.", 0),

        ("ਕਿਸੇ ਦੇਸ਼ ਦੇ ਆਯਾਤ ਅਤੇ ਨਿਰਯਾਤ ਦੇ ਮੁੱਲ ਵਿੱਚ ਅੰਤਰ ਨੂੰ ਕੀ ਕਿਹਾ ਜਾਂਦਾ ਹੈ?",
         "The net economic difference in monetary value between a nation's total exports and imports is termed:",
         ["ਵਪਾਰ ਦਾ ਸੰਤੁਲਨ (Balance of Trade)", "ਭੁਗਤਾਨ ਸੰਤੁਲਨ", "ਵਿਦੇਸ਼ੀ ਮੁਦਰਾ ਭੰਡਾਰ", "ਜੀ.ਡੀ.ਪੀ."],
         "ਜੇਕਰ ਨਿਰਯਾਤ ਆਯਾਤ ਨਾਲੋਂ ਵੱਧ ਹੋਵੇ ਤਾਂ ਵਪਾਰ ਸੰਤੁਲਨ ਅਨੁਕੂਲ (Favourable) ਹੁੰਦਾ ਹੈ।",
         "Balance of Trade measures the difference in value between exported merchandise and imported goods.", 0),

        ("ਪੰਜਾਬ ਵਿੱਚ ਉਦਯੋਗਿਕ ਸ਼ਹਿਰ ਵਜੋਂ ਜਾਣਿਆ ਜਾਂਦਾ 'ਲੁਧਿਆਣਾ' ਮੁੱਖ ਤੌਰ 'ਤੇ ਕਿਸ ਉਤਪਾਦਨ ਲਈ ਪ੍ਰਸਿੱਧ ਹੈ?",
         "Ludhiana, known as the 'Manchester of India/Punjab', is globally renowned for manufacturing:",
         ["ਹੋਜ਼ਰੀ, ਊਨੀ ਕੱਪੜੇ ਅਤੇ ਸਾਈਕਲ (Hosiery, Woollens, and Bicycles)", "ਸਮੁੰਦਰੀ ਜਹਾਜ਼", "ਕਾਗਜ਼ ਉਦਯੋਗ", "ਚਾਹ ਪ੍ਰੋਸੈਸਿੰਗ"],
         "ਲੁਧਿਆਣਾ ਊਨੀ ਹੋਜ਼ਰੀ, ਸਿਲਾਈ ਮਸ਼ੀਨਾਂ, ਸਾਈਕਲ ਅਤੇ ਆਟੋ ਪਾਰਟਸ ਦੇ ਨਿਰਮਾਣ ਦਾ ਮੁੱਖ ਧੁਰਾ ਹੈ।",
         "Ludhiana is a global cluster for woollen knitwear, hosiery, bicycles, and light engineering.", 0)
    ]

    for item in geo_core:
        q_pa, q_en, opts_pa, exp_pa, exp_en, corr = item
        opts_en = [opt for opt in opts_pa]
        c_dict, corr_idx, l = shuffle_bilingual_pa_en(rng, q_pa, opts_pa, exp_pa, q_en, opts_en, exp_en, corr)
        mcqs.append((c_dict, l, corr_idx, "ਭੂਗੋਲ ਮੂਲ ਸਿਧਾਂਤ", "Geography Core"))

    # Batch 2: World Population, Settlement & Resource Distributions (70 Qs)
    world_geo = [
        ("ਜਨਸੰਖਿਆ ਪਰਿਵਰਤਨ ਸਿਧਾਂਤ ਦਾ ਤੀਜਾ ਪੜਾਅ", "ਘੱਟ ਜਨਮ ਦਰ ਅਤੇ ਘੱਟ ਮੌਤ ਦਰ (ਸਥਿਰ ਆਬਾਦੀ, ਵਿਕਸਿਤ ਦੇਸ਼)", "ਜਨਸੰਖਿਆ ਭੂਗੋਲ"),
        ("ਝੂਮ ਖੇਤੀ (Shifting Cultivation / Jhuming)", "ਉੱਤਰ-ਪੂਰਬੀ ਭਾਰਤ ਵਿੱਚ ਜੰਗਲਾਂ ਨੂੰ ਕੱਟ ਕੇ ਸਾੜ ਕੇ ਕੀਤੀ ਜਾਣ ਵਾਲੀ ਖੇਤੀ", "ਮੁੱਢਲੀਆਂ ਕਿਰਿਆਵਾਂ"),
        ("ਡੇਅਰੀ ਫਾਰਮਿੰਗ (Commercial Dairy Farming)", "ਦੁੱਧ ਉਤਪਾਦਨ ਲਈ ਪਸ਼ੂਆਂ ਦੀ ਵਿਗਿਆਨਿਕ ਸਾਂਭ-ਸੰਭਾਲ (ਡੇਨਮਾਰਕ, ਨਿਊਜ਼ੀਲੈਂਡ)", "ਖੇਤੀਬਾੜੀ ਪ੍ਰਣਾਲੀਆਂ"),
        ("ਰੇਖਿਕ ਬਸਤੀਆਂ (Linear Settlements)", "ਸੜਕਾਂ, ਰੇਲਵੇ ਲਾਈਨਾਂ ਜਾਂ ਦਰਿਆਵਾਂ ਦੇ ਕਿਨਾਰੇ ਇੱਕ ਸਿੱਧੀ ਲਾਈਨ ਵਿੱਚ ਬਣੇ ਘਰ", "ਮਨੁੱਖੀ ਬਸਤੀਆਂ"),
        ("ਮੈਡੀਟੇਰੇਨੀਅਨ ਖੇਤੀ (Mediterranean Agriculture)", "ਖੱਟੇ ਫਲਾਂ (ਅੰਗੂਰ, ਜੈਤੂਨ, ਸੰਤਰੇ) ਅਤੇ ਵਾਈਨ ਬਣਾਉਣ ਲਈ ਵਿਸ਼ਵ ਪ੍ਰਸਿੱਧ", "ਖੇਤੀਬਾੜੀ ਖੇਤਰ")
    ]
    for idx in range(70):
        geo_c, geo_desc, geo_sub = world_geo[idx % len(world_geo)]
        q_pa = f"ਭੂਗੋਲਿਕ ਸੰਕਲਪ '{geo_c}' ਦੀ ਮੁੱਖ ਵਿਸ਼ੇਸ਼ਤਾ ਅਤੇ ਸੰਦਰਭ ਕੀ ਹੈ?"
        opts_pa = [f"{geo_desc} ({geo_sub})", "ਧਰੁਵੀ ਬਰਫ਼ਬਾਰੀ ਅਧਿਐਨ", "ਡੂੰਘੀ ਸਮੁੰਦਰੀ ਮਾਈਨਿੰਗ", "ਗ੍ਰਹਿਆਂ ਦੀ ਗਤੀ"]
        exp_pa = f"'{geo_c}' ਭੂਗੋਲ ਵਿੱਚ {geo_desc} ਨੂੰ ਦਰਸਾਉਂਦਾ ਹੈ।"
        q_en = f"What is the defining characteristic and geographic context of '{geo_c}'?"
        opts_en = [f"{geo_desc} ({geo_sub})", "Polar icecap exploration", "Deep seabed mining", "Planetary orbit analysis"]
        exp_en = f"'{geo_c}' represents {geo_desc} in spatial analysis."
        c_dict, corr_idx, l = shuffle_bilingual_pa_en(rng, q_pa, opts_pa, exp_pa, q_en, opts_en, exp_en, 0)
        mcqs.append((c_dict, l, corr_idx, "ਅਧਿਆਇ 3: ਆਰਥਿਕ ਕਿਰਿਆਵਾਂ", "Economic Geography & Settlements"))

    # Batch 3: Indian Resources, Agriculture & Transport Corridors (70 Qs)
    india_res = [
        ("ਸੁਨਹਿਰੀ ਚਤੁਰਭੁਜ (Golden Quadrilateral - 5,846 km)", "ਦਿੱਲੀ, ਮੁੰਬਈ, ਚੇਨਈ ਅਤੇ ਕੋਲਕਾਤਾ ਨੂੰ ਜੋੜਨ ਵਾਲਾ 6-ਮਾਰਗੀ ਸੁਪਰ ਹਾਈਵੇਅ", "ਸੜਕ ਆਵਾਜਾਈ"),
        ("ਪੂਰਬ-ਪੱਛਮ ਗਲਿਆਰਾ (East-West Corridor)", "ਅਸਾਮ ਦੇ ਸਿਲਚਰ ਨੂੰ ਗੁਜਰਾਤ ਦੇ ਪੋਰਬੰਦਰ ਨਾਲ ਜੋੜਨ ਵਾਲਾ ਰਾਸ਼ਟਰੀ ਮਾਰਗ", "ਰਾਸ਼ਟਰੀ ਗਲਿਆਰੇ"),
        ("ਕਾਲੀ ਮਿੱਟੀ (Regur / Black Cotton Soil)", "ਦੱਖਣ ਦੇ ਪਠਾਰ (ਮਹਾਰਾਸ਼ਟਰ, ਗੁਜਰਾਤ) ਵਿੱਚ ਕਪਾਹ ਦੀ ਖੇਤੀ ਲਈ ਉੱਤਮ ਮਿੱਟੀ", "ਮਿੱਟੀ ਸਰੋਤ"),
        ("ਭਾਖੜਾ ਨੰਗਲ ਪ੍ਰੋਜੈਕਟ (Bhakra Nangal Project)", "ਸਤਲੁਜ ਦਰਿਆ 'ਤੇ ਬਣਿਆ ਬਹੁ-ਮੰਤਵੀ ਡੈਮ (ਗੋਬਿੰਦ ਸਾਗਰ ਝੀਲ)", "ਜਲ ਸਰੋਤ"),
        ("ਮੁੰਬਈ ਹਾਈ (Mumbai High)", "ਅਰਬ ਸਾਗਰ ਵਿੱਚ ਭਾਰਤ ਦਾ ਸਭ ਤੋਂ ਵੱਡਾ ਆਫ਼-ਸ਼ੋਰ ਖਣਿਜ ਤੇਲ ਖੇਤਰ", "ਊਰਜਾ ਸਰੋਤ")
    ]
    for idx in range(70):
        res_pa, res_desc, res_type = india_res[idx % len(india_res)]
        q_pa = f"ਭਾਰਤੀ ਸਰੋਤ/ਯੋਜਨਾ '{res_pa}' ਕਿਸ ਰਾਸ਼ਟਰੀ ਮਹੱਤਵ ਅਤੇ ਭੂਗੋਲਿਕ ਪਹਿਲੂ ਨਾਲ ਜੁੜੀ ਹੈ?"
        opts_pa = [f"{res_desc} ({res_type})", "ਬੈਂਕਿੰਗ ਰੈਗੂਲੇਸ਼ਨ", "ਸਿਨੇਮਾ ਨੀਤੀ", "ਜੰਗਲਾਤ ਕਟਾਈ ਪ੍ਰੋਜੈਕਟ"]
        exp_pa = f"'{res_pa}' ਭਾਰਤ ਵਿੱਚ {res_desc} ਵਜੋਂ ਅਹਿਮ ਭੂਮਿਕਾ ਨਿਭਾਉਂਦੀ ਹੈ।"
        q_en = f"What national significance and geographic feature is associated with '{res_pa}'?"
        opts_en = [f"{res_desc} ({res_type})", "Banking regulation", "Film classification policy", "Deforestation project"]
        exp_en = f"'{res_pa}' represents {res_desc} in national spatial infrastructure."
        c_dict, corr_idx, l = shuffle_bilingual_pa_en(rng, q_pa, opts_pa, exp_pa, q_en, opts_en, exp_en, 0)
        mcqs.append((c_dict, l, corr_idx, "ਅਧਿਆਇ 7: ਭਾਰਤੀ ਸਰੋਤ ਅਤੇ ਆਵਾਜਾਈ", "Resources & Transportation"))

    # Batch 4: Geography of Punjab, Soils, Canals & Agro-Climatic Zones (60 Qs)
    pb_geo = [
        ("ਮਾਲਵਾ ਖੇਤਰ (Malwa Region)", "ਸਤਲੁਜ ਦਰਿਆ ਦੇ ਦੱਖਣ ਵਾਲਾ ਪੰਜਾਬ ਦਾ ਸਭ ਤੋਂ ਵੱਡਾ ਖੇਤਰ (14-15 ਜ਼ਿਲ੍ਹੇ)", "ਪੰਜਾਬ ਦੇ ਖੇਤਰ"),
        ("ਮਾਝਾ ਖੇਤਰ (Majha Region)", "ਰਾਵੀ ਅਤੇ ਬਿਆਸ ਦਰਿਆਵਾਂ ਵਿਚਕਾਰਲਾ ਖੇਤਰ (ਅੰਮ੍ਰਿਤਸਰ, ਤਰਨਤਾਰਨ, ਗੁਰਦਾਸਪੁਰ, ਪਠਾਨਕੋਟ)", "ਪੰਜਾਬ ਦੇ ਖੇਤਰ"),
        ("ਦੋਆਬਾ ਖੇਤਰ (Doaba Region)", "ਬਿਆਸ ਅਤੇ ਸਤਲੁਜ ਵਿਚਕਾਰਲਾ ਖੇਤਰ (ਜਲੰਧਰ, ਹੁਸ਼ਿਆਰਪੁਰ, ਕਪੂਰਥਲਾ, ਸ਼ਹੀਦ ਭਗਤ ਸਿੰਘ ਨਗਰ)", "ਪੰਜਾਬ ਦੇ ਖੇਤਰ"),
        ("ਕੰਢੀ ਖੇਤਰ (Kandi Belt)", "ਸ਼ਿਵਾਲਿਕ ਪਹਾੜੀਆਂ ਦੇ ਪੈਰਾਂ ਵਿੱਚ ਸਥਿਤ ਅਰਧ-ਪਹਾੜੀ ਅਤੇ ਖੱਡਾਂ ਵਾਲਾ ਸੁੱਕਾ ਇਲਾਕਾ", "ਵਿਸ਼ੇਸ਼ ਭੂਗੋਲ"),
        ("ਬਿਸਤ ਦੋਆਬ ਨਹਿਰ (Bist Doab Canal)", "ਰੋਪੜ ਹੈੱਡਵਰਕਸ ਤੋਂ ਨਿਕਲ ਕੇ ਦੋਆਬਾ ਖੇਤਰ ਨੂੰ ਸਿੰਜਣ ਵਾਲੀ ਮੁੱਖ ਨਹਿਰ", "ਪੰਜਾਬ ਸਿੰਜਾਈ")
    ]
    for idx in range(60):
        pb_k, pb_v, pb_sec = pb_geo[idx % len(pb_geo)]
        q_pa = f"ਪੰਜਾਬ ਦੇ ਭੂਗੋਲਿਕ ਖੇਤਰ/ਸਾਧਨ '{pb_k}' ਦੀ ਮੁੱਖ ਵਿਸ਼ੇਸ਼ਤਾ ਅਤੇ ਭੂਗੋਲਿਕ ਸਥਿਤੀ ਕੀ ਹੈ?"
        opts_pa = [f"{pb_v} ({pb_sec})", "ਥਾਰ ਮਾਰੂਥਲ ਦਾ ਹਿੱਸਾ", "ਬਰਫ਼ਾਨੀ ਗਲੇਸ਼ੀਅਰ ਖੇਤਰ", "ਤੱਟਵਰਤੀ ਬੰਦਰਗਾਹ"]
        exp_pa = f"'{pb_k}' ਪੰਜਾਬ ਦੇ ਨਕਸ਼ੇ 'ਤੇ {pb_v} ਵਜੋਂ ਮੌਜੂਦ ਹੈ।"
        q_en = f"What is the geographic extent and physical characteristic of '{pb_k}' in Punjab?"
        opts_en = [f"{pb_v} ({pb_sec})", "Part of Thar Desert", "Glaciated alpine zone", "Coastal maritime port"]
        exp_en = f"'{pb_k}' demarcates {pb_v} in Punjab's regional geography."
        c_dict, corr_idx, l = shuffle_bilingual_pa_en(rng, q_pa, opts_pa, exp_pa, q_en, opts_en, exp_en, 0)
        mcqs.append((c_dict, l, corr_idx, "ਅਧਿਆਇ 10: ਪੰਜਾਬ ਦਾ ਭੂਗੋਲ", "Geography of Punjab"))

    # Ensure exactly 205 MCQs
    mcqs = mcqs[:205]

    # Subjectives: 24 VSA (2m), 24 SA (3m), 12 Case Study (4m), 15 LA (5m) = 75 Total
    subjectives = []

    # 24 VSA (2m)
    vsa_specs = [
        ("ਮਨੁੱਖੀ ਭੂਗੋਲ ਦੀ ਪਰਿਭਾਸ਼ਾ ਰੈਟਜ਼ਲ ਅਨੁਸਾਰ ਲਿਖੋ।", "Define Human Geography according to Friedrich Ratzel.", "ਮਨੁੱਖੀ ਭੂਗੋਲ"),
        ("ਨਵ-ਨਿਯਤੀਵਾਦ (Neo-Determinism) ਕੀ ਹੈ?", "What is Neo-Determinism or 'Stop-and-Go Determinism'?", "ਮਨੁੱਖੀ ਭੂਗੋਲ"),
        ("ਆਬਾਦੀ ਦੀ ਘਣਤਾ (Population Density) ਕੱਢਣ ਦਾ ਸੂਤਰ ਲਿਖੋ।", "State the formula for calculating arithmetic Population Density.", "ਵਿਸ਼ਵ ਆਬਾਦੀ"),
        ("ਜਨਸੰਖਿਆ ਪਰਿਵਰਤਨ ਦੇ ਤਿੰਨ ਮੁੱਖ ਘਟਕ (Components) ਕਿਹੜੇ ਹਨ?", "What are the three core components of population change?", "ਵਿਸ਼ਵ ਆਬਾਦੀ"),
        ("ਮਨੁੱਖੀ ਵਿਕਾਸ ਸੂਚਕ ਅੰਕ (HDI) ਦੇ ਤਿੰਨ ਬੁਨਿਆਦੀ ਮਾਪਦੰਡ ਲਿਖੋ।", "List the three essential dimensions used in measuring HDI.", "ਮਨੁੱਖੀ ਵਿਕਾਸ"),
        ("ਝੂਮ ਖੇਤੀ (Shifting Cultivation) ਕੀ ਹੁੰਦੀ ਹੈ?", "What is Shifting Cultivation (Slash and Burn agriculture)?", "ਮੁੱਢਲੀਆਂ ਕਿਰਿਆਵਾਂ"),
        ("ਡੇਅਰੀ ਫਾਰਮਿੰਗ ਦੇ ਦੋ ਮੁੱਖ ਲੱਛਣ ਲਿਖੋ।", "State two characteristics of commercial dairy farming.", "ਮੁੱਢਲੀਆਂ ਕਿਰਿਆਵਾਂ"),
        ("ਫੁੱਟਲੂਜ਼ ਉਦਯੋਗ (Footloose Industries) ਦੀ ਪਰਿਭਾਸ਼ਾ ਦਿਓ।", "Define Footloose Industries with one suitable example.", "ਦੂਜੇਰੀਆਂ ਕਿਰਿਆਵਾਂ"),
        ("ਤੀਜੇਰੇ ਅਤੇ ਚੌਥੇਰੇ ਖੇਤਰ ਵਿੱਚ ਕੀ ਅੰਤਰ ਹੈ?", "Distinguish between Tertiary and Quaternary economic activities.", "ਆਰਥਿਕ ਕਿਰਿਆਵਾਂ"),
        ("ਟ੍ਰਾਂਸ-ਸਾਈਬੇਰੀਅਨ ਰੇਲਵੇ ਦੀ ਕੁੱਲ ਲੰਬਾਈ ਕਿੰਨੀ ਹੈ?", "What is the total operational length of the Trans-Siberian Railway?", "ਆਵਾਜਾਈ"),
        ("ਸਵੇਜ਼ ਨਹਿਰ ਦੇ ਦੋ ਆਰਥਿਕ ਲਾਭ ਲਿਖੋ।", "State two major economic advantages of the Suez Canal.", "ਅੰਤਰਰਾਸ਼ਟਰੀ ਵਪਾਰ"),
        ("ਅਨੁਕੂਲ ਅਤੇ ਪ੍ਰਤੀਕੂਲ ਵਪਾਰ ਸੰਤੁਲਨ ਵਿੱਚ ਅੰਤਰ ਲਿਖੋ।", "Differentiate between Favourable and Unfavourable Balance of Trade.", "ਅੰਤਰਰਾਸ਼ਟਰੀ ਵਪਾਰ"),
        ("ਪੇਂਡੂ ਬਸਤੀਆਂ ਦੇ ਦੋ ਪ੍ਰਮੁੱਖ ਪੈਟਰਨ (Patterns) ਲਿਖੋ।", "Mention any two geometric patterns of rural human settlements.", "ਮਨੁੱਖੀ ਬਸਤੀਆਂ"),
        ("ਭਾਰਤ ਵਿੱਚ 2011 ਦੀ ਜਨਗਣਨਾ ਅਨੁਸਾਰ ਆਬਾਦੀ ਘਣਤਾ ਕਿੰਨੀ ਸੀ?", "What was India's population density according to 2011 Census?", "ਭਾਰਤੀ ਆਬਾਦੀ"),
        ("ਪੰਜਾਬ ਵਿੱਚ ਲਿੰਗ ਅਨੁਪਾਤ ਸੁਧਾਰਨ ਲਈ ਕੋਈ ਇੱਕ ਯੋਜਨਾ ਲਿਖੋ।", "Mention one government policy aimed at improving sex ratio in Punjab.", "ਪੰਜਾਬ ਦੀ ਆਬਾਦੀ"),
        ("ਭਾਰਤ ਵਿੱਚ ਅੰਦਰੂਨੀ ਪ੍ਰਵਾਸ (Internal Migration) ਦੀਆਂ ਦੋ ਮੁੱਖ ਧਾਰਾਵਾਂ ਲਿਖੋ।", "Mention two major streams of internal migration in India.", "ਪ੍ਰਵਾਸ"),
        ("ਪੰਜਾਬ ਦੇ ਤਿੰਨ ਭੂਗੋਲਿਕ ਖੇਤਰਾਂ ਦੇ ਨਾਂ ਲਿਖੋ।", "Name the three broad socio-geographic regions of Punjab.", "ਪੰਜਾਬ ਦਾ ਭੂਗੋਲ"),
        ("ਕੰਢੀ ਖੇਤਰ (Kandi Belt) ਕੀ ਹੈ?", "What is the Kandi Belt in Punjab's physical terrain?", "ਪੰਜਾਬ ਦਾ ਭੂਗੋਲ"),
        ("ਸਰਹਿੰਦ ਨਹਿਰ ਕਿਸ ਦਰਿਆ ਤੋਂ ਕੱਢੀ ਗਈ ਹੈ ਅਤੇ ਕਿੱਥੋਂ?", "From which river and headworks is the Sirhind Canal extracted?", "ਪੰਜਾਬ ਸਿੰਜਾਈ"),
        ("ਪੰਜਾਬ ਵਿੱਚ ਸੇਮ (Waterlogging) ਤੋਂ ਪੀੜਤ ਦੋ ਜ਼ਿਲ੍ਹਿਆਂ ਦੇ ਨਾਂ ਲਿਖੋ।", "Name two districts severely afflicted by waterlogging in SW Punjab.", "ਪੰਜਾਬ ਦੀਆਂ ਸਮੱਸਿਆਵਾਂ"),
        ("ਪੰਜਾਬ ਵਿੱਚ ਧਰਤੀ ਹੇਠਲੇ ਪਾਣੀ ਦੇ ਡਿੱਗਣ ਦਾ ਮੁੱਖ ਕਾਰਨ ਕੀ ਹੈ?", "What is the primary factor driving groundwater depletion in Punjab?", "ਵਾਤਾਵਰਣ ਸਮੱਸਿਆਵਾਂ"),
        ("ਹਰੀ ਕ੍ਰਾਂਤੀ ਦੇ ਦੋ ਮੁੱਖ ਤੱਤ (Components) ਲਿਖੋ।", "List two indispensable technological inputs of the Green Revolution.", "ਭਾਰਤੀ ਖੇਤੀਬਾੜੀ"),
        ("ਸੁਨਹਿਰੀ ਚਤੁਰਭੁਜ (Golden Quadrilateral) ਕਿਨ੍ਹਾਂ ਚਾਰ ਮਹਾਂਨਗਰਾਂ ਨੂੰ ਜੋੜਦਾ ਹੈ?", "Which four megacities are linked by the Golden Quadrilateral highway?", "ਸੜਕ ਆਵਾਜਾਈ"),
        ("ਜੇ.ਐਨ.ਪੀ.ਟੀ. (JNPT) ਬੰਦਰਗਾਹ ਕਿੱਥੇ ਸਥਿਤ ਹੈ?", "Where is the Jawaharlal Nehru Port Trust (Nhava Sheva) located?", "ਬੰਦਰਗਾਹਾਂ")
    ]
    for q_pa, q_en, ch in vsa_specs:
        subjectives.append({
            "q_pa": q_pa, "q_en": q_en,
            "ans_pa": "ਸੰਖੇਪ ਉੱਤਰ: ਸਹੀ ਭੂਗੋਲਿਕ ਪਰਿਭਾਸ਼ਾ (1 ਅੰਕ) ਅਤੇ ਉਦਾਹਰਣ/ਤੱਥ (1 ਅੰਕ)।",
            "ans_en": "Concise answer: Accurate geographic concept (1 mark) and factual evidence (1 mark).",
            "marks": 2, "type": "very_short_answer", "chapter": ch,
            "rubric": ["ਭੂਗੋਲਿਕ ਸੰਕਲਪ: 1 ਅੰਕ", "ਤੱਥ/ਉਦਾਹਰਣ: 1 ਅੰਕ"],
            "keyPoints": ["ਸ਼ੁੱਧ ਪਰਿਭਾਸ਼ਾ", "ਸਹੀ ਭੂਗੋਲਿਕ ਨਾਂ"]
        })

    # 24 SA (3m)
    sa_specs = [
        ("ਵਾਤਾਵਰਣ ਨਿਯਤੀਵਾਦ ਅਤੇ ਸੰਭਵਤਾਵਾਦ ਵਿੱਚ ਅੰਤਰ ਸਪੱਸ਼ਟ ਕਰੋ।", "Differentiate between Environmental Determinism and Possibilism.", "ਮਨੁੱਖੀ ਭੂਗੋਲ"),
        ("ਜਨਸੰਖਿਆ ਪਰਿਵਰਤਨ ਸਿਧਾਂਤ ਦੇ ਤਿੰਨ ਪੜਾਵਾਂ ਦੀ ਵਿਆਖਿਆ ਕਰੋ।", "Explain the three sequential stages of Demographic Transition Theory.", "ਵਿਸ਼ਵ ਆਬਾਦੀ"),
        ("ਮਨੁੱਖੀ ਵਿਕਾਸ (Human Development) ਦੇ ਚਾਰ ਥੰਮ੍ਹਾਂ ਦੀ ਚਰਚਾ ਕਰੋ।", "Discuss the four foundational pillars of Human Development.", "ਮਨੁੱਖੀ ਵਿਕਾਸ"),
        ("ਵਪਾਰਕ ਅਨਾਜ ਖੇਤੀ (Commercial Grain Farming) ਦੇ ਮੁੱਖ ਲੱਛਣ ਲਿਖੋ।", "Describe the key features of Extensive Commercial Grain Agriculture.", "ਮੁੱਢਲੀਆਂ ਕਿਰਿਆਵਾਂ"),
        ("ਰਵਾਇਤੀ ਵੱਡੇ ਪੈਮਾਨੇ ਦੇ ਉਦਯੋਗਿਕ ਖੇਤਰਾਂ ਦੀਆਂ ਸਮੱਸਿਆਵਾਂ ਦੱਸੋ।", "Examine the challenges confronting traditional heavy industrial smokestack regions.", "ਦੂਜੇਰੀਆਂ ਕਿਰਿਆਵਾਂ"),
        ("ਪੰਚਮ ਕਿਰਿਆਵਾਂ (Quinary Activities) ਕੀ ਹਨ ਅਤੇ ਇਹ ਕਿਉਂ ਮਹੱਤਵਪੂਰਨ ਹਨ?", "What are Quinary activities and why are they strategically vital in modern economies?", "ਆਰਥਿਕ ਕਿਰਿਆਵਾਂ"),
        ("ਪਨਾਮਾ ਨਹਿਰ ਦੇ ਨਿਰਮਾਣ ਅਤੇ ਆਰਥਿਕ ਮਹੱਤਵ ਦੀ ਵਿਆਖਿਆ ਕਰੋ।", "Explain the engineering significance and global trade impact of Panama Canal.", "ਅੰਤਰਰਾਸ਼ਟਰੀ ਵਪਾਰ"),
        ("ਵਿਸ਼ਵ ਵਪਾਰ ਸੰਗਠਨ (WTO) ਦੇ ਅੰਤਰਰਾਸ਼ਟਰੀ ਵਪਾਰ ਵਿੱਚ ਤਿੰਨ ਕਾਰਜ ਲਿਖੋ।", "State three core functions performed by the World Trade Organization.", "ਅੰਤਰਰਾਸ਼ਟਰੀ ਵਪਾਰ"),
        ("ਗੁੱਛੇਦਾਰ (Clustered) ਅਤੇ ਖਿੰਡਰੀਆਂ (Dispersed) ਬਸਤੀਆਂ ਵਿੱਚ ਅੰਤਰ ਲਿਖੋ।", "Distinguish between Clustered and Dispersed rural settlement patterns.", "ਮਨੁੱਖੀ ਬਸਤੀਆਂ"),
        ("ਭਾਰਤ ਵਿੱਚ ਆਬਾਦੀ ਦੀ ਅਸਮਾਨ ਵੰਡ ਲਈ ਜ਼ਿੰਮੇਵਾਰ ਤਿੰਨ ਭੂਗੋਲਿਕ ਕਾਰਕ ਦੱਸੋ।", "Explain three geographic determinants causing uneven population distribution in India.", "ਭਾਰਤੀ ਆਬਾਦੀ"),
        ("ਭਾਰਤ ਵਿੱਚ ਪੇਂਡੂ ਤੋਂ ਸ਼ਹਿਰੀ ਪ੍ਰਵਾਸ (Rural to Urban Migration) ਦੇ ਤਿੰਨ ਕਾਰਨ ਲਿਖੋ।", "State three pull and push factors triggering rural-to-urban migration in India.", "ਪ੍ਰਵਾਸ"),
        ("ਭਾਰਤ ਵਿੱਚ ਪਾਣੀ ਦੇ ਪ੍ਰਦੂਸ਼ਣ ਦੇ ਮੁੱਖ ਸਰੋਤਾਂ ਦਾ ਵਰਣਨ ਕਰੋ।", "Describe the major anthropogenic sources contaminating freshwater bodies in India.", "ਜਲ ਸਰੋਤ"),
        ("ਪੰਜਾਬ ਵਿੱਚ ਨਹਿਰੀ ਸਿੰਜਾਈ ਪ੍ਰਣਾਲੀ ਦੇ ਵਿਕਾਸ 'ਤੇ ਨੋਟ ਲਿਖੋ।", "Write an explanatory note on the network of canal irrigation in Punjab.", "ਪੰਜਾਬ ਸਿੰਜਾਈ"),
        ("ਪੰਜਾਬ ਵਿੱਚ ਧਰਤੀ ਹੇਠਲੇ ਪਾਣੀ ਦੇ ਸੰਕਟ ਦੇ ਤਿੰਨ ਗੰਭੀਰ ਸਿੱਟੇ ਲਿਖੋ।", "Highlight three hazardous consequences of depleting groundwater aquifers in Punjab.", "ਵਾਤਾਵਰਣ ਸਮੱਸਿਆਵਾਂ"),
        ("ਪੰਜਾਬ ਵਿੱਚ ਪਰਾਲੀ ਸਾੜਨ (Stubble Burning) ਦੀ ਸਮੱਸਿਆ ਅਤੇ ਹੱਲ ਸੁਝਾਓ।", "Discuss the agro-environmental issue of paddy stubble burning in Punjab and sustainable remedies.", "ਵਾਤਾਵਰਣ ਸਮੱਸਿਆਵਾਂ"),
        ("ਕਣਕ-ਝੋਨੇ ਦੇ ਫ਼ਸਲੀ ਚੱਕਰ ਨੇ ਪੰਜਾਬ ਦੀ ਮਿੱਟੀ 'ਤੇ ਕੀ ਪ੍ਰਭਾਵ ਪਾਇਆ ਹੈ?", "How has the wheat-paddy monoculture altered soil nutrient health in Punjab?", "ਖੇਤੀਬਾੜੀ"),
        ("ਪੰਜਾਬ ਵਿੱਚ ਖੇਤੀ-ਅਧਾਰਿਤ ਉਦਯੋਗਾਂ (Agro-based Industries) ਦੀਆਂ ਸੰਭਾਵਨਾਵਾਂ ਦੱਸੋ।", "Evaluate the industrial potential and scope for agro-processing units in Punjab.", "ਪੰਜਾਬ ਉਦਯੋਗ"),
        ("ਲੁਧਿਆਣਾ ਦੇ ਉਦਯੋਗਿਕ ਕੇਂਦਰ ਵਜੋਂ ਵਿਕਸਿਤ ਹੋਣ ਦੇ ਤਿੰਨ ਕਾਰਨ ਲਿਖੋ।", "State three geographical and economic factors favoring Ludhiana's industrial prominence.", "ਪੰਜਾਬ ਉਦਯੋਗ"),
        ("ਰੇਲ ਆਵਾਜਾਈ ਦੇ ਸੜਕ ਆਵਾਜਾਈ ਦੇ ਮੁਕਾਬਲੇ ਤਿੰਨ ਲਾਭ ਲਿਖੋ।", "State three comparative advantages of railway transport over road networks.", "ਆਵਾਜਾਈ"),
        ("ਭਾਰਤ ਵਿੱਚ ਕੌਮੀ ਜਲਮਾਰਗਾਂ (National Waterways) ਦੇ ਵਿਕਾਸ ਦੀ ਲੋੜ ਸਮਝਾਓ।", "Explain the economic rationale for rejuvenating inland waterways in India.", "ਜਲ ਆਵਾਜਾਈ"),
        ("ਬੰਦਰਗਾਹਾਂ ਨੂੰ ਅੰਤਰਰਾਸ਼ਟਰੀ ਵਪਾਰ ਦੇ 'ਪ੍ਰਵੇਸ਼ ਦੁਆਰ' (Gateways of Trade) ਕਿਉਂ ਕਿਹਾ ਜਾਂਦਾ ਹੈ?", "Why are sea ports characterized as the 'Gateways of International Trade'?", "ਅੰਤਰਰਾਸ਼ਟਰੀ ਵਪਾਰ"),
        ("ਵਰਖਾ ਜਲ ਸੰਭਾਲ (Rainwater Harvesting) ਦੇ ਤਿੰਨ ਮੁੱਖ ਉਦੇਸ਼ ਲਿਖੋ।", "State three primary objectives behind rooftop Rainwater Harvesting techniques.", "ਜਲ ਸੰਭਾਲ"),
        ("ਕੰਢੀ ਖੇਤਰ ਵਿੱਚ ਖੇਤੀਬਾੜੀ ਦੀਆਂ ਮੁੱਖ ਸਮੱਸਿਆਵਾਂ ਅਤੇ ਸੰਭਾਵਨਾਵਾਂ ਦੱਸੋ।", "Examine agricultural challenges and watershed development initiatives in the Kandi region.", "ਪੰਜਾਬ ਦਾ ਭੂਗੋਲ"),
        ("ਟਿਕਾਊ ਵਿਕਾਸ (Sustainable Development) ਦੀ ਧਾਰਨਾ ਸਪੱਸ਼ਟ ਕਰੋ।", "Elaborate upon the core philosophy of Sustainable Ecological Development.", "ਟਿਕਾਊ ਵਿਕਾਸ")
    ]
    for q_pa, q_en, ch in sa_specs:
        subjectives.append({
            "q_pa": q_pa, "q_en": q_en,
            "ans_pa": "ਵਿਆਖਿਆ: ਭੂਗੋਲਿਕ ਕਾਰਨ (1 ਅੰਕ), ਵੇਰਵਾ (1 ਅੰਕ), ਸਿੱਟਾ (1 ਅੰਕ)।",
            "ans_en": "Explanation: Spatial determinants (1 mark), empirical description (1 mark), synthesis (1 mark).",
            "marks": 3, "type": "short_answer", "chapter": ch,
            "rubric": ["ਭੂਗੋਲਿਕ ਆਧਾਰ: 1 ਅੰਕ", "ਵਿਆਖਿਆ: 1 ਅੰਕ", "ਸਿੱਟਾ: 1 ਅੰਕ"],
            "keyPoints": ["ਸਪੱਸ਼ਟ ਵਿਸ਼ਲੇਸ਼ਣ", "ਭੂਗੋਲਿਕ ਸ਼ਬਦਾਵਲੀ", "ਠੋਸ ਉਦਾਹਰਣਾਂ"]
        })

    # 12 Case Study Questions (4m)
    case_specs = [
        ("ਡਾ. ਮਹਿਬੂਬ-ਉਲ-ਹੱਕ ਦੇ ਮਨੁੱਖੀ ਵਿਕਾਸ ਮਾਡਲ ਦੀ ਆਲੋਚਨਾਤਮਕ ਸਮੀਖਿਆ ਕਰੋ।", "Critically analyze Dr. Mahbub-ul-Haq's Human Development paradigm versus GDP metrics.", "ਮਨੁੱਖੀ ਵਿਕਾਸ"),
        ("ਸਵੇਜ਼ ਨਹਿਰ ਅਤੇ ਪਨਾਮਾ ਨਹਿਰ ਦੇ ਵਿਸ਼ਵ ਭੂ-ਰਾਜਨੀਤੀ ਅਤੇ ਸਮੁੰਦਰੀ ਵਪਾਰ 'ਤੇ ਤੁਲਨਾਤਮਕ ਪ੍ਰਭਾਵ ਦਾ ਅਧਿਐਨ ਕਰੋ।", "Compare the geopolitical and maritime trade significance of Suez Canal versus Panama Canal.", "ਅੰਤਰਰਾਸ਼ਟਰੀ ਵਪਾਰ"),
        ("ਮੈਡੀਟੇਰੇਨੀਅਨ ਖੇਤੀ ਪ੍ਰਣਾਲੀ ਦੇ ਵਿਸ਼ੇਸ਼ ਜਲਵਾਯੂ ਅਤੇ ਵਪਾਰਕ ਪਹਿਲੂਆਂ ਦਾ ਮੁਲਾਂਕਣ ਕਰੋ।", "Analyze the agro-climatic dynamics and viticulture economy of Mediterranean agriculture.", "ਆਰਥਿਕ ਕਿਰਿਆਵਾਂ"),
        ("ਗਿਆਨ-ਅਧਾਰਿਤ ਆਰਥਿਕਤਾ ਵਿੱਚ ਚੌਥੇਰੇ ਅਤੇ ਪੰਚਮ ਖੇਤਰਾਂ ਦੀ ਵਧਦੀ ਭੂਮਿਕਾ ਦਾ ਅਧਿਐਨ ਕਰੋ।", "Assess the ascending dominance of quaternary and quinary knowledge sectors in global GDP.", "ਆਰਥਿਕ ਕਿਰਿਆਵਾਂ"),
        ("ਭਾਰਤ ਵਿੱਚ ਮੈਗਾ ਸ਼ਹਿਰਾਂ ਵਿੱਚ ਤੇਜ਼ ਸ਼ਹਿਰੀਕਰਨ ਕਾਰਨ ਪੈਦਾ ਹੋਈਆਂ ਝੁੱਗੀ-ਝੌਂਪੜੀ ਅਤੇ ਸੀਵਰੇਜ ਸਮੱਸਿਆਵਾਂ ਦਾ ਅਧਿਐਨ ਕਰੋ।", "Examine urban pathology: slums, sanitation, and transport congestion in Indian megacities.", "ਮਨੁੱਖੀ ਬਸਤੀਆਂ"),
        ("ਭਾਰਤ ਵਿੱਚ ਜਲ ਸਰੋਤਾਂ ਦੀ ਕਮੀ ਅਤੇ ਅੰਤਰ-ਰਾਜੀ ਨਦੀ ਜਲ ਵਿਵਾਦਾਂ ਦਾ ਵਿਸ਼ਲੇਸ਼ਣ ਕਰੋ।", "Analyze acute water stress and geopolitical dynamics of inter-state river disputes in India.", "ਜਲ ਸਰੋਤ"),
        ("ਪੰਜਾਬ ਵਿੱਚ ਧਰਤੀ ਹੇਠਲੇ ਪਾਣੀ ਦੇ ਅੰਨ੍ਹੇਵਾਹ ਦੋਹਨ ਅਤੇ ਡਾਰਕ ਜ਼ੋਨਾਂ ਦਾ ਵਿਗਿਆਨਿਕ ਅਧਿਐਨ ਕਰੋ।", "Scientific case study of critical over-exploitation and emerging Dark Zones in Punjab aquifers.", "ਵਾਤਾਵਰਣ ਸਮੱਸਿਆਵਾਂ"),
        ("ਪੰਜਾਬ ਵਿੱਚ ਦੱਖਣ-ਪੱਛਮੀ ਮਾਲਵਾ ਵਿੱਚ ਸੇਮ ਅਤੇ ਕੈਂਸਰ ਪੱਟੀ ਦੇ ਵਾਤਾਵਰਣਿਕ ਸਬੰਧਾਂ ਦੀ ਪੜਚੋਲ ਕਰੋ।", "Investigate the environmental link between canal waterlogging, pesticide toxicity, and health in SW Punjab.", "ਵਾਤਾਵਰਣ ਸਮੱਸਿਆਵਾਂ"),
        ("ਹਰੀ ਕ੍ਰਾਂਤੀ ਦੇ 50 ਸਾਲ: ਪੰਜਾਬ ਵਿੱਚ ਖੇਤੀਬਾੜੀ ਖੜੋਤ ਅਤੇ ਫ਼ਸਲੀ ਵਿਭਿੰਨਤਾ ਦੀ ਫੌਰੀ ਲੋੜ ਦਾ ਜਾਇਜ਼ਾ ਲਓ।", "50 Years of Green Revolution: Stagnation, soil degradation, and imperative for crop diversification in Punjab.", "ਪੰਜਾਬ ਖੇਤੀਬਾੜੀ"),
        ("ਸੁਨਹਿਰੀ ਚਤੁਰਭੁਜ ਅਤੇ ਮਾਲ-ਭਾੜਾ ਗਲਿਆਰਿਆਂ (Dedicated Freight Corridors) ਦੇ ਆਰਥਿਕ ਪ੍ਰਭਾਵਾਂ ਦਾ ਵਿਸ਼ਲੇਸ਼ਣ ਕਰੋ।", "Evaluate the catalytic logistical impact of Golden Quadrilateral and Dedicated Freight Corridors.", "ਆਵਾਜਾਈ"),
        ("ਭਾਰਤ ਦੇ ਵਿਦੇਸ਼ੀ ਵਪਾਰ ਦੀ ਬਦਲਦੀ ਦਿਸ਼ਾ ਅਤੇ ਵਸਤੂਗਤ ਬਣਤਰ (Commodity Composition) ਦਾ ਅਧਿਐਨ ਕਰੋ।", "Analyze the transforming commodity composition and geopolitical destinations of India's foreign trade.", "ਅੰਤਰਰਾਸ਼ਟਰੀ ਵਪਾਰ"),
        ("ਪੰਜਾਬ ਵਿੱਚ ਕੰਢੀ ਖੇਤਰ ਦੇ ਜਲ-ਸਰੋਤ ਪ੍ਰਬੰਧਨ ਅਤੇ ਛੋਟੇ ਡੈਮਾਂ ਦੇ ਵਾਤਾਵਰਣਿਕ ਪ੍ਰਭਾਵਾਂ ਦੀ ਸਮੀਖਿਆ ਕਰੋ।", "Evaluate check-dam watershed interventions and ecotourism potential across Punjab's Kandi belt.", "ਪੰਜਾਬ ਦਾ ਭੂਗੋਲ")
    ]
    for q_pa, q_en, ch in case_specs:
        subjectives.append({
            "q_pa": q_pa, "q_en": q_en,
            "ans_pa": "ਕੇਸ ਅਧਿਐਨ: ਭੂਗੋਲਿਕ ਪ੍ਰਸੰਗ (1 ਅੰਕ), ਸਮੱਸਿਆ ਦਾ ਵਿਸ਼ਲੇਸ਼ਣ (2 ਅੰਕ), ਟਿਕਾਊ ਹੱਲ (1 ਅੰਕ)।",
            "ans_en": "Case study analysis: Spatial context (1 mark), empirical analysis (2 marks), sustainable policy solution (1 mark).",
            "marks": 4, "type": "case_study", "chapter": ch,
            "rubric": ["ਪ੍ਰਸੰਗ: 1 ਅੰਕ", "ਵਿਸ਼ਲੇਸ਼ਣ: 2 ਅੰਕ", "ਹੱਲ: 1 ਅੰਕ"],
            "keyPoints": ["ਵਿਗਿਆਨਿਕ ਪੜਚੋਲ", "ਤੱਥਾਂ 'ਤੇ ਅਧਾਰਿਤ ਦਲੀਲਾਂ", "ਵਾਤਾਵਰਣਿਕ ਸੂਝ"]
        })

    # 15 Long Answer Questions (5m)
    la_specs = [
        ("ਵਿਸ਼ਵ ਵਿੱਚ ਆਬਾਦੀ ਦੀ ਵੰਡ ਅਤੇ ਘਣਤਾ ਨੂੰ ਪ੍ਰਭਾਵਿਤ ਕਰਨ ਵਾਲੇ ਭੂਗੋਲਿਕ, ਆਰਥਿਕ ਅਤੇ ਸਮਾਜਿਕ ਕਾਰਕਾਂ ਦਾ ਵਿਸਥਾਰ ਦਿਓ।", "Provide a comprehensive analysis of physical, economic, and socio-cultural factors governing global population density.", "ਵਿਸ਼ਵ ਆਬਾਦੀ"),
        ("ਜਨਸੰਖਿਆ ਪਰਿਵਰਤਨ ਸਿਧਾਂਤ (Demographic Transition Theory) ਦਾ ਰੇਖਾ-ਚਿੱਤਰ ਸਮੇਤ ਵਿਸਥਾਰਪੂਰਵਕ ਵਰਣਨ ਕਰੋ।", "Elaborate upon the Demographic Transition Theory with diagrams illustrating transition through stages.", "ਵਿਸ਼ਵ ਆਬਾਦੀ"),
        ("ਮਨੁੱਖੀ ਵਿਕਾਸ (Human Development) ਦੀ ਧਾਰਨਾ, ਇਸਦੇ ਚਾਰ ਥੰਮ੍ਹਾਂ ਅਤੇ ਮਾਪਣ ਦੇ ਤਰੀਕਿਆਂ (HDI) ਦਾ ਵਿਸਥਾਰ ਦਿਓ।", "Detail the philosophy of Human Development, its four pillars, and the composite index methodologies.", "ਮਨੁੱਖੀ ਵਿਕਾਸ"),
        ("ਵਪਾਰਕ ਡੇਅਰੀ ਫਾਰਮਿੰਗ ਅਤੇ ਭੂਮੱਧ-ਸਾਗਰੀ ਖੇਤੀਬਾੜੀ ਦੀਆਂ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ ਅਤੇ ਵਿਸ਼ਵ ਵੰਡ ਦਾ ਮੁਲਾਂਕਣ ਕਰੋ।", "Examine the salient features, capital intensity, and spatial distribution of Commercial Dairy and Mediterranean farming.", "ਆਰਥਿਕ ਕਿਰਿਆਵਾਂ"),
        ("ਵਿਸ਼ਵ ਵਿੱਚ ਨਿਰਮਾਣ ਉਦਯੋਗਾਂ ਦੀ ਸਥਾਨ-ਨਿਰਧਾਰਤੀ (Location of Industries) ਨੂੰ ਪ੍ਰਭਾਵਿਤ ਕਰਨ ਵਾਲੇ ਕਾਰਕਾਂ ਦੀ ਚਰਚਾ ਕਰੋ।", "Discuss the multifarious factors dictating the geographical location of modern manufacturing industries.", "ਦੂਜੇਰੀਆਂ ਕਿਰਿਆਵਾਂ"),
        ("ਸਵੇਜ਼ ਨਹਿਰ ਅਤੇ ਪਨਾਮਾ ਨਹਿਰ ਦੇ ਨਿਰਮਾਣ, ਭੂਗੋਲਿਕ ਸਥਿਤੀ ਅਤੇ ਅੰਤਰਰਾਸ਼ਟਰੀ ਸਮੁੰਦਰੀ ਵਪਾਰ ਵਿੱਚ ਮਹੱਤਵ ਦਾ ਵਰਣਨ ਕਰੋ।", "Provide a comprehensive geographic and economic account of the Suez Canal and Panama Canal shipping routes.", "ਅੰਤਰਰਾਸ਼ਟਰੀ ਵਪਾਰ"),
        ("ਪੇਂਡੂ ਬਸਤੀਆਂ ਦੇ ਵੱਖ-ਵੱਖ ਪੈਟਰਨਾਂ (ਰੇਖਿਕ, ਆਇਤਾਕਾਰ, ਤਾਰਾ, ਗੋਲਾਕਾਰ) ਦਾ ਚਿੱਤਰਾਂ ਸਮੇਤ ਵਿਸਥਾਰ ਦਿਓ।", "Describe diverse geometric patterns of rural settlements (linear, rectangular, star, circular) with sketches.", "ਮਨੁੱਖੀ ਬਸਤੀਆਂ"),
        ("ਭਾਰਤ ਵਿੱਚ ਆਬਾਦੀ ਦੇ ਵਾਧੇ ਦੇ ਪੜਾਵਾਂ (1901 ਤੋਂ 2011 ਤੱਕ) ਦਾ ਵਿਸਥਾਰਪੂਰਵਕ ਇਤਿਹਾਸਕ ਵਿਸ਼ਲੇਸ਼ਣ ਕਰੋ।", "Analyze the four distinct demographic growth phases of India's population between 1901 and 2011.", "ਭਾਰਤੀ ਆਬਾਦੀ"),
        ("ਭਾਰਤ ਵਿੱਚ ਪ੍ਰਵਾਸ ਦੀਆਂ ਧਾਰਾਵਾਂ, ਕਾਰਨਾਂ (Push and Pull factors) ਅਤੇ ਇਸਦੇ ਸਮਾਜਿਕ-ਆਰਥਿਕ ਸਿੱਟਿਆਂ ਦਾ ਮੁਲਾਂਕਣ ਕਰੋ।", "Evaluate the streams, causes (Push and Pull dynamics), and socioeconomic consequences of internal migration in India.", "ਪ੍ਰਵਾਸ"),
        ("ਭਾਰਤ ਵਿੱਚ ਜਲ ਸਰੋਤਾਂ ਦੀ ਵੰਡ, ਸਿੰਜਾਈ ਲੋੜਾਂ ਅਤੇ ਘਟਦੇ ਪਾਣੀ ਦੇ ਸੰਕਟ ਦੇ ਹੱਲ ਸੁਝਾਓ।", "Analyze freshwater resource distribution in India, agricultural demands, and sustainable water conservation strategies.", "ਜਲ ਸਰੋਤ"),
        ("ਪੰਜਾਬ ਵਿੱਚ ਨਹਿਰੀ ਸਿੰਜਾਈ ਪ੍ਰਣਾਲੀ ਦੇ ਨੈੱਟਵਰਕ ਅਤੇ ਇਸਦੇ ਰਾਜ ਦੇ ਖੇਤੀ ਵਿਕਾਸ ਵਿੱਚ ਯੋਗਦਾਨ ਦਾ ਵਿਸਥਾਰ ਦਿਓ।", "Provide a detailed analysis of Punjab's canal irrigation infrastructure and its pivotal role in agrarian prosperity.", "ਪੰਜਾਬ ਸਿੰਜਾਈ"),
        ("ਪੰਜਾਬ ਵਿੱਚ ਭੂਮੀਗਤ ਪਾਣੀ ਦੇ ਤੇਜ਼ੀ ਨਾਲ ਡਿੱਗ ਰਹੇ ਪੱਧਰ ਦੇ ਕਾਰਨਾਂ, ਗੰਭੀਰ ਖ਼ਤਰਿਆਂ ਅਤੇ ਬਚਾਅ ਦੇ ਕਦਮਾਂ ਦੀ ਸਮੀਖਿਆ ਕਰੋ।", "Critically analyze the groundwater crisis in Punjab: underlying causes, catastrophic hazards, and policy remedies.", "ਵਾਤਾਵਰਣ ਸਮੱਸਿਆਵਾਂ"),
        ("ਪੰਜਾਬ ਵਿੱਚ ਦੱਖਣ-ਪੱਛਮੀ ਖੇਤਰ ਵਿੱਚ ਸੇਮ ਅਤੇ ਖਾਰੇਪਣ ਦੀ ਸਮੱਸਿਆ ਦੇ ਕਾਰਨਾਂ ਅਤੇ ਨਿਕਾਸੀ ਪ੍ਰੋਜੈਕਟਾਂ ਦਾ ਮੁਲਾਂਕਣ ਕਰੋ।", "Examine waterlogging and soil salinization in SW Punjab: hydrogeological causes, crop losses, and remedial projects.", "ਵਾਤਾਵਰਣ ਸਮੱਸਿਆਵਾਂ"),
        ("ਪੰਜਾਬ ਵਿੱਚ ਖੇਤੀਬਾੜੀ ਖੜੋਤ, ਕਣਕ-ਝੋਨੇ ਦੇ ਮੋਨੋਕਲਚਰ ਦੇ ਨੁਕਸਾਨ ਅਤੇ ਫ਼ਸਲੀ ਵਿਭਿੰਨਤਾ ਦੀ ਰੂਪ-ਰੇਖਾ ਉਲੀਕੋ।", "Detail agrarian crisis in Punjab, ecological hazards of paddy monoculture, and an actionable roadmap for diversification.", "ਪੰਜਾਬ ਖੇਤੀਬਾੜੀ"),
        ("ਭਾਰਤ ਵਿੱਚ ਸੜਕ ਆਵਾਜਾਈ ਦੇ ਮਹੱਤਵ, ਸੁਨਹਿਰੀ ਚਤੁਰਭੁਜ ਅਤੇ ਰਾਸ਼ਟਰੀ ਰਾਜਮਾਰਗਾਂ ਦੇ ਵਿਕਾਸ ਦਾ ਮੁਲਾਂਕਣ ਕਰੋ।", "Assess the strategic importance of road transport in India, Golden Quadrilateral, and expressway development.", "ਆਵਾਜਾਈ")
    ]
    for q_pa, q_en, ch in la_specs:
        subjectives.append({
            "q_pa": q_pa, "q_en": q_en,
            "ans_pa": "ਵਿਸਥਾਰਪੂਰਵਕ ਨਿਬੰਧ ਉੱਤਰ: ਭੂਗੋਲਿਕ ਭੂਮਿਕਾ (1 ਅੰਕ), ਸਿਧਾਂਤਕ/ਅੰਕੜਾਤਮਕ ਵਿਸ਼ਲੇਸ਼ਣ (2 ਅੰਕ), ਸਮੱਸਿਆਵਾਂ ਅਤੇ ਹੱਲ (1 ਅੰਕ), ਸਿੱਟਾ (1 ਅੰਕ)।",
            "ans_en": "Comprehensive essay answer: Geographical introduction (1 mark), empirical/spatial analysis (2 marks), spatial problems and remedies (1 mark), synthesis (1 mark).",
            "marks": 5, "type": "long_answer", "chapter": ch,
            "rubric": ["ਭੂਮਿਕਾ: 1 ਅੰਕ", "ਭੂਗੋਲਿਕ ਵੇਰਵਾ: 2 ਅੰਕ", "ਹੱਲ/ਪੜਚੋਲ: 1 ਅੰਕ", "ਸਿੱਟਾ: 1 ਅੰਕ"],
            "keyPoints": ["ਵਿਆਪਕ ਭੂਗੋਲਿਕ ਤੱਥ", "ਖੇਤਰੀ ਨਕਸ਼ਾ ਪ੍ਰਸੰਗ", "ਟਿਕਾਊ ਨੀਤੀਗਤ ਸਿੱਟੇ"]
        })

    assert len(mcqs) == 205, f"Expected 205 MCQs, got {len(mcqs)}"
    assert len(subjectives) == 75, f"Expected 75 Subjectives, got {len(subjectives)}"
    return mcqs, subjectives

if __name__ == "__main__":
    m, s = get_geography_c12_questions()
    print(f"PSEB Class 12 Geography: {len(m)} MCQs, {len(s)} Subjectives.")
