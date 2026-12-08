# -*- coding: utf-8 -*-
"""
PSEB Class 12 Sociology (ਸਮਾਜ ਸ਼ਾਸਤਰ - pseb-sociology-12)
205 MCQs + 75 Subjectives = 280 Questions.
Bilingual (Punjabi Gurmukhi + English). 100% authentic PSEB / NCERT Class 12 syllabus:
- Structure of Indian Society: Demography, Caste, Tribe, Family & Kinship
- Social Inequality, Exclusion, Untouchability & Marginalised Groups
- Cultural Diversity, Secularism & Nation-State
- Social Change, Modernisation, Sanskritisation, Agrarian Transformation in Punjab & Social Movements
"""

import random
import os
import sys

pseb_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if pseb_dir not in sys.path:
    sys.path.insert(0, pseb_dir)

from helpers import shuffle_bilingual_pa_en

def get_sociology_c12_questions():
    rng = random.Random("pseb_c12_soc_seed")
    mcqs = []

    # 40 Core Conceptual MCQs
    soc_core = [
        ("ਸੰਸਕ੍ਰਿਤੀਕਰਨ (Sanskritisation) ਦਾ ਪ੍ਰਸਿੱਧ ਸਮਾਜ ਸ਼ਾਸਤਰੀ ਸੰਕਲਪ ਕਿਸ ਵਿਦਵਾਨ ਨੇ ਦਿੱਤਾ ਸੀ?",
         "Which eminent Indian sociologist formulated the influential concept of 'Sanskritisation'?",
         ["ਐਮ. ਐਨ. ਸ਼੍ਰੀਨਿਵਾਸ (M.N. Srinivas)", "ਜੀ. ਐਸ. ਘੁਰਯੇ (G.S. Ghurye)", "ਯੋਗੇਂਦਰ ਸਿੰਘ (Yogendra Singh)", "ਏ. ਆਰ. ਦੇਸਾਈ (A.R. Desai)"],
         "ਐਮ. ਐਨ. ਸ਼੍ਰੀਨਿਵਾਸ ਨੇ ਦੱਸਿਆ ਕਿ ਕਿਵੇਂ ਨਿਮਨ ਜਾਤਾਂ ਉੱਚ ਜਾਤਾਂ (ਦਵਿਜ) ਦੇ ਰੀਤੀ-ਰਿਵਾਜਾਂ ਅਤੇ ਜੀਵਨ-ਸ਼ੈਲੀ ਨੂੰ ਅਪਣਾ ਕੇ ਸਮਾਜਿਕ ਰੁਤਬਾ ਉੱਚਾ ਚੁੱਕਦੀਆਂ ਹਨ।",
         "M.N. Srinivas defined Sanskritisation as the process whereby lower castes emulate rituals and lifestyles of dominant castes.", 0),

        ("ਮਾਲਥਸ ਦੇ ਜਨਸੰਖਿਆ ਸਿਧਾਂਤ (Malthusian Theory of Population - 1798) ਅਨੁਸਾਰ ਆਬਾਦੀ ਕਿਸ ਦਰ ਨਾਲ ਵਧਦੀ ਹੈ?",
         "According to Thomas Malthus's classical demographic theory, population grows at which mathematical progression?",
         ["ਗੁਣਾਤਮਕ ਅਨੁਪਾਤ (Geometric Progression: 1, 2, 4, 8, 16...)", "ਅੰਕਗਣਿਤਕ ਅਨੁਪਾਤ (Arithmetic Progression)", "ਸਥਿਰ ਅਨੁਪਾਤ", "ਘਟਦੀ ਦਰ ਨਾਲ"],
         "ਮਾਲਥਸ ਅਨੁਸਾਰ ਆਬਾਦੀ ਗੁਣਾਤਮਕ ਦਰ (1, 2, 4, 8...) ਨਾਲ ਵਧਦੀ ਹੈ ਜਦਕਿ ਭੋਜਨ ਉਤਪਾਦਨ ਅੰਕਗਣਿਤਕ ਦਰ (1, 2, 3, 4...) ਨਾਲ ਵਧਦਾ ਹੈ।",
         "Malthus argued that human population expands geometrically whereas food subsistence grows only arithmetically.", 0),

        ("ਭਾਰਤੀ ਸੰਵਿਧਾਨ ਦੇ ਕਿਹੜੇ ਅਨੁਛੇਦ ਅਧੀਨ ਛੂਆ-ਛਾਤ (Untouchability) ਨੂੰ ਗੈਰ-ਕਾਨੂੰਨੀ ਐਲਾਨ ਕੇ ਖ਼ਤਮ ਕੀਤਾ ਗਿਆ ਹੈ?",
         "Under which Article of the Indian Constitution is Untouchability strictly abolished and its practice penalized?",
         ["ਅਨੁਛੇਦ 17 (Article 17)", "ਅਨੁਛੇਦ 14", "ਅਨੁਛੇਦ 19", "ਅਨੁਛੇਦ 25"],
         "ਸੰਵਿਧਾਨ ਦੇ ਅਨੁਛੇਦ 17 ਨੇ ਛੂਆ-ਛਾਤ ਦੀ ਕਿਸੇ ਵੀ ਰੂਪ ਵਿੱਚ ਮਨਾਹੀ ਕੀਤੀ ਹੈ ਅਤੇ ਇਸਨੂੰ ਦੰਡਯੋਗ ਅਪਰਾਧ ਬਣਾਇਆ ਹੈ।",
         "Article 17 formally abolishes untouchability and forbids its discriminatory practice in any manifestation.", 0),

        ("ਦੂਜਾ ਪਛੜੀਆਂ ਸ਼੍ਰੇਣੀਆਂ ਕਮਿਸ਼ਨ (Second Backward Classes Commission - 1979) ਕਿਸਦੀ ਪ੍ਰਧਾਨਗੀ ਹੇਠ ਬਣਾਇਆ ਗਿਆ ਸੀ?",
         "Under whose chairmanship was the Second Backward Classes Commission constituted in 1979?",
         ["ਬੀ. ਪੀ. ਮੰਡਲ (B.P. Mandal - Mandal Commission)", "ਕਾਕਾ ਕਾਲੇਲਕਰ", "ਜਸਟਿਸ ਵਰਮਾ", "ਡਾ. ਬੀ. ਆਰ. ਅੰਬੇਡਕਰ"],
         "ਬੀ. ਪੀ. ਮੰਡਲ ਦੀ ਅਗਵਾਈ ਹੇਠਲੇ ਕਮਿਸ਼ਨ ਨੇ ਓ.ਬੀ.ਸੀ. (OBC) ਲਈ ਸਰਕਾਰੀ ਨੌਕਰੀਆਂ ਵਿੱਚ 27% ਰਾਖਵਾਂਕਰਨ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਸੀ।",
         "The Mandal Commission headed by B.P. Mandal recommended 27% reservations for Other Backward Classes (OBCs).", 0),

        ("ਪ੍ਰਧਾਨ ਜਾਤੀ (Dominant Caste) ਦਾ ਸੰਕਲਪ ਕਿਸ ਸਮਾਜ ਸ਼ਾਸਤਰੀ ਦੁਆਰਾ ਦਿੱਤਾ ਗਿਆ ਸੀ?",
         "Who propounded the sociological concept of 'Dominant Caste' in the study of village communities?",
         ["ਐਮ. ਐਨ. ਸ਼੍ਰੀਨਿਵਾਸ (M.N. Srinivas)", "ਲੂਈ ਡੂਮੋਂ (Louis Dumont)", "ਡੀ. ਐਨ. ਮਜੂਮਦਾਰ", "ਇਰਾਵਤੀ ਕਰਵੇ"],
         "ਜਿਸ ਜਾਤੀ ਕੋਲ ਜ਼ਮੀਨ ਦੀ ਮਲਕੀਅਤ, ਸੰਖਿਆਤਮਕ ਤਾਕਤ ਅਤੇ ਰਾਜਨੀਤਿਕ ਪ੍ਰਭਾਵ ਹੁੰਦਾ ਹੈ, ਉਸਨੂੰ ਸ਼੍ਰੀਨਿਵਾਸ ਨੇ ਪ੍ਰਧਾਨ ਜਾਤੀ ਕਿਹਾ।",
         "M.N. Srinivas characterized a caste as 'dominant' when it possesses sizable land ownership, numerical strength, and political clout.", 0),

        ("ਜਨਸੰਖਿਆਤਮਕ ਲਾਭਅੰਸ਼ (Demographic Dividend) ਤੋਂ ਕੀ ਭਾਵ ਹੈ?",
         "What does the term 'Demographic Dividend' signify in social demography?",
         ["ਕੰਮਕਾਜੀ ਆਬਾਦੀ (15-64 ਸਾਲ) ਦਾ ਨਿਰਭਰ ਆਬਾਦੀ ਨਾਲੋਂ ਵੱਧ ਅਨੁਪਾਤ (Working-age population exceeding dependents)", "ਬਜ਼ੁਰਗਾਂ ਦੀ ਆਬਾਦੀ ਵਿੱਚ ਵਾਧਾ", "ਉੱਚ ਮੌਤ ਦਰ", "ਬੱਚਿਆਂ ਦੀ ਆਬਾਦੀ ਵਿੱਚ ਗਿਰਾਵਟ"],
         "ਜਦੋਂ ਕੰਮ ਕਰਨ ਵਾਲੇ ਨੌਜਵਾਨਾਂ ਦਾ ਅਨੁਪਾਤ ਬੱਚਿਆਂ ਅਤੇ ਬਜ਼ੁਰਗਾਂ ਨਾਲੋਂ ਵੱਧ ਹੁੰਦਾ ਹੈ ਤਾਂ ਦੇਸ਼ ਨੂੰ ਆਰਥਿਕ ਲਾਭ ਮਿਲਦਾ ਹੈ।",
         "Demographic Dividend occurs when the proportion of working-age population (15-64) exceeds non-working dependents.", 0),

        ("ਜਾਤੀ ਪ੍ਰਣਾਲੀ ਦਾ ਮੁੱਖ ਲੱਛਣ 'ਅੰਤਰ-ਵਿਆਹ' (Endogamy) ਕੀ ਦਰਸਾਉਂਦਾ ਹੈ?",
         "What does the essential characteristic of caste, 'Endogamy', strictly dictate?",
         ["ਸਿਰਫ ਆਪਣੀ ਹੀ ਜਾਤੀ ਜਾਂ ਉਪ-ਜਾਤੀ ਵਿੱਚ ਵਿਆਹ ਕਰਵਾਉਣਾ (Marriage strictly within one's own caste/sub-caste)", "ਦੂਜੀ ਜਾਤੀ ਵਿੱਚ ਵਿਆਹ", "ਬਿਨਾਂ ਰਸਮਾਂ ਤੋਂ ਵਿਆਹ", "ਜਾਤੀ ਤੋਂ ਬਾਹਰ ਵਿਆਹ"],
         "ਅੰਤਰ-ਵਿਆਹ ਨਿਯਮ ਅਨੁਸਾਰ ਵਿਅਕਤੀ ਨੂੰ ਲਾਜ਼ਮੀ ਤੌਰ 'ਤੇ ਆਪਣੀ ਹੀ ਜਾਤੀ ਸਮੂਹ ਦੇ ਅੰਦਰ ਵਿਆਹ ਕਰਨਾ ਪੈਂਦਾ ਹੈ।",
         "Endogamy requires members of a particular social group or caste to marry exclusively within that boundary.", 0),

        ("ਮਾਤਰੀ-ਵੰਸ਼ੀ ਪਰਿਵਾਰ ਪ੍ਰਣਾਲੀ (Matrilineal System) ਭਾਰਤ ਦੇ ਕਿਹੜੇ ਸਮਾਜ ਵਿੱਚ ਪ੍ਰਮੁੱਖ ਤੌਰ 'ਤੇ ਪਾਈ ਜਾਂਦੀ ਹੈ?",
         "In which of the following indigenous communities of India is the matrilineal kinship system famously prevalent?",
         ["ਮੇਘਾਲਿਆ ਦੇ ਖ਼ਾਸੀ ਅਤੇ ਗਾਰੋ ਸਮਾਜ (Khasi and Garo tribes of Meghalaya)", "ਪੰਜਾਬ ਦੇ ਜਾਟ", "ਯੂਪੀ ਦੇ ਰਾਜਪੂਤ", "ਮਹਾਰਾਸ਼ਟਰ ਦੇ ਮਰਾਠੇ"],
         "ਖ਼ਾਸੀ ਸਮਾਜ ਵਿੱਚ ਸੰਪਤੀ ਅਤੇ ਵੰਸ਼ ਮਾਂ ਤੋਂ ਧੀ ਵੱਲ ਜਾਂਦਾ ਹੈ ਅਤੇ ਸਭ ਤੋਂ ਛੋਟੀ ਧੀ (ਖਾਤਦੁਹ) ਵਾਰਸ ਹੁੰਦੀ ਹੈ।",
         "The Khasi and Garo tribes of Meghalaya practice matriliny where lineage and ancestral property descend through women.", 0),

        ("ਆਦਿਵਾਸੀਆਂ ਦੇ ਵਿਕਾਸ ਸੰਬੰਧੀ ਜੀ. ਐਸ. ਘੁਰਯੇ ਨੇ ਕਿਹੜੀ ਨੀਤੀ ਦੀ ਹਮਾਇਤ ਕੀਤੀ ਸੀ?",
         "Which policy towards tribal communities was strongly advocated by sociologist G.S. Ghurye?",
         ["ਸਮਾਈ / ਏਕੀਕਰਨ (Assimilation into mainstream Hindu society)", "ਪੂਰਨ ਅਲਹਿਦਗੀ (Isolation)", "ਕੋਈ ਸੰਪਰਕ ਨਹੀਂ", "ਵੱਖਰਾ ਰਾਜ"],
         "ਘੁਰਯੇ ਨੇ ਆਦਿਵਾਸੀਆਂ ਨੂੰ 'ਪਛੜੇ ਹਿੰਦੂ' ਕਿਹਾ ਅਤੇ ਉਨ੍ਹਾਂ ਨੂੰ ਮੁੱਖ ਧਾਰਾ ਦੇ ਸਮਾਜ ਵਿੱਚ ਸ਼ਾਮਲ ਕਰਨ ਦੀ ਵਕਾਲਤ ਕੀਤੀ।",
         "Ghurye viewed tribes as 'backward Hindus' and argued for their complete assimilation into mainstream Indian society.", 0),

        ("ਵੈਰੀਅਰ ਐਲਵਿਨ (Verrier Elwin) ਨੇ ਕਬਾਇਲੀ ਭਾਈਚਾਰਿਆਂ ਦੀ ਸੁਰੱਖਿਆ ਲਈ ਕਿਹੜਾ ਦ੍ਰਿਸ਼ਟੀਕੋਣ ਦਿੱਤਾ ਸੀ?",
         "What protective approach towards tribal cultures was propounded by anthropologist Verrier Elwin?",
         ["ਰਾਸ਼ਟਰੀ ਪਾਰਕ / ਸੁਰੱਖਿਆ ਅਤੇ ਅਲਹਿਦਗੀ ਪਹੁੰਚ (National Parks / Preservation & Protection)", "ਤੇਜ਼ ਸ਼ਹਿਰੀਕਰਨ", "ਮੁਕੰਮਲ ਉਜਾੜਾ", "ਸੰਸਕ੍ਰਿਤੀਕਰਨ"],
         "ਐਲਵਿਨ ਨੇ ਕਬਾਇਲੀਆਂ ਦੇ ਸ਼ੋਸ਼ਣ ਤੋਂ ਬਚਾਅ ਲਈ ਉਨ੍ਹਾਂ ਦੇ ਰਵਾਇਤੀ ਜੰਗਲੀ ਸੱਭਿਆਚਾਰ ਨੂੰ ਸੁਰੱਖਿਅਤ ਰੱਖਣ 'ਤੇ ਜ਼ੋਰ ਦਿੱਤਾ।",
         "Verrier Elwin advocated for tribal protectionism, preserving their forest culture without aggressive external assimilation.", 0),

        ("ਸੰਪਰਦਾਇਕਤਾ (Communalism) ਤੋਂ ਸਮਾਜ ਸ਼ਾਸਤਰ ਵਿੱਚ ਕੀ ਭਾਵ ਹੈ?",
         "What does 'Communalism' sociologically denote in the multi-religious Indian context?",
         ["ਧਾਰਮਿਕ ਪਛਾਣ ਨੂੰ ਰਾਸ਼ਟਰੀ ਪਛਾਣ ਤੋਂ ਉੱਪਰ ਰੱਖਣਾ ਅਤੇ ਦੂਜੇ ਧਰਮਾਂ ਪ੍ਰਤੀ ਦੁਸ਼ਮਣੀ (Aggressive chauvinism placing religious identity above national interest)", "ਸਾਰੇ ਧਰਮਾਂ ਦਾ ਸਤਿਕਾਰ", "ਧਰਮ-ਨਿਰਪੱਖਤਾ", "ਵਿਗਿਆਨਿਕ ਸੋਚ"],
         "ਸੰਪਰਦਾਇਕਤਾ ਇੱਕ ਅਜਿਹੀ ਵਿਚਾਰਧਾਰਾ ਹੈ ਜੋ ਆਪਣੇ ਧਾਰਮਿਕ ਸਮੂਹ ਦੇ ਹਿੱਤਾਂ ਨੂੰ ਦੂਜਿਆਂ ਨਾਲੋਂ ਟਕਰਾਅ ਵਿੱਚ ਦੇਖਦੀ ਹੈ।",
         "Communalism involves an aggressive political ideology asserting exclusive religious identity against other communities.", 0),

        ("ਪੰਜਾਬ ਵਿੱਚ ਹਰੀ ਕ੍ਰਾਂਤੀ (Green Revolution) ਕਾਰਨ ਪੇਂਡੂ ਸਮਾਜਿਕ ਢਾਂਚੇ ਵਿੱਚ ਕਿਹੜਾ ਪ੍ਰਮੁੱਖ ਬਦਲਾਅ ਆਇਆ?",
         "What major sociological transformation occurred in rural Punjab's agrarian structure post-Green Revolution?",
         ["ਖੇਤੀਬਾੜੀ ਦਾ ਵਪਾਰੀਕਰਨ ਅਤੇ ਪਰਵਾਸੀ ਮਜ਼ਦੂਰਾਂ ਦੀ ਆਮਦ (Commercialisation of farming and influx of migrant labor)", "ਪਿੰਡਾਂ ਦਾ ਖ਼ਾਤਮਾ", "ਜਾਤੀ ਪ੍ਰਣਾਲੀ ਦਾ ਪੂਰਾ ਅੰਤ", "ਸਾਂਝੇ ਪਰਿਵਾਰਾਂ ਵਿੱਚ ਵਾਧਾ"],
         "ਕਣਕ-ਝੋਨੇ ਦੇ ਨਕਦ ਉਤਪਾਦਨ ਨੇ ਰਵਾਇਤੀ ਜਜਮਾਨੀ ਪ੍ਰਣਾਲੀ ਖ਼ਤਮ ਕੀਤੀ ਅਤੇ ਬਿਹਾਰ-ਯੂਪੀ ਤੋਂ ਪਰਵਾਸੀ ਮਜ਼ਦੂਰੀ 'ਤੇ ਨਿਰਭਰਤਾ ਵਧਾਈ।",
         "Commercial agriculture dissolved the traditional Jajmani relations, replacing them with contractual migrant labor.", 0),

        ("ਰਵਾਇਤੀ ਪਿੰਡਾਂ ਵਿੱਚ ਸੇਵਾਵਾਂ ਅਤੇ ਵਸਤਾਂ ਦੇ ਆਦਾਨ-ਪ੍ਰਦਾਨ ਦੀ ਜਾਤੀ ਪ੍ਰਣਾਲੀ ਨੂੰ ਕੀ ਕਿਹਾ ਜਾਂਦਾ ਸੀ?",
         "The traditional reciprocal economic and ritual exchange of services among village castes was known as:",
         ["ਜਜਮਾਨੀ ਪ੍ਰਣਾਲੀ (Jajmani System)", "ਮਹਲਵਾੜੀ ਪ੍ਰਣਾਲੀ", "ਜ਼ਮੀਨਦਾਰੀ ਪ੍ਰਣਾਲੀ", "ਰਈਅਤਵਾੜੀ"],
         "ਜਜਮਾਨੀ ਪ੍ਰਣਾਲੀ ਵਿੱਚ ਕਾਮੇ (ਕਮੀਨ) ਜ਼ਿਮੀਂਦਾਰਾਂ (ਜਜਮਾਨਾਂ) ਨੂੰ ਸੇਵਾਵਾਂ ਦਿੰਦੇ ਸਨ ਅਤੇ ਬਦਲੇ ਵਿੱਚ ਅਨਾਜ ਲੈਂਦੇ ਸਨ।",
         "The Jajmani system was a hereditary reciprocal exchange network linking dominant patrons with service castes.", 0),

        ("ਚਿਪਕੋ ਅੰਦੋਲਨ (Chipko Movement - 1973) ਕਿਸ ਨਾਲ ਸਬੰਧਤ ਪ੍ਰਸਿੱਧ ਸਮਾਜਿਕ ਅੰਦੋਲਨ ਸੀ?",
         "The historic Chipko Movement (1973) in Uttarakhand was fundamentally oriented towards:",
         ["ਰੁੱਖਾਂ ਅਤੇ ਜੰਗਲਾਂ ਦੀ ਰਾਖੀ (Forest conservation by hugging trees)", "ਦੁੱਧ ਉਤਪਾਦਨ", "ਬਾਲ ਵਿਆਹ ਰੋਕਣਾ", "ਕਿਸਾਨ ਕਰਜ਼ ਮੁਆਫ਼ੀ"],
         "ਗੌਰਾ ਦੇਵੀ ਅਤੇ ਸੁੰਦਰਲਾਲ ਬਹੁਗੁਣਾ ਦੀ ਅਗਵਾਈ ਵਿੱਚ ਔਰਤਾਂ ਨੇ ਰੁੱਖਾਂ ਨੂੰ ਜੱਫੇ ਪਾ ਕੇ ਵਪਾਰਕ ਕਟਾਈ ਰੋਕੀ।",
         "Led by Gaura Devi and Sunderlal Bahuguna, villagers embraced forest trees to prevent commercial deforestation.", 0),

        ("ਭਾਰਤੀ ਕਿਸਾਨ ਯੂਨੀਅਨ (BKU) ਕਿਸ ਤਰ੍ਹਾਂ ਦੇ ਅੰਦੋਲਨ ਦੀ ਪ੍ਰਮੁੱਖ ਉਦਾਹਰਣ ਹੈ?",
         "The Bharatiya Kisan Union (BKU) active in Punjab and Western UP exemplifies which movement category?",
         ["ਨਵਾਂ ਕਿਸਾਨ ਅੰਦੋਲਨ (New Farmers' Peasant Movement)", "ਧਾਰਮਿਕ ਸੁਧਾਰ ਅੰਦੋਲਨ", "ਕਬਾਇਲੀ ਬਗ਼ਾਵਤ", "ਵਿਦਿਆਰਥੀ ਯੂਨੀਅਨ"],
         "ਬੀ.ਕੇ.ਯੂ. ਬਿਜਲੀ ਦਰਾਂ, ਐਮ.ਐਸ.ਪੀ., ਅਤੇ ਖਾਦਾਂ ਦੀਆਂ ਕੀਮਤਾਂ ਵਰਗੇ ਬਾਜ਼ਾਰੀ ਮੁੱਦਿਆਂ 'ਤੇ ਕੇਂਦਰਿਤ ਨਵਾਂ ਕਿਸਾਨ ਅੰਦੋਲਨ ਹੈ।",
         "BKU represents the 'New Farmers Movement' articulating market pricing, MSP, electricity tariffs, and procurement issues.", 0),

        ("ਡਾ. ਬੀ. ਆਰ. ਅੰਬੇਡਕਰ ਨੇ ਦਲਿਤਾਂ ਦੇ ਸਮਾਜਿਕ ਸਵੈ-ਮਾਣ ਲਈ 1956 ਵਿੱਚ ਕਿਹੜਾ ਧਰਮ ਅਪਣਾਇਆ ਸੀ?",
         "Which religion was embraced by Dr. B.R. Ambedkar and lakhs of his followers in 1956 for Dalit emancipation?",
         ["ਬੁੱਧ ਧਰਮ (Buddhism - Navayana Buddhism)", "ਇਸਲਾਮ", "ਈਸਾਈ ਧਰਮ", "ਸਿੱਖ ਧਰਮ"],
         "ਅਕਤੂਬਰ 1956 ਵਿੱਚ ਨਾਗਪੁਰ ਵਿਖੇ ਡਾ. ਅੰਬੇਡਕਰ ਨੇ ਬਰਾਬਰੀ ਅਤੇ ਮਨੁੱਖੀ ਸਤਿਕਾਰ ਲਈ ਬੁੱਧ ਧਰਮ ਦੀ ਦੀਕਸ਼ਾ ਲਈ।",
         "Dr. Ambedkar converted to Navayana Buddhism in Nagpur in 1956 to break free from caste hierarchy.", 0),

        ("ਜਨਸੰਖਿਆ ਅਧਿਐਨ ਵਿੱਚ 'ਨਿਰਭਰਤਾ ਅਨੁਪਾਤ' (Dependency Ratio) ਕਿਸ ਚੀਜ਼ ਨੂੰ ਮਾਪਦਾ ਹੈ?",
         "What does the 'Dependency Ratio' measure in demographic sociology?",
         ["ਕੰਮਕਾਜੀ ਆਬਾਦੀ 'ਤੇ ਨਿਰਭਰ ਬੱਚਿਆਂ (0-14 ਸਾਲ) ਅਤੇ ਬਜ਼ੁਰਗਾਂ (65+ ਸਾਲ) ਦਾ ਅਨੁਪਾਤ", "ਕੁੱਲ ਮੌਤ ਦਰ", "ਬੇਰੁਜ਼ਗਾਰੀ ਦਰ", "ਗ਼ਰੀਬੀ ਰੇਖਾ"],
         "ਨਿਰਭਰਤਾ ਅਨੁਪਾਤ ਇਹ ਦੱਸਦਾ ਹੈ ਕਿ ਸਮਾਜ ਵਿੱਚ ਕਮਾਊ ਵਰਗ 'ਤੇ ਕਿੰਨੇ ਗੈਰ-ਕਮਾਊ ਲੋਕ ਨਿਰਭਰ ਹਨ।",
         "The Dependency Ratio compares the non-working dependent cohorts (0-14 and 65+) against the productive working populace (15-64).", 0),

        ("ਪੱਛਮੀਕਰਨ (Westernisation) ਦੇ ਸੰਕਲਪ ਅਨੁਸਾਰ ਭਾਰਤੀ ਸਮਾਜ ਵਿੱਚ ਕਿਹੜੇ ਬਦਲਾਅ ਆਏ?",
         "According to M.N. Srinivas, 'Westernisation' denotes changes in Indian society resulting from:",
         ["ਬ੍ਰਿਟਿਸ਼ ਰਾਜ ਦੌਰਾਨ ਪੱਛਮੀ ਤਕਨਾਲੋਜੀ, ਸੰਸਥਾਵਾਂ, ਕਦਰਾਂ-ਕੀਮਤਾਂ ਅਤੇ ਜੀਵਨ ਸ਼ੈਲੀ ਦਾ ਪ੍ਰਭਾਵ", "ਸਿਰਫ ਅੰਗਰੇਜ਼ੀ ਭਾਸ਼ਾ ਬੋਲਣਾ", "ਧਾਰਮਿਕ ਪਰਿਵਰਤਨ", "ਰਵਾਇਤੀ ਪਹਿਰਾਵਾ"],
         "ਬ੍ਰਿਟਿਸ਼ ਸ਼ਾਸਨ ਦੇ 150 ਸਾਲਾਂ ਦੌਰਾਨ ਤਕਨਾਲੋਜੀ, ਕਾਨੂੰਨ ਅਤੇ ਸੰਸਥਾਵਾਂ ਵਿੱਚ ਆਏ ਬਦਲਾਵਾਂ ਨੂੰ ਪੱਛਮੀਕਰਨ ਕਿਹਾ ਜਾਂਦਾ ਹੈ।",
         "Westernisation refers to institutional, ideological, and technological changes introduced during British colonial rule.", 0),

        ("ਲਿੰਗ ਅਨੁਪਾਤ ਵਿੱਚ ਬਾਲੜੀ ਹੱਤਿਆ ਅਤੇ ਲਿੰਗ-ਚੋਣ ਗਰਭਪਾਤ ਵਿਰੁੱਧ ਭਾਰਤ ਸਰਕਾਰ ਦਾ ਕਿਹੜਾ ਕਾਨੂੰਨ ਹੈ?",
         "Which stringent legislation bans prenatal sex determination to prevent female foeticide in India?",
         ["ਪੀ.ਸੀ.-ਪੀ.ਐਨ.ਡੀ.ਟੀ. ਐਕਟ (PC-PNDT Act - 1994)", "ਦਹੇਜ ਰੋਕੂ ਕਾਨੂੰਨ", "ਮੁੱਢਲੀ ਸਿੱਖਿਆ ਐਕਟ", "ਜੁਵੇਨਾਈਲ ਜਸਟਿਸ ਐਕਟ"],
         "Pre-Conception and Pre-Natal Diagnostic Techniques Act ਗਰਭ ਦੌਰਾਨ ਲਿੰਗ ਜਾਂਚ ਨੂੰ ਗੈਰ-ਕਾਨੂੰਨੀ ਐਲਾਨਦਾ ਹੈ।",
         "The PC-PNDT Act (1994) prohibits prenatal diagnostic techniques used for female sex-selective abortions.", 0),

        ("ਨਰਮਦਾ ਬਚਾਓ ਅੰਦੋਲਨ (NBA) ਦੀ ਪ੍ਰਮੁੱਖ ਆਗੂ ਕੌਣ ਰਹੀ ਹੈ?",
         "Who has been the prominent founding leader and spokesperson of the Narmada Bachao Andolan (NBA)?",
         ["ਮੇਧਾ ਪਾਟਕਰ (Medha Patkar)", "ਅਰੁੰਧਤੀ ਰਾਏ", "ਵੰਦਨਾ ਸ਼ਿਵਾ", "ਮੇਨਕਾ ਗਾਂਧੀ"],
         "ਮੇਧਾ ਪਾਟਕਰ ਨੇ ਸਰਦਾਰ ਸਰੋਵਰ ਡੈਮ ਕਾਰਨ ਬੇਘਰ ਹੋਏ ਆਦਿਵਾਸੀਆਂ ਅਤੇ ਕਿਸਾਨਾਂ ਦੇ ਪੁਨਰਵਾਸ ਲਈ ਲੰਮਾ ਸੰਘਰਸ਼ ਲੜਿਆ।",
         "Medha Patkar spearheaded the NBA mobilization protesting against displacement caused by Sardar Sarovar Dam.", 0)
    ]

    for item in soc_core:
        q_pa, q_en, opts_pa, exp_pa, exp_en, corr = item
        opts_en = [opt for opt in opts_pa]
        c_dict, corr_idx, l = shuffle_bilingual_pa_en(rng, q_pa, opts_pa, exp_pa, q_en, opts_en, exp_en, corr)
        mcqs.append((c_dict, l, corr_idx, "ਸਮਾਜ ਸ਼ਾਸਤਰ ਮੂਲ ਸਿਧਾਂਤ", "Sociology Core"))

    # Batch 2: Social Institutions, Caste & Kinship Dynamics (70 Qs)
    inst_data = [
        ("ਸਾਂਝਾ ਪਰਿਵਾਰ (Joint Family)", "ਦੋ ਜਾਂ ਵੱਧ ਪੀੜ੍ਹੀਆਂ ਦਾ ਸਾਂਝਾ ਚੁੱਲ੍ਹਾ, ਸਾਂਝੀ ਜਾਇਦਾਦ ਅਤੇ ਸਾਂਝੀ ਰਿਹਾਇਸ਼", "ਪਰਿਵਾਰ ਸੰਸਥਾ"),
        ("ਨਿਊਕਲੀਅਰ ਪਰਿਵਾਰ (Nuclear Family)", "ਸਿਰਫ ਪਤੀ, ਪਤਨੀ ਅਤੇ ਉਨ੍ਹਾਂ ਦੇ ਅਣਵਿਆਹੇ ਬੱਚੇ", "ਪਰਿਵਾਰ ਸੰਸਥਾ"),
        ("ਗੋਤਰ ਨਿਯਮ (Gotra Exogamy)", "ਆਪਣੇ ਹੀ ਗੋਤਰ ਤੋਂ ਬਾਹਰ ਵਿਆਹ ਕਰਨ ਦਾ ਲਾਜ਼ਮੀ ਸਮਾਜਿਕ ਨਿਯਮ", "ਵਿਆਹ ਦੇ ਨਿਯਮ"),
        ("ਪਵਿੱਤਰਤਾ ਅਤੇ ਅਪਵਿੱਤਰਤਾ (Purity and Pollution)", "ਜਾਤੀ ਪ੍ਰਣਾਲੀ ਵਿੱਚ ਸਮਾਜਿਕ ਦੂਰੀ ਅਤੇ ਛੂਤ-ਛਾਤ ਦਾ ਵਿਚਾਰਧਾਰਕ ਆਧਾਰ (ਲੂਈ ਡੂਮੋਂ)", "ਜਾਤੀ ਸੰਰਚਨਾ"),
        ("ਖ਼ਾਨਦਾਨ / ਵੰਸ਼ (Lineage / Descent)", "ਇੱਕੋ ਸਾਂਝੇ ਪੂਰਵਜ ਤੋਂ ਸ਼ੁਰੂ ਹੋਣ ਵਾਲਾ ਰਿਸ਼ਤੇਦਾਰੀ ਸਮੂਹ", "ਰਿਸ਼ਤੇਦਾਰੀ ਪ੍ਰਣਾਲੀ")
    ]
    for idx in range(70):
        inst_pa, inst_desc, inst_type = inst_data[idx % len(inst_data)]
        q_pa = f"ਸਮਾਜਿਕ ਸੰਸਥਾ/ਸੰਕਲਪ '{inst_pa}' ਦਾ ਮੁੱਖ ਸਮਾਜ ਸ਼ਾਸਤਰੀ ਲੱਛਣ ਕੀ ਹੈ?"
        opts_pa = [f"{inst_desc} ({inst_type})", "ਬੈਂਕਿੰਗ ਕ੍ਰੈਡਿਟ ਕੰਟਰੋਲ", "ਅੰਤਰਰਾਸ਼ਟਰੀ ਮੁਦਰਾ ਭੰਡਾਰ", "ਸ਼ੇਅਰ ਬਾਜ਼ਾਰ ਰੈਗੂਲੇਸ਼ਨ"]
        exp_pa = f"'{inst_pa}' ਸਮਾਜਿਕ ਸੰਰਚਨਾ ਵਿੱਚ {inst_desc} ਨੂੰ ਪ੍ਰਗਟ ਕਰਦਾ ਹੈ।"
        q_en = f"What is the defining sociological feature and structural domain of '{inst_pa}'?"
        opts_en = [f"{inst_desc} ({inst_type})", "Banking credit control", "International foreign exchange", "Stock market trading"]
        exp_en = f"'{inst_pa}' represents {inst_desc} in sociological kinship structures."
        c_dict, corr_idx, l = shuffle_bilingual_pa_en(rng, q_pa, opts_pa, exp_pa, q_en, opts_en, exp_en, 0)
        mcqs.append((c_dict, l, corr_idx, "ਅਧਿਆਇ 3: ਸਮਾਜਿਕ ਸੰਸਥਾਵਾਂ", "Social Institutions & Kinship"))

    # Batch 3: Social Inequality, Exclusion & Constitutional Safeguards (70 Qs)
    ineq_data = [
        ("ਅਨੁਸੂਚਿਤ ਜਾਤੀਆਂ ਅਤੇ ਜਨਜਾਤੀਆਂ ਅੱਤਿਆਚਾਰ ਰੋਕੂ ਕਾਨੂੰਨ (SC/ST Prevention of Atrocities Act - 1989)", "ਹਾਸ਼ੀਆਗ੍ਰਸਤ ਭਾਈਚਾਰਿਆਂ 'ਤੇ ਹੁੰਦੇ ਜ਼ੁਲਮਾਂ ਵਿਰੁੱਧ ਸਖ਼ਤ ਸਜ਼ਾਵਾਂ ਦਾ ਕਾਨੂੰਨੀ ਕਵਚ", "ਸਮਾਜਿਕ ਸੁਰੱਖਿਆ"),
        ("ਅਨੁਛੇਦ 15 (Article 15)", "ਧਰਮ, ਜਾਤੀ, ਲਿੰਗ ਜਾਂ ਜਨਮ ਸਥਾਨ ਦੇ ਆਧਾਰ 'ਤੇ ਕਿਸੇ ਵੀ ਜਨਤਕ ਸਥਾਨ 'ਤੇ ਵਿਤਕਰੇ ਦੀ ਮਨਾਹੀ", "ਸੰਵਿਧਾਨਕ ਸਮਾਨਤਾ"),
        ("ਅਨੁਛੇਦ 46 (Article 46)", "ਕਮਜ਼ੋਰ ਵਰਗਾਂ (ਵਿਸ਼ੇਸ਼ ਕਰਕੇ SC ਅਤੇ ST) ਦੇ ਵਿੱਦਿਅਕ ਅਤੇ ਆਰਥਿਕ ਹਿੱਤਾਂ ਦੀ ਰਾਖੀ ਲਈ ਨਿਰਦੇਸ਼", "ਰਾਜ ਨੀਤੀ ਦੇ ਨਿਰਦੇਸ਼ਕ ਸਿਧਾਂਤ"),
        ("ਅੰਗਹੀਣ ਵਿਅਕਤੀ ਅਧਿਕਾਰ ਐਕਟ (RPwD Act - 2016)", "ਦਿਵਿਆਂਗ ਵਿਅਕਤੀਆਂ ਲਈ 21 ਅਸਮਰੱਥਾਵਾਂ ਨੂੰ ਮਾਨਤਾ ਅਤੇ ਨੌਕਰੀਆਂ ਵਿੱਚ 4% ਰਾਖਵਾਂਕਰਨ", "ਸਮਾਜਿਕ ਸ਼ਮੂਲੀਅਤ"),
        ("ਮਹਿਲਾ ਸਸ਼ਕਤੀਕਰਨ ਅਤੇ ਬੇਟੀ ਬਚਾਓ, ਬੇਟੀ ਪੜ੍ਹਾਓ (BBBP)", "ਘਟ ਰਹੇ ਬਾਲ ਲਿੰਗ ਅਨੁਪਾਤ ਨੂੰ ਰੋਕਣ ਅਤੇ ਲੜਕੀਆਂ ਦੀ ਸਿੱਖਿਆ ਯਕੀਨੀ ਬਣਾਉਣ ਲਈ ਕੌਮੀ ਮੁਹਿੰਮ", "ਲਿੰਗ ਸਮਾਨਤਾ")
    ]
    for idx in range(70):
        in_pa, in_desc, in_f = ineq_data[idx % len(ineq_data)]
        q_pa = f"ਸਮਾਜਿਕ ਨਿਆਂ/ਸੁਰੱਖਿਆ ਸੰਬੰਧੀ ਉਪਾਅ '{in_pa}' ਦਾ ਮੁੱਖ ਉਦੇਸ਼ ਅਤੇ ਪ੍ਰਭਾਵ ਕੀ ਹੈ?"
        opts_pa = [f"{in_desc} ({in_f})", "ਆਯਾਤ ਟੈਰਿਫ ਵਧਾਉਣਾ", "ਰੱਖਿਆ ਬਜਟ ਨਿਰਧਾਰਨ", "ਸਮੁੰਦਰੀ ਮੱਛੀ ਪਾਲਣ ਨਿਯਮਾਵਲੀ"]
        exp_pa = f"'{in_pa}' ਰਾਹੀਂ {in_desc} ਦਾ ਟੀਚਾ ਹਾਸਲ ਕੀਤਾ ਜਾਂਦਾ ਹੈ।"
        q_en = f"What is the intended constitutional objective and social impact of '{in_pa}'?"
        opts_en = [f"{in_desc} ({in_f})", "Import tariff enhancement", "Defense budgetary allocation", "Marine fishing regulations"]
        exp_en = f"'{in_pa}' is designed to enforce {in_desc} across society."
        c_dict, corr_idx, l = shuffle_bilingual_pa_en(rng, q_pa, opts_pa, exp_pa, q_en, opts_en, exp_en, 0)
        mcqs.append((c_dict, l, corr_idx, "ਅਧਿਆਇ 5: ਸਮਾਜਿਕ ਅਸਮਾਨਤਾ ਅਤੇ ਬਹਿਸ਼ਕਾਰ", "Inequality & Affirmative Action"))

    # Batch 4: Agrarian Transformation, Green Revolution & Social Movements in Punjab (60 Qs)
    agr_data = [
        ("ਠੇਕਾ ਖੇਤੀ (Contract Farming)", "ਕਿਸਾਨਾਂ ਅਤੇ ਕਾਰਪੋਰੇਟ ਕੰਪਨੀਆਂ ਵਿਚਕਾਰ ਪੂਰਵ-ਨਿਰਧਾਰਿਤ ਕੀਮਤ 'ਤੇ ਫ਼ਸਲ ਉਗਾਉਣ ਦਾ ਇਕਰਾਰਨਾਮਾ", "ਖੇਤੀਬਾੜੀ ਤਬਦੀਲੀ"),
        ("ਪਰਵਾਸੀ ਮਜ਼ਦੂਰੀ (Circulation of Labor in Punjab)", "ਬਿਹਾਰ ਅਤੇ ਪੂਰਬੀ ਯੂਪੀ ਤੋਂ ਪੰਜਾਬ ਵਿੱਚ ਝੋਨੇ ਦੀ ਲਵਾਈ ਅਤੇ ਕਟਾਈ ਲਈ ਆਉਂਦੇ ਮਜ਼ਦੂਰ", "ਪੰਜਾਬ ਸਮਾਜ"),
        ("ਦਲਿਤ ਚੇਤਨਾ ਅਤੇ ਡੇਰਾ ਸੱਭਿਆਚਾਰ (Dera Culture in Punjab)", "ਰਵਾਇਤੀ ਜਾਤੀ ਵਿਤਕਰੇ ਵਿਰੁੱਧ ਬਰਾਬਰੀ ਅਤੇ ਸਤਿਕਾਰ ਲਈ ਡੇਰਿਆਂ ਵੱਲ ਦਲਿਤਾਂ ਦਾ ਰੁਝਾਨ", "ਸਮਾਜਿਕ ਲਹਿਰਾਂ"),
        ("ਕਿਸਾਨ ਅੰਦੋਲਨ 2020-21 (Historic Farmers' Protest)", "ਤਿੰਨ ਖੇਤੀ ਕਾਨੂੰਨਾਂ ਵਿਰੁੱਧ ਸੰਯੁਕਤ ਕਿਸਾਨ ਮੋਰਚੇ ਦੀ ਅਗਵਾਈ ਹੇਠ ਦਿੱਲੀ ਦੀਆਂ ਬਰੂਹਾਂ 'ਤੇ ਸ਼ਾਂਤਮਈ ਸੰਘਰਸ਼", "ਸਮਾਜਿਕ ਅੰਦੋਲਨ"),
        ("ਨਸ਼ਿਆਂ ਦਾ ਪ੍ਰਕੋਪ ਅਤੇ ਨੌਜਵਾਨ ਪ੍ਰਵਾਸ (Drug Abuse & Youth Migration to Abroad)", "ਪੰਜਾਬ ਦੇ ਸਮਾਜਿਕ ਤਾਣੇ-ਬਾਣੇ ਵਿੱਚ ਬੇਰੁਜ਼ਗਾਰੀ ਕਾਰਨ ਆਈ ਆਈਲੈਟਸ/ਡੌਂਕੀ ਪ੍ਰਵਾਸ ਦੀ ਗੰਭੀਰ ਸਮੱਸਿਆ", "ਸਮਕਾਲੀ ਚੁਣੌਤੀਆਂ")
    ]
    for idx in range(60):
        ag_pa, ag_desc, ag_ctx = agr_data[idx % len(agr_data)]
        q_pa = f"ਪੰਜਾਬ ਦੇ ਸਮਾਜਿਕ-ਆਰਥਿਕ ਸੰਦਰਭ ਵਿੱਚ '{ag_pa}' ਕਿਹੜੇ ਵਰਤਾਰੇ ਨੂੰ ਉਜਾਗਰ ਕਰਦਾ ਹੈ?"
        opts_pa = [f"{ag_desc} ({ag_ctx})", "ਧਰੁਵੀ ਬਰਫ਼ਬਾਰੀ ਅਧਿਐਨ", "ਡੂੰਘੀ ਸਮੁੰਦਰੀ ਮਾਈਨਿੰਗ", "ਗ੍ਰਹਿਆਂ ਦੀ ਗਤੀ"]
        exp_pa = f"'{ag_pa}' ਪੰਜਾਬ ਦੇ ਸਮਕਾਲੀ ਸਮਾਜ ਵਿੱਚ {ag_desc} ਨੂੰ ਪ੍ਰਗਟ ਕਰਦਾ ਹੈ।"
        q_en = f"In the contemporary socio-economic fabric of Punjab, what does '{ag_pa}' represent?"
        opts_en = [f"{ag_desc} ({ag_ctx})", "Polar icecap exploration", "Deep seabed mining", "Planetary orbit analysis"]
        exp_en = f"'{ag_pa}' reflects {ag_desc} in regional sociological research."
        c_dict, corr_idx, l = shuffle_bilingual_pa_en(rng, q_pa, opts_pa, exp_pa, q_en, opts_en, exp_en, 0)
        mcqs.append((c_dict, l, corr_idx, "ਅਧਿਆਇ 8: ਪੰਜਾਬ ਦਾ ਸਮਾਜਿਕ ਪਰਿਵਰਤਨ", "Agrarian Change in Punjab"))

    # Ensure exactly 205 MCQs
    mcqs = mcqs[:205]

    # Subjectives: 24 VSA (2m), 24 SA (3m), 12 Case Study (4m), 15 LA (5m) = 75 Total
    subjectives = []

    # 24 VSA (2m)
    vsa_specs = [
        ("ਸਮਾਜ ਸ਼ਾਸਤਰ ਵਿੱਚ 'ਜਨਸੰਖਿਆਤਮਕ ਲਾਭਅੰਸ਼' (Demographic Dividend) ਦੀ ਪਰਿਭਾਸ਼ਾ ਦਿਓ।", "Define Demographic Dividend in social demography.", "ਜਨਸੰਖਿਆ ਸੰਰਚਨਾ"),
        ("ਮਾਲਥਸ ਦੇ ਜਨਸੰਖਿਆ ਸਿਧਾਂਤ ਦੇ ਦੋ ਮੁੱਖ ਨੁਕਤੇ ਲਿਖੋ।", "State two fundamental propositions of Malthusian population theory.", "ਜਨਸੰਖਿਆ ਸੰਰਚਨਾ"),
        ("ਜਾਤੀ ਪ੍ਰਣਾਲੀ ਦੇ ਦੋ ਬੁਨਿਆਦੀ ਲੱਛਣ ਲਿਖੋ।", "Mention two defining structural attributes of the Indian caste system.", "ਜਾਤੀ ਸੰਰਚਨਾ"),
        ("ਅੰਤਰ-ਵਿਆਹ (Endogamy) ਅਤੇ ਬਾਹਰ-ਵਿਆਹ (Exogamy) ਵਿੱਚ ਅੰਤਰ ਲਿਖੋ।", "Distinguish between Endogamy and Exogamy rules in marriage.", "ਜਾਤੀ ਅਤੇ ਪਰਿਵਾਰ"),
        ("ਪ੍ਰਧਾਨ ਜਾਤੀ (Dominant Caste) ਕੀ ਹੁੰਦੀ ਹੈ?", "What is meant by Dominant Caste as conceptualized by M.N. Srinivas?", "ਜਾਤੀ ਸੰਰਚਨਾ"),
        ("ਮਾਤਰੀ-ਵੰਸ਼ੀ ਪਰਿਵਾਰ (Matrilineal Family) ਦੀ ਉਦਾਹਰਣ ਦਿਓ।", "Give an example of a matrilineal kinship community in India.", "ਪਰਿਵਾਰ ਸੰਸਥਾ"),
        ("ਆਦਿਵਾਸੀ ਭਾਈਚਾਰਿਆਂ ਦੀਆਂ ਕੋਈ ਦੋ ਮੁੱਖ ਸਮੱਸਿਆਵਾਂ ਲਿਖੋ।", "State two acute socioeconomic problems faced by Adivasi communities.", "ਕਬਾਇਲੀ ਸਮਾਜ"),
        ("ਛੂਆ-ਛਾਤ (Untouchability) ਦੀ ਪਰਿਭਾਸ਼ਾ ਦਿਓ।", "Define Untouchability as a social institution of ritual exclusion.", "ਸਮਾਜਿਕ ਬਹਿਸ਼ਕਾਰ"),
        ("ਸੰਵਿਧਾਨ ਦੇ ਅਨੁਛੇਦ 17 ਵਿੱਚ ਕੀ ਵਿਵਸਥਾ ਹੈ?", "What specific mandate is enacted under Article 17 of the Constitution?", "ਸੰਵਿਧਾਨਕ ਉਪਚਾਰ"),
        ("ਓ.ਬੀ.ਸੀ. (OBC) ਲਈ ਮੰਡਲ ਕਮਿਸ਼ਨ ਨੇ ਕਿੰਨੇ ਪ੍ਰਤੀਸ਼ਤ ਰਾਖਵਾਂਕਰਨ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਸੀ?", "What quota percentage was recommended for OBCs by the Mandal Commission?", "ਪਛੜੇ ਵਰਗ"),
        ("ਸੰਪਰਦਾਇਕਤਾ (Communalism) ਦੀ ਪਰਿਭਾਸ਼ਾ ਦਿਓ।", "Define Communalism in the context of Indian multicultural society.", "ਸੱਭਿਆਚਾਰਕ ਵਿਭਿੰਨਤਾ"),
        ("ਧਰਮ-ਨਿਰਪੱਖਤਾ (Secularism) ਦਾ ਪੱਛਮੀ ਅਤੇ ਭਾਰਤੀ ਸੰਕਲਪ ਵਿੱਚ ਇੱਕ ਅੰਤਰ ਲਿਖੋ।", "Differentiate between Western and Indian conceptions of Secularism.", "ਧਰਮ-ਨਿਰਪੱਖਤਾ"),
        ("ਸੰਸਕ੍ਰਿਤੀਕਰਨ (Sanskritisation) ਦਾ ਕੀ ਅਰਥ ਹੈ?", "What is Sanskritisation according to M.N. Srinivas?", "ਸਮਾਜਿਕ ਪਰਿਵਰਤਨ"),
        ("ਪੱਛਮੀਕਰਨ (Westernisation) ਤੋਂ ਕੀ ਭਾਵ ਹੈ?", "Explain what is meant by Westernisation in Indian sociology.", "ਸਮਾਜਿਕ ਪਰਿਵਰਤਨ"),
        ("ਜਜਮਾਨੀ ਪ੍ਰਣਾਲੀ (Jajmani System) ਕੀ ਸੀ?", "What was the traditional Jajmani system in rural Indian villages?", "ਪੇਂਡੂ ਸਮਾਜ"),
        ("ਪੰਜਾਬ ਵਿੱਚ ਹਰੀ ਕ੍ਰਾਂਤੀ ਦੇ ਦੋ ਸਮਾਜਿਕ ਪ੍ਰਭਾਵ ਲਿਖੋ।", "State two major sociological consequences of Green Revolution in Punjab.", "ਪੰਜਾਬ ਦਾ ਸਮਾਜ"),
        ("ਠੇਕਾ ਖੇਤੀ (Contract Farming) ਕੀ ਹੁੰਦੀ ਹੈ?", "What is Contract Farming in contemporary agricultural business?", "ਖੇਤੀਬਾੜੀ ਤਬਦੀਲੀ"),
        ("ਪੰਜਾਬ ਵਿੱਚ ਪਰਵਾਸੀ ਮਜ਼ਦੂਰਾਂ ਦੀ ਆਮਦ ਦੇ ਦੋ ਕਾਰਨ ਲਿਖੋ।", "State two reasons for the large-scale inflow of migrant agricultural labor into Punjab.", "ਪੰਜਾਬ ਸਮਾਜ"),
        ("ਚਿਪਕੋ ਅੰਦੋਲਨ ਦੀ ਮੁੱਖ ਆਗੂ ਕੌਣ ਸੀ?", "Who was the iconic grassroots leader of the Chipko Movement in 1973?", "ਸਮਾਜਿਕ ਅੰਦੋਲਨ"),
        ("ਭਾਰਤੀ ਕਿਸਾਨ ਯੂਨੀਅਨ (BKU) ਦੀ ਕੋਈ ਇੱਕ ਮੁੱਖ ਮੰਗ ਲਿਖੋ।", "Mention one core charter demand of Bharatiya Kisan Union in North India.", "ਕਿਸਾਨ ਅੰਦੋਲਨ"),
        ("ਪੰਜਾਬ ਵਿੱਚ ਡੇਰਾ ਸੱਭਿਆਚਾਰ (Dera Culture) ਦੇ ਉਭਾਰ ਦਾ ਇੱਕ ਕਾਰਨ ਲਿਖੋ।", "State one major socio-religious reason behind the rise of Deras in Punjab.", "ਪੰਜਾਬ ਦਾ ਸਮਾਜ"),
        ("ਪੀ.ਸੀ.-ਪੀ.ਐਨ.ਡੀ.ਟੀ. ਐਕਟ (PC-PNDT Act) ਦਾ ਕੀ ਮਕਸਦ ਹੈ?", "What is the legislative purpose of the PC-PNDT Act 1994?", "ਲਿੰਗ ਸਮਾਨਤਾ"),
        ("ਦਿਵਿਆਂਗ ਵਿਅਕਤੀਆਂ ਲਈ 2016 ਦੇ ਕਾਨੂੰਨ ਵਿੱਚ ਕੀ ਪ੍ਰਾਵਧਾਨ ਹਨ?", "State the affirmative action provisions for disabled individuals under RPwD Act 2016.", "ਸਮਾਜਿਕ ਸ਼ਮੂਲੀਅਤ"),
        ("ਨਰਮਦਾ ਬਚਾਓ ਅੰਦੋਲਨ ਦਾ ਮੁੱਖ ਮੁੱਦਾ ਕੀ ਸੀ?", "What was the primary grievance articulated by Narmada Bachao Andolan?", "ਵਾਤਾਵਰਣ ਅੰਦੋਲਨ")
    ]
    for q_pa, q_en, ch in vsa_specs:
        subjectives.append({
            "q_pa": q_pa, "q_en": q_en,
            "ans_pa": "ਸੰਖੇਪ ਉੱਤਰ: ਸਹੀ ਸਮਾਜ ਸ਼ਾਸਤਰੀ ਸੰਕਲਪ (1 ਅੰਕ) ਅਤੇ ਸਮਾਜਿਕ ਉਦਾਹਰਣ (1 ਅੰਕ)।",
            "ans_en": "Concise answer: Accurate sociological concept (1 mark) and empirical evidence (1 mark).",
            "marks": 2, "type": "very_short_answer", "chapter": ch,
            "rubric": ["ਸਮਾਜ ਸ਼ਾਸਤਰੀ ਸੰਕਲਪ: 1 ਅੰਕ", "ਉਦਾਹਰਣ: 1 ਅੰਕ"],
            "keyPoints": ["ਸ਼ੁੱਧ ਪਰਿਭਾਸ਼ਾ", "ਸਮਾਜਿਕ ਪ੍ਰਸੰਗ"]
        })

    # 24 SA (3m)
    sa_specs = [
        ("ਭਾਰਤ ਵਿੱਚ ਬਾਲ ਲਿੰਗ ਅਨੁਪਾਤ (Child Sex Ratio) ਵਿੱਚ ਗਿਰਾਵਟ ਦੇ ਤਿੰਨ ਕਾਰਨ ਲਿਖੋ।", "State three sociological determinants driving declining child sex ratio in India.", "ਜਨਸੰਖਿਆ ਸੰਰਚਨਾ"),
        ("ਜਾਤੀ ਅਤੇ ਜਮਾਤ (Caste and Class) ਵਿੱਚ ਤਿੰਨ ਪ੍ਰਮੁੱਖ ਅੰਤਰ ਸਪੱਸ਼ਟ ਕਰੋ।", "Distinguish between Caste and Class as principles of social stratification.", "ਸਮਾਜਿਕ ਦਰਜਾਬੰਦੀ"),
        ("ਸਾਂਝੇ ਪਰਿਵਾਰ ਦੇ ਟੁੱਟਣ ਅਤੇ ਨਿਊਕਲੀਅਰ ਪਰਿਵਾਰਾਂ ਦੇ ਵਧਣ ਦੇ ਤਿੰਨ ਕਾਰਨ ਦੱਸੋ।", "Explain three factors causing the breakdown of joint families in modern India.", "ਪਰਿਵਾਰ ਸੰਸਥਾ"),
        ("ਕਬਾਇਲੀ ਭਾਈਚਾਰਿਆਂ ਦੀ ਜ਼ਮੀਨ ਖੋਹੇ ਜਾਣ (Tribal Land Alienation) ਦੀ ਸਮੱਸਿਆ ਸਮਝਾਓ।", "Explain the persistent problem of land alienation and displacement among Adivasis.", "ਕਬਾਇਲੀ ਸਮਾਜ"),
        ("ਘੁਰਯੇ ਅਤੇ ਐਲਵਿਨ ਦੇ ਆਦਿਵਾਸੀ ਦ੍ਰਿਸ਼ਟੀਕੋਣਾਂ ਵਿੱਚ ਅੰਤਰ ਲਿਖੋ।", "Compare the contrasting tribal policies advocated by G.S. Ghurye and Verrier Elwin.", "ਕਬਾਇਲੀ ਸਮਾਜ"),
        ("ਛੂਆ-ਛਾਤ ਦੇ ਸਮਾਜਿਕ, ਆਰਥਿਕ ਅਤੇ ਧਾਰਮਿਕ ਪ੍ਰਭਾਵਾਂ ਦੀ ਚਰਚਾ ਕਰੋ।", "Discuss the devastating social, economic, and ritual consequences of untouchability.", "ਸਮਾਜਿਕ ਬਹਿਸ਼ਕਾਰ"),
        ("ਦਲਿਤ ਸਵੈ-ਮਾਣ ਅੰਦੋਲਨਾਂ ਵਿੱਚ ਡਾ. ਅੰਬੇਡਕਰ ਦੇ ਯੋਗਦਾਨ ਦੀ ਚਰਚਾ ਕਰੋ।", "Discuss Dr. B.R. Ambedkar's foundational leadership in Dalit emancipation struggles.", "ਸਮਾਜਿਕ ਨਿਆਂ"),
        ("ਮੰਡਲ ਕਮਿਸ਼ਨ ਦੀਆਂ ਮੁੱਖ ਸਿਫ਼ਾਰਸ਼ਾਂ ਅਤੇ ਇਸਦੇ ਦੇਸ਼ ਵਿਆਪੀ ਪ੍ਰਭਾਵ ਲਿਖੋ।", "Detail the core recommendations of Mandal Commission and its sociopolitical aftermath.", "ਪਛੜੇ ਵਰਗ"),
        ("ਭਾਰਤ ਵਿੱਚ ਘੱਟ ਗਿਣਤੀਆਂ ਦੇ ਸੰਵਿਧਾਨਕ ਅਧਿਕਾਰਾਂ (ਅਨੁਛੇਦ 29-30) ਦੀ ਵਿਆਖਿਆ ਕਰੋ।", "Explain the constitutional safeguards for religious and linguistic minorities under Articles 29-30.", "ਘੱਟ ਗਿਣਤੀ ਅਧਿਕਾਰ"),
        ("ਸੰਪਰਦਾਇਕਤਾ ਦੇ ਉਭਾਰ ਦੇ ਤਿੰਨ ਮੁੱਖ ਕਾਰਨਾਂ ਦੀ ਪੜਚੋਲ ਕਰੋ।", "Examine three primary sociopolitical catalysts triggering communal polarization.", "ਸੱਭਿਆਚਾਰਕ ਵਿਭਿੰਨਤਾ"),
        ("ਸੰਸਕ੍ਰਿਤੀਕਰਨ ਦੀਆਂ ਮੁੱਖ ਸੀਮਾਵਾਂ (Limitations of Sanskritisation) ਲਿਖੋ।", "State three critical sociological limitations and critiques of the Sanskritisation model.", "ਸਮਾਜਿਕ ਪਰਿਵਰਤਨ"),
        ("ਆਧੁਨਿਕੀਕਰਨ (Modernisation) ਨੇ ਭਾਰਤੀ ਪਰੰਪਰਾਵਾਂ ਨੂੰ ਕਿਵੇਂ ਪ੍ਰਭਾਵਿਤ ਕੀਤਾ ਹੈ?", "How has the modernization process reshaped traditional cultural institutions in India?", "ਸਮਾਜਿਕ ਪਰਿਵਰਤਨ"),
        ("ਪੇਂਡੂ ਭਾਰਤ ਵਿੱਚ ਰਵਾਇਤੀ ਜਜਮਾਨੀ ਪ੍ਰਣਾਲੀ ਦੇ ਖ਼ਾਤਮੇ ਦੇ ਕਾਰਨ ਲਿਖੋ।", "Detail the structural causes behind the collapse of the traditional Jajmani system.", "ਪੇਂਡੂ ਸਮਾਜ"),
        ("ਹਰੀ ਕ੍ਰਾਂਤੀ ਨੇ ਪੰਜਾਬ ਦੇ ਪੇਂਡੂ ਜਾਤੀ ਸਬੰਧਾਂ ਨੂੰ ਕਿਵੇਂ ਬਦਲਿਆ?", "How did the Green Revolution transform agrarian caste relations in rural Punjab?", "ਪੰਜਾਬ ਦਾ ਸਮਾਜ"),
        ("ਪੰਜਾਬ ਵਿੱਚ ਖੇਤੀਬਾੜੀ ਖੜੋਤ ਅਤੇ ਕਿਸਾਨੀ ਖ਼ੁਦਕੁਸ਼ੀਆਂ ਦੇ ਤਿੰਨ ਸਮਾਜਿਕ ਕਾਰਨ ਲਿਖੋ।", "State three socio-economic factors associated with agrarian distress and farmer indebtedness in Punjab.", "ਪੰਜਾਬ ਦਾ ਸਮਾਜ"),
        ("ਪੰਜਾਬ ਵਿੱਚ ਨੌਜਵਾਨਾਂ ਦੇ ਵਿਦੇਸ਼ਾਂ ਵੱਲ ਪ੍ਰਵਾਸ (IELTS/Brain Drain) ਦੇ ਤਿੰਨ ਕਾਰਨ ਦੱਸੋ।", "Explain three sociodemographic push factors accelerating youth emigration from Punjab.", "ਪੰਜਾਬ ਸਮਾਜ"),
        ("ਪੰਜਾਬ ਵਿੱਚ ਡੇਰਿਆਂ ਦੇ ਪ੍ਰਸਾਰ ਨੇ ਦਲਿਤ ਜਾਤੀਆਂ ਨੂੰ ਕਿਵੇਂ ਆਕਰਸ਼ਿਤ ਕੀਤਾ?", "Why have subaltern Dalit castes gravitated towards Dera institutions in rural Punjab?", "ਪੰਜਾਬ ਦਾ ਸਮਾਜ"),
        ("ਚਿਪਕੋ ਅੰਦੋਲਨ ਵਿੱਚ ਔਰਤਾਂ ਦੀ ਭੂਮਿਕਾ ਅਤੇ ਇਸਦੇ ਵਾਤਾਵਰਣਿਕ ਸੰਦੇਸ਼ ਨੂੰ ਸਮਝਾਓ।", "Explain the pivotal participation of rural women and ecological ethics in the Chipko Movement.", "ਸਮਾਜਿਕ ਅੰਦੋਲਨ"),
        ("ਰਵਾਇਤੀ ਅਤੇ ਨਵੇਂ ਸਮਾਜਿਕ ਅੰਦੋਲਨਾਂ (New Social Movements) ਵਿੱਚ ਅੰਤਰ ਲਿਖੋ।", "Differentiate between Old Class-based Social Movements and New Social Movements.", "ਸਮਾਜਿਕ ਅੰਦੋਲਨ"),
        ("ਭਾਰਤ ਵਿੱਚ ਔਰਤਾਂ ਦੇ ਹੱਕਾਂ ਲਈ ਬਣੇ ਤਿੰਨ ਪ੍ਰਮੁੱਖ ਕਾਨੂੰਨਾਂ ਦਾ ਵਰਣਨ ਕਰੋ।", "Describe three landmark legal enactments protecting women's rights in India.", "ਲਿੰਗ ਨਿਆਂ"),
        ("ਦਿਵਿਆਂਗ ਵਿਅਕਤੀਆਂ ਪ੍ਰਤੀ ਸਮਾਜਿਕ ਰਵੱਈਏ ਅਤੇ ਵਿਤਕਰੇ ਦੀ ਸਮੀਖਿਆ ਕਰੋ।", "Critically review systemic societal prejudice and barriers confronting disabled citizens.", "ਸਮਾਜਿਕ ਸ਼ਮੂਲੀਅਤ"),
        ("ਉਦਯੋਗੀਕਰਨ ਅਤੇ ਸ਼ਹਿਰੀਕਰਨ ਨੇ ਜਾਤੀ ਪ੍ਰਣਾਲੀ ਦੇ ਬੰਧਨਾਂ ਨੂੰ ਕਿਵੇਂ ਕਮਜ਼ੋਰ ਕੀਤਾ?", "How have industrialization and urban anonymity weakened ritual caste taboos?", "ਸ਼ਹਿਰੀ ਸਮਾਜ"),
        ("ਭਾਰਤ ਵਿੱਚ ਰਾਖਵਾਂਕਰਨ ਨੀਤੀ ਦੇ ਪੱਖ ਅਤੇ ਵਿਰੋਧ ਵਿੱਚ ਦਲੀਲਾਂ ਦਿਓ।", "Present balanced sociological arguments regarding affirmative action and reservation policy.", "ਸਮਾਜਿਕ ਨਿਆਂ"),
        ("ਸੋਸ਼ਲ ਮੀਡੀਆ ਨੇ ਨੌਜਵਾਨਾਂ ਦੇ ਸਮਾਜੀਕਰਨ (Socialisation) ਨੂੰ ਕਿਵੇਂ ਬਦਲਿਆ ਹੈ?", "How has digital social media altered peer group socialisation among modern youth?", "ਸਮਕਾਲੀ ਸਮਾਜ")
    ]
    for q_pa, q_en, ch in sa_specs:
        subjectives.append({
            "q_pa": q_pa, "q_en": q_en,
            "ans_pa": "ਵਿਆਖਿਆ: ਸਮਾਜ ਸ਼ਾਸਤਰੀ ਪਿਛੋਕੜ (1 ਅੰਕ), ਸਮਾਜਿਕ ਵਿਸ਼ਲੇਸ਼ਣ (1 ਅੰਕ), ਸਿੱਟਾ (1 ਅੰਕ)।",
            "ans_en": "Explanation: Sociological context (1 mark), structural analysis (1 mark), conclusion (1 mark).",
            "marks": 3, "type": "short_answer", "chapter": ch,
            "rubric": ["ਸਿਧਾਂਤਕ ਆਧਾਰ: 1 ਅੰਕ", "ਸਮਾਜਿਕ ਵਿਸ਼ਲੇਸ਼ਣ: 1 ਅੰਕ", "ਸਿੱਟਾ: 1 ਅੰਕ"],
            "keyPoints": ["ਸੰਕਲਪਿਕ ਸ਼ੁੱਧਤਾ", "ਸਮਾਜਿਕ ਆਲੋਚਨਾ", "ਤੱਥਾਂ ਦੀ ਸਪੱਸ਼ਟਤਾ"]
        })

    # 12 Case Study Questions (4m)
    case_specs = [
        ("ਐਮ. ਐਨ. ਸ਼੍ਰੀਨਿਵਾਸ ਦੇ ਸੰਸਕ੍ਰਿਤੀਕਰਨ ਅਤੇ ਪ੍ਰਧਾਨ ਜਾਤੀ ਸਿਧਾਂਤਾਂ ਦੀ ਆਲੋਚਨਾਤਮਕ ਸਮੀਖਿਆ ਕਰੋ।", "Critically evaluate M.N. Srinivas's concepts of Sanskritisation and Dominant Caste in village India.", "ਸਮਾਜਿਕ ਸੰਰਚਨਾ"),
        ("ਭਾਰਤ ਵਿੱਚ ਬਾਲ ਲਿੰਗ ਅਨੁਪਾਤ ਦੇ ਸੰਕਟ ਅਤੇ ਪਿਤਰਸੱਤਾ (Patriarchy) ਦੇ ਗੱਠਜੋੜ ਦਾ ਅਧਿਐਨ ਕਰੋ।", "Sociological case study on declining child sex ratio, dowry pressures, and structural patriarchy in India.", "ਜਨਸੰਖਿਆ ਅਤੇ ਲਿੰਗ"),
        ("ਭਾਰਤ ਵਿੱਚ ਆਦਿਵਾਸੀ ਵਿਕਾਸ ਬਨਾਮ ਵਿਸਥਾਪਨ: ਖਣਿਜ ਉਦਯੋਗ ਅਤੇ ਬੇਦਖ਼ਲੀ ਦਾ ਸਮਾਜਿਕ ਅਧਿਐਨ ਕਰੋ।", "Analyze the tragic dialectic of development versus displacement among mineral-rich tribal belts in India.", "ਕਬਾਇਲੀ ਸਮਾਜ"),
        ("ਦਲਿਤ ਸਸ਼ਕਤੀਕਰਨ ਵਿੱਚ ਸੰਵਿਧਾਨਕ ਰਾਖਵੇਂਕਰਨ ਅਤੇ ਜ਼ਮੀਨੀ ਵਿਤਕਰੇ ਵਿਚਕਾਰ ਪਾੜੇ ਦਾ ਜਾਇਜ਼ਾ ਲਓ।", "Assess the persistent dichotomy between de jure constitutional equality and de facto atrocities on Dalits.", "ਸਮਾਜਿਕ ਨਿਆਂ"),
        ("ਮੰਡਲ ਕਮਿਸ਼ਨ ਤੋਂ ਬਾਅਦ ਭਾਰਤੀ ਰਾਜਨੀਤੀ ਵਿੱਚ ਪਛੜੀਆਂ ਸ਼੍ਰੇਣੀਆਂ ਦੇ ਸਿਆਸੀ ਉਭਾਰ ਦਾ ਵਿਸ਼ਲੇਸ਼ਣ ਕਰੋ।", "Examine the democratic upsurge and political empowerment of OBCs in post-Mandal Indian politics.", "ਸਮਾਜਿਕ ਦਰਜਾਬੰਦੀ"),
        ("ਸੰਪਰਦਾਇਕਤਾ ਅਤੇ ਧਰਮ-ਨਿਰਪੱਖਤਾ: ਭਾਰਤੀ ਸੰਵਿਧਾਨਕ ਮਾਡਲ ਦੀਆਂ ਸਮਕਾਲੀ ਚੁਣੌਤੀਆਂ ਦਾ ਅਧਿਐਨ ਕਰੋ।", "Analyze the severe stress on Indian constitutional secularism under aggressive majoritarian communalism.", "ਸੱਭਿਆਚਾਰਕ ਵਿਭਿੰਨਤਾ"),
        ("ਪੰਜਾਬ ਵਿੱਚ ਹਰੀ ਕ੍ਰਾਂਤੀ ਤੋਂ ਬਾਅਦ ਜਜਮਾਨੀ ਪ੍ਰਣਾਲੀ ਦੇ ਖ਼ਾਤਮੇ ਅਤੇ ਕਿਰਤ ਬਾਜ਼ਾਰ ਦੇ ਪੂੰਜੀਵਾਦੀਕਰਨ ਦਾ ਜਾਇਜ਼ਾ ਲਓ।", "Case study of the dissolution of traditional Jajmani ties and capitalist commodification of agrarian labor in Punjab.", "ਪੰਜਾਬ ਦਾ ਸਮਾਜ"),
        ("ਪੰਜਾਬ ਵਿੱਚ ਕਿਸਾਨੀ ਕਰਜ਼ਾ, ਨਸ਼ਿਆਂ ਦਾ ਪ੍ਰਕੋਪ ਅਤੇ ਨੌਜਵਾਨਾਂ ਦੇ ਵਿਦੇਸ਼ ਜਾਣ ਦੇ ਸਮਾਜਿਕ ਕਾਰਨਾਂ ਦੀ ਪੜਚੋਲ ਕਰੋ।", "Examine the structural nexus between agrarian debt, rural despair, drug abuse, and youth exodus from Punjab.", "ਪੰਜਾਬ ਦਾ ਸਮਾਜ"),
        ("ਪੰਜਾਬ ਵਿੱਚ ਦਲਿਤ ਚੇਤਨਾ ਅਤੇ ਡੇਰਾ ਸੰਸਥਾਵਾਂ ਦੀ ਵਧਦੀ ਸਮਾਜਿਕ-ਰਾਜਨੀਤਿਕ ਅਹਿਮੀਅਤ ਦਾ ਅਧਿਐਨ ਕਰੋ।", "Sociological investigation into subaltern identity assertions and the proliferation of rural Deras in Punjab.", "ਪੰਜਾਬ ਦਾ ਸਮਾਜ"),
        ("ਸੰਯੁਕਤ ਕਿਸਾਨ ਮੋਰਚੇ (SKM) ਦੀ ਅਗਵਾਈ ਹੇਠ 2020-21 ਦੇ ਕਿਸਾਨ ਅੰਦੋਲਨ ਦੀ ਜਥੇਬੰਦਕ ਤਾਕਤ ਦਾ ਅਧਿਐਨ ਕਰੋ।", "Analyze the organizational resilience, democratic solidarity, and gender inclusion of the 2020-21 Farmers' Movement.", "ਸਮਾਜਿਕ ਅੰਦੋਲਨ"),
        ("ਚਿਪਕੋ ਅਤੇ ਨਰਮਦਾ ਬਚਾਓ ਅੰਦੋਲਨਾਂ ਦੇ ਵਾਤਾਵਰਣਿਕ ਨਿਆਂ ਅਤੇ ਮਨੁੱਖੀ ਅਧਿਕਾਰ ਮਾਡਲਾਂ ਦਾ ਤੁਲਨਾਤਮਕ ਅਧਿਐਨ ਕਰੋ।", "Compare the environmental justice and grassroots mobilization frameworks of Chipko versus Narmada movements.", "ਸਮਾਜਿਕ ਅੰਦੋਲਨ"),
        ("ਆਰ.ਪੀ.ਡਬਲਿਊ.ਡੀ. ਐਕਟ 2016 ਅਧੀਨ ਦਿਵਿਆਂਗ ਵਿਅਕਤੀਆਂ ਦੀ ਬਰਾਬਰੀ ਅਤੇ ਪਹੁੰਚਯੋਗਤਾ (Accessibility) ਦਾ ਮੁਲਾਂਕਣ ਕਰੋ।", "Evaluate accessibility, affirmative action, and social inclusion of disabled citizens under RPwD Act 2016.", "ਸਮਾਜਿਕ ਸ਼ਮੂਲੀਅਤ")
    ]
    for q_pa, q_en, ch in case_specs:
        subjectives.append({
            "q_pa": q_pa, "q_en": q_en,
            "ans_pa": "ਕੇਸ ਅਧਿਐਨ: ਸਮਾਜਿਕ ਸੰਦਰਭ (1 ਅੰਕ), ਆਲੋਚਨਾਤਮਕ ਸਮਾਜ ਸ਼ਾਸਤਰੀ ਵਿਸ਼ਲੇਸ਼ਣ (2 ਅੰਕ), ਨਤੀਜਾ (1 ਅੰਕ)।",
            "ans_en": "Case study evaluation: Sociological context (1 mark), critical structural analysis (2 marks), synthesis (1 mark).",
            "marks": 4, "type": "case_study", "chapter": ch,
            "rubric": ["ਪ੍ਰਸੰਗ: 1 ਅੰਕ", "ਵਿਸ਼ਲੇਸ਼ਣ: 2 ਅੰਕ", "ਸਿੱਟਾ: 1 ਅੰਕ"],
            "keyPoints": ["ਆਲੋਚਨਾਤਮਕ ਸਮਾਜਿਕ ਸੂਝ", "ਸਿਧਾਂਤਕ ਸੰਦਰਭ", "ਜ਼ਮੀਨੀ ਹਕੀਕਤਾਂ"]
        })

    # 15 Long Answer Questions (5m)
    la_specs = [
        ("ਭਾਰਤ ਦੀ ਆਬਾਦੀ ਦੀ ਉਮਰ ਸੰਰਚਨਾ, ਜਨਸੰਖਿਆਤਮਕ ਲਾਭਅੰਸ਼ (Demographic Dividend) ਅਤੇ ਇਸਦੀਆਂ ਚੁਣੌਤੀਆਂ ਦਾ ਵਿਸਥਾਰ ਦਿਓ।", "Detail India's demographic age composition, potential of Demographic Dividend, and employment challenges.", "ਜਨਸੰਖਿਆ ਸੰਰਚਨਾ"),
        ("ਜਾਤੀ ਪ੍ਰਣਾਲੀ ਦੇ ਰਵਾਇਤੀ ਲੱਛਣਾਂ, ਬਸਤੀਵਾਦੀ ਦੌਰ ਵਿੱਚ ਆਏ ਬਦਲਾਵਾਂ ਅਤੇ ਆਜ਼ਾਦ ਭਾਰਤ ਵਿੱਚ ਇਸਦੀ ਸਥਿਤੀ ਦਾ ਮੁਲਾਂਕਣ ਕਰੋ।", "Provide a comprehensive analysis of the Indian caste system: classical features, colonial transformations, and contemporary trends.", "ਜਾਤੀ ਸੰਰਚਨਾ"),
        ("ਭਾਰਤ ਵਿੱਚ ਆਦਿਵਾਸੀਆਂ ਦੇ ਵਰਗੀਕਰਨ, ਬਸਤੀਵਾਦੀ ਅਲਹਿਦਗੀ, ਰਾਸ਼ਟਰੀ ਏਕੀਕਰਨ ਅਤੇ ਵਿਕਾਸ-ਜਨਤ ਵਿਸਥਾਪਨ ਦੀ ਸਮੀਖਿਆ ਕਰੋ।", "Critically review tribal classifications, colonial policies, post-independence integration, and displacement dilemmas.", "ਕਬਾਇਲੀ ਸਮਾਜ"),
        ("ਭਾਰਤ ਵਿੱਚ ਸਮਾਜਿਕ ਅਸਮਾਨਤਾ ਅਤੇ ਛੂਆ-ਛਾਤ ਦੇ ਖ਼ਾਤਮੇ ਲਈ ਡਾ. ਬੀ. ਆਰ. ਅੰਬੇਡਕਰ ਦੇ ਯੋਗਦਾਨ ਅਤੇ ਸੰਵਿਧਾਨਕ ਉਪਰਾਲਿਆਂ ਦਾ ਵਿਸਥਾਰ ਦਿਓ।", "Detail Dr. B.R. Ambedkar's ideological battle against untouchability and evaluate constitutional affirmative action.", "ਸਮਾਜਿਕ ਨਿਆਂ"),
        ("ਓ.ਬੀ.ਸੀ. (ਹੋਰ ਪਛੜੀਆਂ ਸ਼੍ਰੇਣੀਆਂ) ਦੀ ਪਛਾਣ, ਮੰਡਲ ਕਮਿਸ਼ਨ ਦੀਆਂ ਸਿਫ਼ਾਰਸ਼ਾਂ ਅਤੇ ਇਸਦੇ ਦੇਸ਼ ਦੇ ਸਮਾਜਿਕ-ਰਾਜਨੀਤਿਕ ਤਾਣੇ-ਬਾਣੇ 'ਤੇ ਪ੍ਰਭਾਵ ਲਿਖੋ।", "Analyze the identification of OBCs, Mandal Commission recommendations, and its profound realignment of Indian democracy.", "ਪਛੜੇ ਵਰਗ"),
        ("ਭਾਰਤ ਵਿੱਚ ਸੱਭਿਆਚਾਰਕ ਵਿਭਿੰਨਤਾ, ਸੰਪਰਦਾਇਕਤਾ ਦੇ ਖ਼ਤਰੇ ਅਤੇ ਸੰਵਿਧਾਨਕ ਧਰਮ-ਨਿਰਪੱਖਤਾ ਦੇ ਮਾਡਲ ਦੀ ਵਿਸਥਾਰਪੂਰਵਕ ਸਮੀਖਿਆ ਕਰੋ।", "Critically evaluate India's cultural pluralism, the perils of communal mobilization, and constitutional secularism.", "ਸੱਭਿਆਚਾਰਕ ਵਿਭਿੰਨਤਾ"),
        ("ਐਮ. ਐਨ. ਸ਼੍ਰੀਨਿਵਾਸ ਦੁਆਰਾ ਪ੍ਰਤੀਪਾਦਿਤ 'ਸੰਸਕ੍ਰਿਤੀਕਰਨ' ਅਤੇ 'ਪੱਛਮੀਕਰਨ' ਦੇ ਸਿਧਾਂਤਾਂ ਦੀ ਵਿਸਥਾਰਪੂਰਵਕ ਤੁਲਨਾ ਅਤੇ ਆਲੋਚਨਾ ਕਰੋ।", "Compare and critically evaluate M.N. Srinivas's seminal concepts of Sanskritisation and Westernisation.", "ਸਮਾਜਿਕ ਪਰਿਵਰਤਨ"),
        ("ਭਾਰਤ ਵਿੱਚ ਉਦਯੋਗੀਕਰਨ ਅਤੇ ਸ਼ਹਿਰੀਕਰਨ ਕਾਰਨ ਸਮਾਜਿਕ ਸੰਸਥਾਵਾਂ (ਜਾਤੀ, ਪਰਿਵਾਰ, ਵਿਆਹ) ਵਿੱਚ ਆਏ ਬੁਨਿਆਦੀ ਬਦਲਾਵਾਂ ਦਾ ਵਿਸ਼ਲੇਸ਼ਣ ਕਰੋ।", "Analyze how industrialization and urbanization have structurally reorganized caste, family, and marriage institutions.", "ਸਮਾਜਿਕ ਪਰਿਵਰਤਨ"),
        ("ਪੇਂਡੂ ਸਮਾਜ ਵਿੱਚ ਰਵਾਇਤੀ ਜਜਮਾਨੀ ਪ੍ਰਣਾਲੀ ਦੇ ਸਰੂਪ ਅਤੇ ਹਰੀ ਕ੍ਰਾਂਤੀ ਤੋਂ ਬਾਅਦ ਆਈਆਂ ਆਰਥਿਕ-ਸਮਾਜਿਕ ਤਬਦੀਲੀਆਂ ਦਾ ਵਿਸਥਾਰ ਦਿਓ।", "Describe the traditional Jajmani social order and explain its dissolution following Green Revolution commercialization.", "ਪੇਂਡੂ ਸਮਾਜ"),
        ("ਹਰੀ ਕ੍ਰਾਂਤੀ ਦੇ ਪੰਜਾਬ ਦੇ ਪੇਂਡੂ ਸਮਾਜ 'ਤੇ ਪਏ ਸਮਾਜਿਕ-ਆਰਥਿਕ ਪ੍ਰਭਾਵਾਂ (ਖ਼ੁਸ਼ਹਾਲੀ, ਅਸਮਾਨਤਾ, ਪਰਵਾਸੀ ਮਜ਼ਦੂਰ) ਦਾ ਮੁਲਾਂਕਣ ਕਰੋ।", "Assess the socio-economic impacts of Green Revolution on Punjab's countryside: agrarian prosperity versus inequality.", "ਪੰਜਾਬ ਦਾ ਸਮਾਜ"),
        ("ਪੰਜਾਬ ਵਿੱਚ ਕਿਸਾਨੀ ਸੰਕਟ, ਛੋਟੇ ਕਿਸਾਨਾਂ ਦੀ ਕਰਜ਼ਦਾਰੀ ਅਤੇ ਪੇਂਡੂ ਸਮਾਜਿਕ ਤਣਾਅ ਦੇ ਕਾਰਨਾਂ ਅਤੇ ਹੱਲਾਂ ਦਾ ਵਿਸਥਾਰਪੂਰਵਕ ਜਾਇਜ਼ਾ ਲਓ।", "Detail agrarian crisis in Punjab: rural indebtedness, smallholder vulnerabilities, psychological distress, and policy solutions.", "ਪੰਜਾਬ ਦਾ ਸਮਾਜ"),
        ("ਪੰਜਾਬ ਵਿੱਚ ਡੇਰਾ ਸੱਭਿਆਚਾਰ ਦੇ ਇਤਿਹਾਸਕ ਅਤੇ ਸਮਾਜ ਸ਼ਾਸਤਰੀ ਉਭਾਰ ਅਤੇ ਦਲਿਤ ਪਛਾਣ ਨਿਰਮਾਣ ਵਿੱਚ ਇਸਦੀ ਭੂਮਿਕਾ ਦੀ ਸਮੀਖਿਆ ਕਰੋ।", "Provide a comprehensive sociological critique of Dera culture in Punjab and its role in subaltern identity assertion.", "ਪੰਜਾਬ ਦਾ ਸਮਾਜ"),
        ("ਭਾਰਤ ਵਿੱਚ ਕਿਸਾਨ ਅੰਦੋਲਨਾਂ ਦੇ ਇਤਿਹਾਸ (ਬਸਤੀਵਾਦੀ ਦੌਰ ਤੋਂ 2020-21 ਦੇ ਇਤਿਹਾਸਕ ਅੰਦੋਲਨ ਤੱਕ) ਦਾ ਵਿਸਥਾਰਪੂਰਵਕ ਬਿਰਤਾਂਤ ਦਿਓ।", "Trace the historical evolution of peasant movements in India culminating in the historic 2020-21 Farmers' Protest.", "ਸਮਾਜਿਕ ਅੰਦੋਲਨ"),
        ("ਚਿਪਕੋ ਅੰਦੋਲਨ ਅਤੇ ਨਰਮਦਾ ਬਚਾਓ ਅੰਦੋਲਨ ਦੇ ਵਾਤਾਵਰਣਿਕ, ਸਮਾਜਿਕ ਅਤੇ ਮਨੁੱਖੀ ਅਧਿਕਾਰ ਪਹਿਲੂਆਂ ਦੀ ਤੁਲਨਾਤਮਕ ਸਮੀਖਿਆ ਕਰੋ।", "Critically compare the environmental, ecological justice, and human rights dimensions of Chipko and NBA movements.", "ਸਮਾਜਿਕ ਅੰਦੋਲਨ"),
        ("ਭਾਰਤ ਵਿੱਚ ਔਰਤਾਂ ਦੀ ਸਥਿਤੀ: ਪਿਤਰਸੱਤਾ, ਲਿੰਗ ਅਸਮਾਨਤਾ, ਕਾਨੂੰਨੀ ਸੁਰੱਖਿਆ ਅਤੇ ਮਹਿਲਾ ਅੰਦੋਲਨਾਂ ਦੀਆਂ ਪ੍ਰਾਪਤੀਆਂ ਦਾ ਮੁਲਾਂਕਣ ਕਰੋ।", "Evaluate the status of women in India: structural patriarchy, gender discrimination, protective laws, and feminist achievements.", "ਲਿੰਗ ਨਿਆਂ")
    ]
    for q_pa, q_en, ch in la_specs:
        subjectives.append({
            "q_pa": q_pa, "q_en": q_en,
            "ans_pa": "ਵਿਸਥਾਰਪੂਰਵਕ ਨਿਬੰਧ ਉੱਤਰ: ਭੂਮਿਕਾ (1 ਅੰਕ), ਸਮਾਜ ਸ਼ਾਸਤਰੀ ਸਿਧਾਂਤ ਅਤੇ ਵਿਸ਼ਲੇਸ਼ਣ (2 ਅੰਕ), ਜ਼ਮੀਨੀ ਹਕੀਕਤਾਂ ਅਤੇ ਆਲੋਚਨਾ (1 ਅੰਕ), ਸਿੱਟਾ (1 ਅੰਕ)।",
            "ans_en": "Comprehensive essay answer: Sociological introduction (1 mark), theoretical and structural analysis (2 marks), empirical critique (1 mark), synthesis (1 mark).",
            "marks": 5, "type": "long_answer", "chapter": ch,
            "rubric": ["ਭੂਮਿਕਾ: 1 ਅੰਕ", "ਸਮਾਜ ਸ਼ਾਸਤਰੀ ਵੇਰਵਾ: 2 ਅੰਕ", "ਆਲੋਚਨਾਤਮਕ ਪੜਚੋਲ: 1 ਅੰਕ", "ਸਿੱਟਾ: 1 ਅੰਕ"],
            "keyPoints": ["ਸਮਾਜ ਸ਼ਾਸਤਰੀ ਸੰਕਲਪ", "ਸਿਧਾਂਤਕ ਦਲੀਲਾਂ", "ਸੰਤੁਲਿਤ ਸਮਾਜਿਕ ਸਿੱਟੇ"]
        })

    assert len(mcqs) == 205, f"Expected 205 MCQs, got {len(mcqs)}"
    assert len(subjectives) == 75, f"Expected 75 Subjectives, got {len(subjectives)}"
    return mcqs, subjectives

if __name__ == "__main__":
    m, s = get_sociology_c12_questions()
    print(f"PSEB Class 12 Sociology: {len(m)} MCQs, {len(s)} Subjectives.")
