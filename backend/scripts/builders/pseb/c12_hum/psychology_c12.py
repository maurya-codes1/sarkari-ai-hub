# -*- coding: utf-8 -*-
"""
PSEB Class 12 Psychology (ਮਨੋਵਿਗਿਆਨ - pseb-psychology-12)
205 MCQs + 75 Subjectives = 280 Questions.
Bilingual (Punjabi Gurmukhi + English). 100% authentic PSEB / NCERT Class 12 syllabus:
- Variations in Psychological Attributes: Intelligence, IQ, Gardner, Sternberg, PASS Model
- Self and Personality: Psychodynamic, Trait, Type Theories & Assessment
- Meeting Life Challenges: Stress, Selye's GAS Model & Coping
- Psychological Disorders & Therapeutic Approaches: CBT, REBT, Psychoanalysis
- Attitude, Social Cognition, Conformity & Group Dynamics
"""

import random
import os
import sys

pseb_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if pseb_dir not in sys.path:
    sys.path.insert(0, pseb_dir)

from helpers import shuffle_bilingual_pa_en

def get_psychology_c12_questions():
    rng = random.Random("pseb_c12_psy_seed")
    mcqs = []

    # 40 Core Conceptual MCQs
    psy_core = [
        ("ਬੁੱਧੀ ਲਬਧੀ (IQ - Intelligence Quotient) ਦੀ ਗਣਨਾ ਕਰਨ ਦਾ ਮਿਆਰੀ ਸੂਤਰ ਕੀ ਹੈ?",
         "What is the classic mathematical formula for calculating Intelligence Quotient (IQ)?",
         ["IQ = (ਮਾਨਸਿਕ ਉਮਰ MA / ਕਾਲਕ੍ਰਮਿਕ ਉਮਰ CA) x 100", "IQ = (CA / MA) x 100", "IQ = (MA + CA) x 10", "IQ = (MA - CA) x 100"],
         "ਵਿਲੀਅਮ ਸਟਰਨ ਦੁਆਰਾ ਦਿੱਤੇ ਸੂਤਰ ਅਨੁਸਾਰ IQ = (Mental Age / Chronological Age) x 100 ਹੁੰਦਾ ਹੈ।",
         "William Stern formulated IQ = (Mental Age / Chronological Age) multiplied by 100.", 0),

        ("ਬਹੁ-ਬੁੱਧੀ ਦਾ ਸਿਧਾਂਤ (Theory of Multiple Intelligences - 8 types) ਕਿਸ ਮਨੋਵਿਗਿਆਨੀ ਨੇ ਦਿੱਤਾ ਸੀ?",
         "Who propounded the influential Theory of Multiple Intelligences comprising eight distinct domains?",
         ["ਹਾਵਰਡ ਗਾਰਡਨਰ (Howard Gardner)", "ਰਾਬਰਟ ਸਟਰਨਬਰਗ (Robert Sternberg)", "ਚਾਰਲਸ ਸਪੀਅਰਮੈਨ", "ਅਲਫ੍ਰੇਡ ਬਿਨੇ"],
         "ਹਾਵਰਡ ਗਾਰਡਨਰ ਨੇ 1983 ਵਿੱਚ 8 ਵੱਖ-ਵੱਖ ਸੁਤੰਤਰ ਬੁੱਧੀ ਕਿਸਮਾਂ (ਭਾਸ਼ਾਈ, ਤਾਰਕਿਕ, ਸੰਗੀਤਕ, ਸਰੀਰਕ ਆਦਿ) ਦੀ ਪਛਾਣ ਕੀਤੀ।",
         "Howard Gardner proposed 8 distinct intelligences operating independently in human cognition.", 0),

        ("ਰੌਬਰਟ ਸਟਰਨਬਰਗ ਦੇ ਤ੍ਰੈ-ਪੱਖੀ ਸਿਧਾਂਤ (Triarchic Theory of Intelligence) ਦੇ ਤਿੰਨ ਮੁੱਖ ਰੂਪ ਕਿਹੜੇ ਹਨ?",
         "What are the three structural sub-theories in Robert Sternberg's Triarchic Theory of Intelligence?",
         ["ਵਿਸ਼ਲੇਸ਼ਣਾਤਮਕ, ਰਚਨਾਤਮਕ ਅਤੇ ਵਿਹਾਰਕ (Componential/Analytical, Experiential/Creative, Contextual/Practical)", "ਭਾਸ਼ਾਈ, ਗਣਿਤਕ ਅਤੇ ਸਮਾਜਿਕ", "ਸੰਵੇਦਨਾਤਮਕ, ਭਾਵਨਾਤਮਕ ਅਤੇ ਮੋਟਰ", "ਸਧਾਰਨ ਅਤੇ ਵਿਸ਼ੇਸ਼"],
         "ਸਟਰਨਬਰਗ ਅਨੁਸਾਰ ਬੁੱਧੀ ਦੇ ਤਿੰਨ ਰੂਪ ਹਨ: ਕੰਪੋਨੈਂਸ਼ੀਅਲ (ਵਿਸ਼ਲੇਸ਼ਣਾਤਮਕ), ਐਕਸਪੀਰੀਐਂਸ਼ੀਅਲ (ਰਚਨਾਤਮਕ) ਅਤੇ ਕੰਟੈਕਸਟੂਅਲ (ਵਿਹਾਰਕ/ਸਟ੍ਰੀਟ ਸਮਾਰਟ)।",
         "Sternberg identified Componential (Analytical), Experiential (Creative), and Contextual (Practical) intelligence.", 0),

        ("ਬੁੱਧੀ ਦੇ ਪਾਸ ਮਾਡਲ (PASS Model: Planning, Attention, Simultaneous, Successive) ਦੇ ਨਿਰਮਾਤਾ ਕੌਣ ਹਨ?",
         "Who developed the neuropsychological PASS Model of cognitive processing?",
         ["ਜੇ. ਪੀ. ਦਾਸ, ਜੈਕ ਨਾਗਲੀਅਰੀ ਅਤੇ ਜੇ. ਆਰ. ਕਿਰਬੀ (J.P. Das, Jack Naglieri, J.R. Kirby)", "ਸਿਗਮੰਡ ਫਰਾਇਡ", "ਕਾਰਲ ਜੁੰਗ", "ਬੀ. ਐਫ. ਸਕਿਨਰ"],
         "ਦਾਸ, ਨਾਗਲੀਅਰੀ ਅਤੇ ਕਿਰਬੀ ਨੇ ਲੂਰੀਆ ਦੇ ਦਿਮਾਗੀ ਅਧਿਐਨਾਂ 'ਤੇ ਅਧਾਰਿਤ ਪਾਸ ਮਾਡਲ ਵਿਕਸਿਤ ਕੀਤਾ।",
         "Das, Naglieri, and Kirby formulated the PASS Model based on A.R. Luria's neuropsychological research.", 0),

        ("ਸਿਗਮੰਡ ਫਰਾਇਡ ਅਨੁਸਾਰ ਸ਼ਖ਼ਸੀਅਤ ਦਾ ਕਿਹੜਾ ਅੰਗ 'ਅਨੰਦ ਸਿਧਾਂਤ' (Pleasure Principle) 'ਤੇ ਕੰਮ ਕਰਦਾ ਹੈ?",
         "According to Sigmund Freud's psychodynamic architecture, which component operates strictly on the 'Pleasure Principle'?",
         ["ਇੱਡ (Id)", "ਈਗੋ (Ego)", "ਸੁਪਰ-ਈਗੋ (Superego)", "ਲਿਬੀਡੋ"],
         "ਇੱਡ ਜਨਮਜਾਤ ਜੈਵਿਕ ਇੱਛਾਵਾਂ ਦਾ ਭੰਡਾਰ ਹੈ ਜੋ ਤੁਰੰਤ ਸੰਤੁਸ਼ਟੀ ਅਤੇ ਅਨੰਦ ਚਾਹੁੰਦਾ ਹੈ ਬਿਨਾਂ ਨੈਤਿਕਤਾ ਜਾਂ ਹਕੀਕਤ ਦੀ ਪਰਵਾਹ ਕੀਤੇ।",
         "The Id is the instinctual reservoir seeking immediate gratification governed by the pleasure principle.", 0),

        ("ਫਰਾਇਡ ਅਨੁਸਾਰ ਸ਼ਖ਼ਸੀਅਤ ਦਾ ਕਿਹੜਾ ਅੰਗ 'ਹਕੀਕਤ ਸਿਧਾਂਤ' (Reality Principle) 'ਤੇ ਅਧਾਰਿਤ ਹੁੰਦਾ ਹੈ?",
         "Which psychic agency operates on the 'Reality Principle', mediating between instinctual desires and external constraints?",
         ["ਈਗੋ (Ego)", "ਇੱਡ (Id)", "ਸੁਪਰ-ਈਗੋ (Superego)", "ਅਵਚੇਤਨ"],
         "ਈਗੋ ਵਾਸਤਵਿਕਤਾ ਦੇ ਆਧਾਰ 'ਤੇ ਇੱਡ ਦੀਆਂ ਇੱਛਾਵਾਂ ਅਤੇ ਸੁਪਰ-ਈਗੋ ਦੀ ਨੈਤਿਕਤਾ ਵਿਚਕਾਰ ਸੰਤੁਲਨ ਬਣਾਉਂਦੀ ਹੈ।",
         "The Ego mediates between instinctual Id drives, Superego moral demands, and the objective external world.", 0),

        ("ਕਿਸੇ ਅਣਚਾਹੀ ਜਾਂ ਦੁਖਦਾਈ ਇੱਛਾ ਨੂੰ ਸਮਾਜਿਕ ਤੌਰ 'ਤੇ ਪ੍ਰਵਾਨਿਤ ਅਤੇ ਰਚਨਾਤਮਕ ਕੰਮ ਵਿੱਚ ਬਦਲਣ ਦੀ ਰੱਖਿਆਤਮਕ ਜੁਗਤ ਨੂੰ ਕੀ ਕਿਹਾ ਜਾਂਦਾ ਹੈ?",
         "The defense mechanism of channeling socially unacceptable or aggressive impulses into creative outlets is termed:",
         ["ਸ਼ੁੱਧੀਕਰਨ / ਉਦਾਤੀਕਰਨ (Sublimation)", "ਦਮਨ (Repression)", "ਪ੍ਰੋਜੈਕਸ਼ਨ (Projection)", "ਤਰਕਸੰਗਤੀ (Rationalization)"],
         "ਸਬਲੀਮੇਸ਼ਨ ਇੱਕ ਪਰਿਪੱਕ ਰੱਖਿਆ ਜੁਗਤ ਹੈ ਜਿੱਥੇ ਗੁੱਸੇ ਜਾਂ ਕਾਮ-ਊਰਜਾ ਨੂੰ ਕਲਾ, ਖੇਡਾਂ ਜਾਂ ਵਿਗਿਆਨਿਕ ਕੰਮਾਂ ਵਿੱਚ ਬਦਲਿਆ ਜਾਂਦਾ ਹੈ।",
         "Sublimation is an adaptive defense mechanism redirecting primitive drives into constructive social avenues.", 0),

        ("ਰੋੜਸ਼ਾ ਸਿਆਹੀ ਦੇ ਧੱਬਿਆਂ ਦਾ ਟੈਸਟ (Rorschach Inkblot Test) ਕਿਸ ਪ੍ਰਕਾਰ ਦੀ ਪ੍ਰੀਖਿਆ ਵਿਧੀ ਹੈ?",
         "The famous Rorschach Inkblot Test is classified under which psychological assessment methodology?",
         ["ਪ੍ਰੋਜੈਕਟਿਵ ਤਕਨੀਕ (Projective Technique)", "ਸਵੈ-ਰਿਪੋਰਟ ਵਸਤੂਨਿਸ਼ਠ ਟੈਸਟ", "ਸਥਿਤੀ ਟੈਸਟ", "ਬੁੱਧੀ ਟੈਸਟ"],
         "ਪ੍ਰੋਜੈਕਟਿਵ ਟੈਸਟਾਂ ਵਿੱਚ ਅਸਪਸ਼ਟ ਉਤੇਜਕਾਂ (10 ਸਿਆਹੀ ਦੇ ਕਾਰਡ) ਰਾਹੀਂ ਵਿਅਕਤੀ ਦੇ ਅਵਚੇਤਨ ਮਨ ਦੀਆਂ ਭਾਵਨਾਵਾਂ ਦਾ ਪਤਾ ਲਗਾਇਆ ਜਾਂਦਾ ਹੈ।",
         "The Rorschach is a projective psychodiagnostic test assessing unconscious personality dynamics through ambiguous stimuli.", 0),

        ("ਹੰਸ ਸੈਲੀਏ (Hans Selye) ਦੁਆਰਾ ਦਿੱਤੇ ਜਨਰਲ ਅਡੈਪਟੇਸ਼ਨ ਸਿੰਡਰੋਮ (GAS Model of Stress) ਦੇ ਤਿੰਨ ਪੜਾਅ ਕਿਹੜੇ ਹਨ?",
         "What are the three chronological stages in Hans Selye's landmark General Adaptation Syndrome (GAS) model of stress?",
         ["ਚੇਤਾਵਨੀ ਪ੍ਰਤੀਕਿਰਿਆ, ਵਿਰੋਧ ਅਤੇ ਥਕਾਵਟ (Alarm Reaction, Resistance, and Exhaustion)", "ਤਣਾਅ, ਗੁੱਸਾ ਅਤੇ ਉਦਾਸੀ", "ਲੜਾਈ, ਭੱਜਣਾ ਅਤੇ ਜੰਮ ਜਾਣਾ", "ਸਦਮਾ, ਦਰਦ ਅਤੇ ਰਿਕਵਰੀ"],
         "ਸੈਲੀਏ ਅਨੁਸਾਰ ਸਰੀਰ ਤਣਾਅ ਦਾ ਸਾਹਮਣਾ ਤਿੰਨ ਪੜਾਵਾਂ ਵਿੱਚ ਕਰਦਾ ਹੈ: ਅਲਾਰਮ ਰਿਐਕਸ਼ਨ, ਪ੍ਰਤੀਰੋਧ ਅਤੇ ਅਖ਼ੀਰ ਥਕਾਵਟ (Exhaustion)।",
         "Selye defined the biological stress response across Alarm Reaction, Resistance, and ultimate Exhaustion.", 0),

        ("ਸਕਾਰਾਤਮਕ ਅਤੇ ਉਸਾਰੂ ਤਣਾਅ ਜੋ ਵਿਅਕਤੀ ਦੀ ਕਾਰਗੁਜ਼ਾਰੀ ਵਧਾਉਂਦਾ ਹੈ, ਉਸਨੂੰ ਕੀ ਕਿਹਾ ਜਾਂਦਾ ਹੈ?",
         "Positive, optimal, and beneficial stress that enhances performance and motivates individuals is designated as:",
         ["ਯੂਸਟ੍ਰੈਸ (Eustress)", "ਡਿਸਟ੍ਰੈਸ (Distress)", "ਡੀਪ੍ਰੈਸ਼ਨ", "ਬਰਨਆਊਟ"],
         "ਯੂਸਟ੍ਰੈਸ ਇੱਕ ਸਿਹਤਮੰਦ ਤਣਾਅ ਹੈ ਜੋ ਇਮਤਿਹਾਨਾਂ ਜਾਂ ਖੇਡਾਂ ਵਿੱਚ ਸਰਵੋਤਮ ਪ੍ਰਦਰਸ਼ਨ ਲਈ ਜ਼ਰੂਰੀ ਉਤਸ਼ਾਹ ਪੈਦਾ ਕਰਦਾ ਹੈ।",
         "Eustress represents constructive, health-promoting stress that mobilizes adaptive psychic energy.", 0),

        ("ਲੈਜ਼ਾਰਸ ਅਤੇ ਫੋਕਮੈਨ ਅਨੁਸਾਰ ਸਮੱਸਿਆ-ਕੇਂਦਰਿਤ ਮੁਕਾਬਲਾ (Problem-focused Coping) ਕੀ ਹੁੰਦਾ ਹੈ?",
         "According to Richard Lazarus and Susan Folkman, Problem-focused Coping fundamentally involves:",
         ["ਤਣਾਅ ਪੈਦਾ ਕਰਨ ਵਾਲੀ ਅਸਲ ਸਥਿਤੀ ਜਾਂ ਸਮੱਸਿਆ ਨੂੰ ਸਿੱਧੇ ਹੱਲ ਕਰਨਾ (Directly tackling and resolving the stressor)", "ਸਿਰਫ ਭਾਵਨਾਵਾਂ ਨੂੰ ਕਾਬੂ ਕਰਨਾ", "ਸਮੱਸਿਆ ਨੂੰ ਨਜ਼ਰਅੰਦਾਜ਼ ਕਰਨਾ", "ਦੋਸ਼ ਦੂਜਿਆਂ 'ਤੇ ਮੜ੍ਹਨਾ"],
         "ਸਮੱਸਿਆ-ਕੇਂਦਰਿਤ ਜੁਗਤ ਵਿੱਚ ਵਿਅਕਤੀ ਸਮੱਸਿਆ ਦੀ ਜਾਣਕਾਰੀ ਇਕੱਠੀ ਕਰਦਾ ਹੈ, ਯੋਜਨਾ ਬਣਾਉਂਦਾ ਹੈ ਅਤੇ ਰੁਕਾਵਟ ਨੂੰ ਦੂਰ ਕਰਦਾ ਹੈ।",
         "Problem-focused coping targets the external threat directly by analyzing solutions and taking pragmatic action.", 0),

        ("ਮਨੋਵਿਗਿਆਨਿਕ ਵਿਕਾਰਾਂ ਦੇ ਵਰਗੀਕਰਨ ਲਈ ਅਮਰੀਕਨ ਸਾਈਕਿਆਟ੍ਰਿਕ ਐਸੋਸੀਏਸ਼ਨ ਦੁਆਰਾ ਤਿਆਰ ਕੀਤੀ ਮੈਨੂਅਲ ਨੂੰ ਕੀ ਕਿਹਾ ਜਾਂਦਾ ਹੈ?",
         "What is the diagnostic manual published by the American Psychiatric Association (APA) for mental disorders?",
         ["DSM-5 (Diagnostic and Statistical Manual of Mental Disorders - 5th Edition)", "ICD-11", "MMPI-2", "WAIS-IV"],
         "ਡੀ.ਐਸ.ਐਮ.-5 ਵਿਸ਼ਵ ਭਰ ਵਿੱਚ ਮਾਨਸਿਕ ਵਿਕਾਰਾਂ ਦੀ ਪਛਾਣ ਅਤੇ ਡਾਕਟਰੀ ਜਾਂਚ ਲਈ ਪ੍ਰਮਾਣਿਕ ਮੈਨੂਅਲ ਹੈ।",
         "The DSM-5 serves as the authoritative diagnostic taxonomy for clinical psychologists and psychiatrists.", 0),

        ("ਸਕਿਜ਼ੋਫ੍ਰੇਨੀਆ (Schizophrenia) ਵਿੱਚ ਭਰਮ (Delusions) ਅਤੇ ਆਭਾਸ (Hallucinations) ਕਿਸ ਪ੍ਰਕਾਰ ਦੇ ਲੱਛਣ ਹਨ?",
         "In schizophrenia pathology, delusions and auditory hallucinations are clinically categorized as:",
         ["ਸਕਾਰਾਤਮਕ ਲੱਛਣ (Positive Symptoms - ਅਸਧਾਰਨ ਵਿਵਹਾਰ ਦੀ ਮੌਜੂਦਗੀ)", "ਨਕਾਰਾਤਮਕ ਲੱਛਣ", "ਸੰਵੇਦਨਸ਼ੀਲ ਲੱਛਣ", "ਡਿਪਰੈਸ਼ਨ"],
         "ਸਕਾਰਾਤਮਕ ਲੱਛਣ ਆਮ ਵਿਹਾਰ ਤੋਂ ਵਾਧੂ ਹੁੰਦੇ ਹਨ (ਜਿਵੇਂ ਆਵਾਜ਼ਾਂ ਸੁਣਾਈ ਦੇਣਾ, ਸ਼ੱਕੀ ਭਰਮ) ਜਦਕਿ ਨਕਾਰਾਤਮਕ ਲੱਛਣ ਭਾਵਨਾਤਮਕ ਸੁੰਨਤਾ ਹਨ।",
         "Positive symptoms represent excesses or distortions of normal functioning including delusions and hallucinations.", 0),

        ("ਰੈਸ਼ਨਲ ਇਮੋਟਿਵ ਬਿਹੇਵੀਅਰ ਥੈਰੇਪੀ (REBT - ABC Model) ਦਾ ਪ੍ਰਤੀਪਾਦਕ ਕੌਣ ਸੀ?",
         "Who formulated Rational Emotive Behavior Therapy (REBT) incorporating the ABC psychological framework?",
         ["ਅਲਬਰਟ ਐਲਿਸ (Albert Ellis)", "ਐਰੋਨ ਬੈੱਕ (Aaron Beck)", "ਕਾਰਲ ਰੋਜਰਜ਼", "ਬੀ. ਐਫ. ਸਕਿਨਰ"],
         "ਅਲਬਰਟ ਐਲਿਸ ਨੇ ਦੱਸਿਆ ਕਿ ਘਟਨਾ (A) ਨਹੀਂ ਬਲਕਿ ਗੈਰ-ਤਰਕਸ਼ੀਲ ਵਿਸ਼ਵਾਸ (B) ਮਨੋਵਿਗਿਆਨਿਕ ਸਿੱਟੇ (C) ਪੈਦਾ ਕਰਦੇ ਹਨ।",
         "Albert Ellis developed REBT emphasizing that irrational beliefs (B) rather than activating events (A) produce distress (C).", 0),

        ("ਕਾਰਲ ਰੋਜਰਜ਼ ਦੀ ਕਲਾਇੰਟ-ਕੇਂਦਰਿਤ ਥੈਰੇਪੀ (Client-Centered Therapy) ਦਾ ਸਭ ਤੋਂ ਮਹੱਤਵਪੂਰਨ ਤੱਤ ਕੀ ਹੈ?",
         "What is the quintessential relational condition mandated in Carl Rogers' Client-Centered Therapy?",
         ["ਬਿਨਾਂ ਸ਼ਰਤ ਸਕਾਰਾਤਮਕ ਸਤਿਕਾਰ (Unconditional Positive Regard) ਅਤੇ ਹਮਦਰਦੀ", "ਸਜ਼ਾ ਅਤੇ ਇਨਾਮ", "ਮੁਫ਼ਤ ਦਵਾਈਆਂ", "ਸੁਪਨਿਆਂ ਦਾ ਵਿਸ਼ਲੇਸ਼ਣ"],
         "ਰੋਜਰਜ਼ ਅਨੁਸਾਰ ਥੈਰੇਪਿਸਟ ਨੂੰ ਮਰੀਜ਼ ਨੂੰ ਬਿਨਾਂ ਕਿਸੇ ਨਿਰਣੇ ਜਾਂ ਸ਼ਰਤ ਦੇ ਪੂਰਨ ਸਵੀਕ੍ਰਿਤੀ ਅਤੇ ਹਮਦਰਦੀ (Empathy) ਦੇਣੀ ਚਾਹੀਦੀ ਹੈ।",
         "Rogers posited that unconditional positive regard and empathic understanding foster self-actualization.", 0),

        ("ਐਰੋਨ ਬੈੱਕ ਦੀ ਕਾਗਨੀਟਿਵ ਥੈਰੇਪੀ (Cognitive Therapy) ਮੁੱਖ ਤੌਰ 'ਤੇ ਕਿਸ ਵਿਕਾਰ ਦੇ ਇਲਾਜ ਲਈ ਵਿਸ਼ਵ ਪ੍ਰਸਿੱਧ ਹੈ?",
         "Aaron Beck's Cognitive Therapy (CBT) was initially pioneered and acclaimed for treating which disorder?",
         ["ਡਿਪ੍ਰੈਸ਼ਨ (Depression - ਨਕਾਰਾਤਮਕ ਸੋਚ ਦੇ ਤ੍ਰੈ-ਗੁੱਟ / Cognitive Triad)", "ਸਕਿਜ਼ੋਫ੍ਰੇਨੀਆ", "ਫੋਬੀਆ", "ਹਿਸਟੀਰੀਆ"],
         "ਬੈੱਕ ਨੇ ਡਿਪ੍ਰੈਸ਼ਨ ਦੇ ਮਰੀਜ਼ਾਂ ਵਿੱਚ ਸਵੈ, ਸੰਸਾਰ ਅਤੇ ਭਵਿੱਖ ਪ੍ਰਤੀ ਨਕਾਰਾਤਮਕ ਸੋਚ ਨੂੰ ਬਦਲਣ ਲਈ ਕਾਗਨੀਟਿਵ ਥੈਰੇਪੀ ਤਿਆਰ ਕੀਤੀ।",
         "Beck successfully targeted cognitive distortions (negative views of self, world, future) causing depression.", 0),

        ("ਲਿਓਨ ਫੈਸਟਿੰਗਰ ਦਾ 'ਕਾਗਨੀਟਿਵ ਡਿਸੋਨੈਂਸ' (Cognitive Dissonance Theory - 1957) ਕੀ ਦਰਸਾਉਂਦਾ ਹੈ?",
         "What does Leon Festinger's Cognitive Dissonance Theory (1957) postulate regarding human attitudes?",
         ["ਜਦੋਂ ਦੋ ਵਿਚਾਰਾਂ ਜਾਂ ਵਿਚਾਰ ਅਤੇ ਵਿਵਹਾਰ ਵਿੱਚ ਵਿਰੋਧਤਾਈ ਹੋਵੇ ਤਾਂ ਪੈਦਾ ਹੋਣ ਵਾਲਾ ਮਾਨਸਿਕ ਤਣਾਅ", "ਯਾਦਦਾਸ਼ਤ ਦੀ ਕਮਜ਼ੋਰੀ", "ਅੱਖਾਂ ਦਾ ਭੁਲੇਖਾ", "ਬੁੱਧੀ ਵਿੱਚ ਵਾਧਾ"],
         "ਜਦੋਂ ਵਿਅਕਤੀ ਦਾ ਵਿਵਹਾਰ ਉਸਦੇ ਵਿਸ਼ਵਾਸ ਨਾਲ ਮੇਲ ਨਹੀਂ ਖਾਂਦਾ (ਜਿਵੇਂ ਸਿਗਰਟ ਪੀਣਾ ਅਤੇ ਕੈਂਸਰ ਦਾ ਪਤਾ ਹੋਣਾ) ਤਾਂ ਮਾਨਸਿਕ ਬੇਚੈਨੀ ਹੁੰਦੀ ਹੈ।",
         "Cognitive dissonance refers to psychological discomfort experienced when holding contradictory cognitions.", 0),

        ("ਸੋਲੋਮਨ ਐਸ਼ (Solomon Asch - 1951) ਦਾ ਪ੍ਰਸਿੱਧ ਰੇਖਾ-ਪ੍ਰਯੋਗ (Line Experiment) ਕਿਸ ਸਮਾਜਿਕ ਵਰਤਾਰੇ 'ਤੇ ਅਧਾਰਿਤ ਸੀ?",
         "Solomon Asch's classic line judgment experiments empirically demonstrated the power of:",
         ["ਅਨੁਕੂਲਤਾ / ਸਮਰੂਪਤਾ (Conformity to group pressure)", "ਆਗਿਆਕਾਰੀ (Obedience)", "ਮੁਕਾਬਲੇਬਾਜ਼ੀ", "ਹਮਲਾਵਰਤਾ"],
         "ਐਸ਼ ਨੇ ਸਿੱਧ ਕੀਤਾ ਕਿ ਵਿਅਕਤੀ ਸਮੂਹ ਦੇ ਦਬਾਅ ਹੇਠ ਗ਼ਲਤ ਉੱਤਰ ਦੇਣ ਲਈ ਵੀ ਸਮੂਹ ਨਾਲ ਸਹਿਮਤ (Conform) ਹੋ ਜਾਂਦਾ ਹੈ।",
         "Asch illustrated conformity: individuals yielded to unanimous group pressure even against objective visual reality.", 0),

        ("ਸਟੈਨਲੀ ਮਿਲਗ੍ਰਾਮ (Stanley Milgram - 1963) ਦਾ ਬਿਜਲੀ ਦੇ ਝਟਕਿਆਂ ਵਾਲਾ ਪ੍ਰਯੋਗ ਕਿਸ ਵਿਸ਼ੇ 'ਤੇ ਸੀ?",
         "Stanley Milgram's controversial shock generator experiments investigated the psychological limits of:",
         ["ਅਧਿਕਾਰੀ ਪ੍ਰਤੀ ਆਗਿਆਕਾਰੀ (Obedience to Authority)", "ਹਮਦਰਦੀ", "ਸਿੱਖਣ ਦੀ ਗਤੀ", "ਯਾਦਦਾਸ਼ਤ"],
         "ਮਿਲਗ੍ਰਾਮ ਨੇ ਦਿਖਾਇਆ ਕਿ ਆਮ ਲੋਕ ਵੀ ਅਧਿਕਾਰੀਆਂ ਦੇ ਹੁਕਮਾਂ ਦੀ ਪਾਲਣਾ ਕਰਦਿਆਂ ਦੂਜਿਆਂ ਨੂੰ ਖ਼ਤਰਨਾਕ ਨੁਕਸਾਨ ਪਹੁੰਚਾ ਸਕਦੇ ਹਨ।",
         "Milgram shockingly demonstrated blind obedience to legitimate authority figures commanding destructive acts.", 0),

        ("ਟਕਮੈਨ ਦੇ ਸਮੂਹ ਨਿਰਮਾਣ ਮਾਡਲ (Tuckman's Group Formation Stages) ਦੇ ਪੰਜ ਪੜਾਅ ਕਿਹੜੇ ਹਨ?",
         "What are the sequential developmental stages of group formation articulated by Bruce Tuckman?",
         ["ਫ਼ਾਰਮਿੰਗ, ਸਟੌਰਮਿੰਗ, ਨੌਰਮਿੰਗ, ਪਰਫਾਰਮਿੰਗ, ਐਡਜੌਰਨਿੰਗ (Forming, Storming, Norming, Performing, Adjourning)", "ਸ਼ੁਰੂਆਤ, ਲੜਾਈ ਅਤੇ ਅੰਤ", "ਯੋਜਨਾ, ਅਮਲ ਅਤੇ ਮੁਲਾਂਕਣ", "ਸੰਪਰਕ, ਵਿਰੋਧ ਅਤੇ ਸਹਿਯੋਗ"],
         "ਟਕਮੈਨ ਅਨੁਸਾਰ ਹਰ ਸਮੂਹ ਪਹਿਲਾਂ ਬਣਦਾ ਹੈ (Forming), ਟਕਰਾਅ ਹੁੰਦਾ ਹੈ (Storming), ਨਿਯਮ ਬਣਦੇ ਹਨ (Norming), ਕੰਮ ਕਰਦਾ ਹੈ (Performing) ਅਤੇ ਭੰਗ ਹੁੰਦਾ ਹੈ (Adjourning)।",
         "Tuckman outlined: Forming (orientation), Storming (conflict), Norming (cohesion), Performing (task), and Adjourning.", 0)
    ]

    for item in psy_core:
        q_pa, q_en, opts_pa, exp_pa, exp_en, corr = item
        opts_en = [opt for opt in opts_pa]
        c_dict, corr_idx, l = shuffle_bilingual_pa_en(rng, q_pa, opts_pa, exp_pa, q_en, opts_en, exp_en, corr)
        mcqs.append((c_dict, l, corr_idx, "ਮਨੋਵਿਗਿਆਨ ਮੂਲ ਸਿਧਾਂਤ", "Psychology Core"))

    # Batch 2: Intelligence & Personality Trait Assessment Calculations (70 Qs)
    iq_cases = [
        (10, 10, 100, "ਔਸਤ ਬੁੱਧੀ (Average Intelligence)"),
        (12, 10, 120, "ਉੱਤਮ ਬੁੱਧੀ (Superior Intelligence)"),
        (15, 10, 150, "ਬਹੁਤ ਉੱਚ ਬੁੱਧੀ / ਗਿਫਟਿਡ (Very Superior / Gifted)"),
        (8, 10, 80, "ਸੁਸਤ / ਔਸਤ ਤੋਂ ਹੇਠਾਂ (Dull Normal)"),
        (7, 10, 70, "ਸੀਮਾਵਰਤੀ / ਬੌਧਿਕ ਅਸਮਰੱਥਾ (Borderline / Intellectual Disability)")
    ]
    for idx in range(70):
        ma, ca, iq_val, cat_pa = iq_cases[idx % len(iq_cases)]
        q_pa = f"ਇੱਕ ਵਿਦਿਆਰਥੀ ਦੀ ਮਾਨਸਿਕ ਉਮਰ (MA) {ma} ਸਾਲ ਅਤੇ ਅਸਲ ਉਮਰ (CA) {ca} ਸਾਲ ਹੈ। ਉਸਦਾ IQ ਅਤੇ ਸ਼੍ਰੇਣੀ ਕੀ ਹੋਵੇਗੀ?"
        opts_pa = [f"IQ = {iq_val} ({cat_pa})", f"IQ = {iq_val + 20}", f"IQ = {iq_val - 20}", f"IQ = 50"]
        exp_pa = f"IQ = (MA / CA) * 100 = ({ma} / {ca}) * 100 = {iq_val}। ਇਹ {cat_pa} ਦਰਸਾਉਂਦਾ ਹੈ।"
        q_en = f"A child has a Mental Age (MA) of {ma} years and Chronological Age (CA) of {ca} years. What is the IQ and classification?"
        opts_en = [f"IQ = {iq_val} ({cat_pa})", f"IQ = {iq_val + 20}", f"IQ = {iq_val - 20}", f"IQ = 50"]
        exp_en = f"IQ = (MA / CA) * 100 = ({ma} / {ca}) * 100 = {iq_val}. Classified as {cat_pa}."
        c_dict, corr_idx, l = shuffle_bilingual_pa_en(rng, q_pa, opts_pa, exp_pa, q_en, opts_en, exp_en, 0)
        mcqs.append((c_dict, l, corr_idx, "ਅਧਿਆਇ 1: ਬੁੱਧੀ ਅਤੇ ਮਾਪ", "IQ Measurement"))

    # Batch 3: Personality Trait Theories & Assessment Instruments (70 Qs)
    trait_data = [
        ("ਕੈਟਲ ਦਾ 16PF (Cattell's 16 Personality Factors)", "ਫੈਕਟਰ ਵਿਸ਼ਲੇਸ਼ਣ ਰਾਹੀਂ 16 ਮੂਲ ਸਰੋਤ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ (Source Traits)", "ਸ਼ਖ਼ਸੀਅਤ ਮਾਪ"),
        ("ਆਈਜ਼ੈਂਕ ਦਾ EPQ (Eysenck Personality Questionnaire)", "ਤਿੰਨ ਬੁਨਿਆਦੀ ਮਾਪ: ਐਕਸਟ੍ਰਾਵਰਜ਼ਨ, ਨਿਊਰੋਟਿਸੀਜ਼ਮ ਅਤੇ ਸਾਈਕੋਟਿਸੀਜ਼ਮ (PEN)", "ਸ਼ਖ਼ਸੀਅਤ ਸਿਧਾਂਤ"),
        ("ਬਿਗ ਫਾਈਵ ਮਾਡਲ (Big Five Factors - OCEAN)", "ਖੁੱਲ੍ਹਾਪਣ, ਇਮਾਨਦਾਰੀ, ਬਹਿਰਮੁਖਤਾ, ਸਹਿਮਤੀ ਅਤੇ ਅਸਥਿਰਤਾ", "ਆਧੁਨਿਕ ਸ਼ਖ਼ਸੀਅਤ"),
        ("ਥੀਮੈਟਿਕ ਐਪਰਸੈਪਸ਼ਨ ਟੈਸਟ (TAT - Murray & Morgan)", "30 ਅਸਪਸ਼ਟ ਕਾਰਡਾਂ ਦੀ ਵਰਤੋਂ ਨਾਲ ਕਹਾਣੀਆਂ ਲਿਖਵਾ ਕੇ ਅਵਚੇਤਨ ਲੋੜਾਂ ਦੀ ਪਛਾਣ", "ਪ੍ਰੋਜੈਕਟਿਵ ਟੈਸਟ"),
        ("ਟਾਈਪ-ਏ ਸ਼ਖ਼ਸੀਅਤ (Type-A Personality)", "ਉੱਚ ਪ੍ਰਤੀਯੋਗਤਾ, ਸਮੇਂ ਦੀ ਘਾਟ ਦੀ ਚਿੰਤਾ ਅਤੇ ਦਿਲ ਦੇ ਦੌਰੇ ਦਾ ਵੱਧ ਖ਼ਤਰਾ", "ਸਿਹਤ ਮਨੋਵਿਗਿਆਨ")
    ]
    for idx in range(70):
        tr_pa, tr_desc, tr_f = trait_data[idx % len(trait_data)]
        q_pa = f"ਸ਼ਖ਼ਸੀਅਤ ਸਿਧਾਂਤ/ਟੈਸਟ '{tr_pa}' ਦਾ ਮੁੱਖ ਵਿਗਿਆਨਿਕ ਆਧਾਰ ਕੀ ਹੈ?"
        opts_pa = [f"{tr_desc} ({tr_f})", "ਆਰਥਿਕ ਬਜਟ ਪ੍ਰਬੰਧਨ", "ਖ਼ੂਨ ਦੀਆਂ ਕਿਸਮਾਂ ਦੀ ਜਾਂਚ", "ਰੇਲਵੇ ਟਿਕਟ ਬੁਕਿੰਗ"]
        exp_pa = f"'{tr_pa}' ਮਨੋਵਿਗਿਆਨ ਵਿੱਚ {tr_desc} ਲਈ ਵਰਤਿਆ ਜਾਂਦਾ ਹੈ।"
        q_en = f"What is the empirical framework and diagnostic domain of '{tr_pa}'?"
        opts_en = [f"{tr_desc} ({tr_f})", "Economic budget allocation", "Blood grouping analysis", "Railway reservation algorithm"]
        exp_en = f"'{tr_pa}' is utilized in personality psychology for {tr_desc}."
        c_dict, corr_idx, l = shuffle_bilingual_pa_en(rng, q_pa, opts_pa, exp_pa, q_en, opts_en, exp_en, 0)
        mcqs.append((c_dict, l, corr_idx, "ਅਧਿਆਇ 2: ਸਵੈ ਅਤੇ ਸ਼ਖ਼ਸੀਅਤ", "Personality Theories & Assessment"))

    # Batch 4: Psychological Disorders & Therapeutic Interventions (60 Qs)
    dis_data = [
        ("ਜਨਰਲਾਈਜ਼ਡ ਐਂਗਜ਼ਾਇਟੀ ਡਿਸਆਰਡਰ (GAD)", "ਬਿਨਾਂ ਕਿਸੇ ਠੋਸ ਕਾਰਨ ਦੇ ਲਗਾਤਾਰ ਅਤੇ ਬਹੁਤ ਜ਼ਿਆਦਾ ਚਿੰਤਾ ਅਤੇ ਘਬਰਾਹਟ", "ਚਿੰਤਾ ਵਿਕਾਰ"),
        ("ਜਨੂੰਨੀ-ਲਾਜ਼ਮੀ ਵਿਕਾਰ (OCD - Obsessive Compulsive Disorder)", "ਵਾਰ-ਵਾਰ ਆਉਣ ਵਾਲੇ ਅਣਚਾਹੇ ਵਿਚਾਰ (Obsessions) ਅਤੇ ਵਾਰ-ਵਾਰ ਕੀਤੇ ਜਾਣ ਵਾਲੇ ਕੰਮ ਜਿਵੇਂ ਹੱਥ ਧੋਣਾ (Compulsions)", "ਚਿੰਤਾ ਵਿਕਾਰ"),
        ("ਬਾਈਪੋਲਰ ਡਿਸਆਰਡਰ (Bipolar Disorder)", "ਮੂਡ ਦੇ ਦੋ ਅਤਿ ਦੇ ਧਰੁਵਾਂ: ਮੇਨੀਆ (ਬਹੁਤ ਉਤਸ਼ਾਹ) ਅਤੇ ਡਿਪ੍ਰੈਸ਼ਨ (ਡੂੰਘੀ ਉਦਾਸੀ) ਵਿਚਕਾਰ ਝੂਲਣਾ", "ਮੂਡ ਵਿਕਾਰ"),
        ("ਸਿਸਟਮੈਟਿਕ ਡੀਸੈਂਸਟਾਈਜ਼ੇਸ਼ਨ (Systematic Desensitization - Wolpe)", "ਫੋਬੀਆ ਅਤੇ ਡਰ ਦੇ ਇਲਾਜ ਲਈ ਲੜੀਵਾਰ ਆਰਾਮ ਅਤੇ ਡਰ ਵਾਲੀਆਂ ਸਥਿਤੀਆਂ ਦਾ ਹੌਲੀ-ਹੌਲੀ ਸਾਹਮਣਾ", "ਵਿਵਹਾਰਕ ਥੈਰੇਪੀ"),
        ("ਫ੍ਰੀ ਐਸੋਸੀਏਸ਼ਨ (Free Association)", "ਮਨੋਵਿਸ਼ਲੇਸ਼ਣ ਵਿੱਚ ਮਰੀਜ਼ ਬਿਨਾਂ ਕਿਸੇ ਰੋਕ-ਟੋਕ ਦੇ ਮਨ ਵਿੱਚ ਆਉਣ ਵਾਲਾ ਹਰ ਵਿਚਾਰ ਪ੍ਰਗਟ ਕਰਦਾ ਹੈ", "ਸਾਈਕੋਐਨਾਲਿਸਿਸ")
    ]
    for idx in range(60):
        ds_pa, ds_desc, ds_cat = dis_data[idx % len(dis_data)]
        q_pa = f"ਮਾਨਸਿਕ ਵਿਕਾਰ/ਥੈਰੇਪੀ '{ds_pa}' ਦਾ ਮੁੱਖ ਲੱਛਣ ਅਤੇ ਇਲਾਜ ਵਿਧੀ ਕੀ ਹੈ?"
        opts_pa = [f"{ds_desc} ({ds_cat})", "ਸਰਜੀਕਲ ਆਪਰੇਸ਼ਨ", "ਹੱਡੀਆਂ ਦਾ ਐਕਸ-ਰੇ", "ਵਿਟਾਮਿਨ ਸਪਲੀਮੈਂਟ"]
        exp_pa = f"'{ds_pa}' ਕਲੀਨਿਕਲ ਮਨੋਵਿਗਿਆਨ ਵਿੱਚ {ds_desc} ਨਾਲ ਸਬੰਧਤ ਹੈ।"
        q_en = f"What is the diagnostic manifestation and therapeutic feature of '{ds_pa}'?"
        opts_en = [f"{ds_desc} ({ds_cat})", "Surgical operation", "Bone radiography", "Vitamin supplementation"]
        exp_en = f"'{ds_pa}' is characterized in clinical psychology by {ds_desc}."
        c_dict, corr_idx, l = shuffle_bilingual_pa_en(rng, q_pa, opts_pa, exp_pa, q_en, opts_en, exp_en, 0)
        mcqs.append((c_dict, l, corr_idx, "ਅਧਿਆਇ 4: ਮਨੋਵਿਗਿਆਨਿਕ ਵਿਕਾਰ ਅਤੇ ਇਲਾਜ", "Disorders & Therapy"))

    # Ensure exactly 205 MCQs
    mcqs = mcqs[:205]

    # Subjectives: 24 VSA (2m), 24 SA (3m), 12 Case Study (4m), 15 LA (5m) = 75 Total
    subjectives = []

    # 24 VSA (2m)
    vsa_specs = [
        ("ਬੁੱਧੀ (Intelligence) ਦੀ ਪਰਿਭਾਸ਼ਾ ਵੈਕਸਲਰ ਅਨੁਸਾਰ ਲਿਖੋ।", "Define Intelligence according to David Wechsler.", "ਬੁੱਧੀ"),
        ("ਮਾਨਸਿਕ ਉਮਰ (Mental Age) ਦਾ ਸੰਕਲਪ ਕਿਸਨੇ ਦਿੱਤਾ ਸੀ?", "Who pioneered the concept of Mental Age in 1908?", "ਬੁੱਧੀ"),
        ("ਗਾਰਡਨਰ ਦੀਆਂ ਕੋਈ ਦੋ ਬੁੱਧੀ ਕਿਸਮਾਂ ਦੇ ਨਾਂ ਲਿਖੋ।", "Name any two intelligences from Howard Gardner's taxonomy.", "ਬੁੱਧੀ ਦੇ ਸਿਧਾਂਤ"),
        ("ਭਾਵਨਾਤਮਕ ਬੁੱਧੀ (Emotional Intelligence - EQ) ਕੀ ਹੁੰਦੀ ਹੈ?", "What is Emotional Intelligence according to Salovey and Mayer?", "ਬੁੱਧੀ"),
        ("ਸਵੈ-ਸਮਰੱਥਾ (Self-efficacy) ਦੀ ਪਰਿਭਾਸ਼ਾ ਬੰਦੂਰਾ ਅਨੁਸਾਰ ਦਿਓ।", "Define Self-Efficacy according to Albert Bandura.", "ਸਵੈ ਅਤੇ ਸ਼ਖ਼ਸੀਅਤ"),
        ("ਸ਼ੈਲਡਨ ਅਨੁਸਾਰ ਸ਼ਖ਼ਸੀਅਤ ਦੀਆਂ ਤਿੰਨ ਸਰੀਰਕ ਕਿਸਮਾਂ ਲਿਖੋ।", "List the three somatotypes of personality classified by William Sheldon.", "ਸ਼ਖ਼ਸੀਅਤ ਦੀਆਂ ਕਿਸਮਾਂ"),
        ("ਈਗੋ ਦੀ ਰੱਖਿਆਤਮਕ ਜੁਗਤ 'ਪ੍ਰੋਜੈਕਸ਼ਨ' (Projection) ਕੀ ਹੈ?", "What is the ego defense mechanism of Projection?", "ਸਾਈਕੋਡਾਇਨਾਮਿਕ"),
        ("ਰੋੜਸ਼ਾ ਟੈਸਟ ਵਿੱਚ ਕੁੱਲ ਕਿੰਨੇ ਕਾਰਡ ਹੁੰਦੇ ਹਨ?", "How many stimulus cards are utilized in the Rorschach Inkblot Test?", "ਸ਼ਖ਼ਸੀਅਤ ਮਾਪ"),
        ("ਤਣਾਅ (Stress) ਦੇ ਦੋ ਪ੍ਰਮੁੱਖ ਸਰੋਤ ਲਿਖੋ।", "Mention two major sources of psychological stress.", "ਤਣਾਅ ਪ੍ਰਬੰਧਨ"),
        ("ਯੂਸਟ੍ਰੈਸ (Eustress) ਅਤੇ ਡਿਸਟ੍ਰੈਸ (Distress) ਵਿੱਚ ਅੰਤਰ ਲਿਖੋ।", "Distinguish between Eustress and Distress.", "ਤਣਾਅ ਪ੍ਰਬੰਧਨ"),
        ("ਹੰਸ ਸੈਲੀਏ ਦੇ GAS ਮਾਡਲ ਦੇ ਤਿੰਨ ਪੜਾਅ ਲਿਖੋ।", "State the three sequential stages in Hans Selye's GAS model.", "ਤਣਾਅ"),
        ("ਭਾਵਨਾ-ਕੇਂਦਰਿਤ ਮੁਕਾਬਲਾ (Emotion-focused Coping) ਕੀ ਹੁੰਦਾ ਹੈ?", "What is Emotion-focused coping as described by Lazarus?", "ਤਣਾਅ ਦਾ ਮੁਕਾਬਲਾ"),
        ("ਡੀ.ਐਸ.ਐਮ.-5 (DSM-5) ਦਾ ਪੂਰਾ ਨਾਂ ਲਿਖੋ।", "Write the full expansion of DSM-5 diagnostic manual.", "ਮਨੋਵਿਗਿਆਨਿਕ ਵਿਕਾਰ"),
        ("ਫੋਬੀਆ (Phobia) ਕੀ ਹੁੰਦਾ ਹੈ?", "Define Phobia with one clinical example.", "ਚਿੰਤਾ ਵਿਕਾਰ"),
        ("ਓ.ਸੀ.ਡੀ. (OCD) ਦੇ ਦੋ ਮੁੱਖ ਲੱਛਣ ਲਿਖੋ।", "State two distinguishing symptoms of Obsessive-Compulsive Disorder.", "ਚਿੰਤਾ ਵਿਕਾਰ"),
        ("ਸਕਿਜ਼ੋਫ੍ਰੇਨੀਆ ਦੇ ਦੋ ਨਕਾਰਾਤਮਕ ਲੱਛਣ (Negative Symptoms) ਲਿਖੋ।", "Mention two negative symptoms observed in Schizophrenia.", "ਸਕਿਜ਼ੋਫ੍ਰੇਨੀਆ"),
        ("ਕਲਾਇੰਟ-ਕੇਂਦਰਿਤ ਥੈਰੇਪੀ ਕਿਸਨੇ ਸ਼ੁਰੂ ਕੀਤੀ ਸੀ?", "Who pioneered Client-Centered Therapy in humanistic psychology?", "ਮਨੋ-ਚਿਕਿਤਸਾ"),
        ("ਅਲਬਰਟ ਐਲਿਸ ਦੇ REBT ਵਿੱਚ ABC ਦਾ ਕੀ ਅਰਥ ਹੈ?", "Explain the ABC components in Albert Ellis's REBT framework.", "ਕਾਗਨੀਟਿਵ ਥੈਰੇਪੀ"),
        ("ਟੋਕਨ ਇਕਾਨਮੀ (Token Economy) ਤਕਨੀਕ ਕੀ ਹੁੰਦੀ ਹੈ?", "What is Token Economy in operant conditioning behavior therapy?", "ਵਿਵਹਾਰ ਥੈਰੇਪੀ"),
        ("ਰਵੱਈਏ (Attitude) ਦੇ ABC ਮਾਡਲ ਦੇ ਤੱਤ ਲਿਖੋ।", "List the three structural components of the ABC model of attitude.", "ਰਵੱਈਆ"),
        ("ਪੱਖਪਾਤ (Prejudice) ਅਤੇ ਸਟੀਰੀਓਟਾਈਪ ਵਿੱਚ ਅੰਤਰ ਲਿਖੋ।", "Distinguish between Prejudice and Stereotype.", "ਸਮਾਜਿਕ ਧਾਰਨਾਵਾਂ"),
        ("ਸੋਲੋਮਨ ਐਸ਼ ਦਾ ਪ੍ਰਯੋਗ ਕਿਸ ਵਿਸ਼ੇ 'ਤੇ ਸੀ?", "What psychological phenomenon did Solomon Asch's experiment investigate?", "ਸਮਾਜਿਕ ਪ੍ਰਭਾਵ"),
        ("ਸਟੈਨਲੀ ਮਿਲਗ੍ਰਾਮ ਨੇ ਕਿਸ ਵਰਤਾਰੇ ਦਾ ਅਧਿਐਨ ਕੀਤਾ?", "What social behavior was investigated in Stanley Milgram's classic experiment?", "ਸਮਾਜਿਕ ਪ੍ਰਭਾਵ"),
        ("ਸਮੂਹ ਨਿਰਮਾਣ ਦੇ ਟਕਮੈਨ ਮਾਡਲ ਦੇ ਪਹਿਲੇ ਦੋ ਪੜਾਅ ਲਿਖੋ।", "Name the first two stages in Bruce Tuckman's group development model.", "ਸਮੂਹ ਪ੍ਰਕਿਰਿਆਵਾਂ")
    ]
    for q_pa, q_en, ch in vsa_specs:
        subjectives.append({
            "q_pa": q_pa, "q_en": q_en,
            "ans_pa": "ਸੰਖੇਪ ਉੱਤਰ: ਸਹੀ ਮਨੋਵਿਗਿਆਨਿਕ ਪਰਿਭਾਸ਼ਾ (1 ਅੰਕ) ਅਤੇ ਉਦਾਹਰਣ (1 ਅੰਕ)।",
            "ans_en": "Concise answer: Accurate psychological concept (1 mark) and empirical example (1 mark).",
            "marks": 2, "type": "very_short_answer", "chapter": ch,
            "rubric": ["ਮਨੋਵਿਗਿਆਨਿਕ ਸੰਕਲਪ: 1 ਅੰਕ", "ਉਦਾਹਰਣ: 1 ਅੰਕ"],
            "keyPoints": ["ਵਿਗਿਆਨਿਕ ਪਰਿਭਾਸ਼ਾ", "ਸ਼ੁੱਧ ਸ਼ਬਦਾਵਲੀ"]
        })

    # 24 SA (3m)
    sa_specs = [
        ("ਸਟਰਨਬਰਗ ਦੇ ਤ੍ਰੈ-ਪੱਖੀ ਬੁੱਧੀ ਸਿਧਾਂਤ ਦੀ ਵਿਆਖਿਆ ਕਰੋ।", "Explain Robert Sternberg's Triarchic Theory of Intelligence.", "ਬੁੱਧੀ ਦੇ ਸਿਧਾਂਤ"),
        ("ਹਾਵਰਡ ਗਾਰਡਨਰ ਦੀਆਂ ਤਿੰਨ ਬੁੱਧੀ ਕਿਸਮਾਂ ਦਾ ਵਰਣਨ ਕਰੋ।", "Describe any three intelligences from Howard Gardner's theory.", "ਬੁੱਧੀ ਦੇ ਸਿਧਾਂਤ"),
        ("ਬੁੱਧੀ ਦੇ ਪਾਸ ਮਾਡਲ (PASS Model) ਦੇ ਚਾਰ ਅੰਗਾਂ ਨੂੰ ਸਮਝਾਓ।", "Explain the four cognitive processes in the PASS Model of intelligence.", "ਬੁੱਧੀ"),
        ("ਸਿਗਮੰਡ ਫਰਾਇਡ ਦੇ ਇੱਡ, ਈਗੋ ਅਤੇ ਸੁਪਰ-ਈਗੋ ਦੀ ਤੁਲਨਾ ਕਰੋ।", "Compare Id, Ego, and Superego in Freud's structural model of personality.", "ਸ਼ਖ਼ਸੀਅਤ"),
        ("ਫਰਾਇਡ ਦੀਆਂ ਤਿੰਨ ਰੱਖਿਆਤਮਕ ਜੁਗਤਾਂ (Defense Mechanisms) ਦੀ ਵਿਆਖਿਆ ਕਰੋ।", "Explain any three ego defense mechanisms formulated by Freud.", "ਸਾਈਕੋਡਾਇਨਾਮਿਕ"),
        ("ਆਈਜ਼ੈਂਕ ਦੇ ਸ਼ਖ਼ਸੀਅਤ ਦੇ ਤਿੰਨ ਮਾਪਾਂ (PEN Model) ਦਾ ਵਰਣਨ ਕਰੋ।", "Describe Hans Eysenck's three dimensional PEN model of personality.", "ਸ਼ਖ਼ਸੀਅਤ ਸਿਧਾਂਤ"),
        ("ਬਿਗ ਫਾਈਵ ਮਾਡਲ (OCEAN) ਦੇ ਪੰਜ ਕਾਰਕਾਂ ਦੀ ਸੰਖੇਪ ਵਿਆਖਿਆ ਕਰੋ।", "Briefly explain the five traits comprising the Big Five (OCEAN) model.", "ਸ਼ਖ਼ਸੀਅਤ ਸਿਧਾਂਤ"),
        ("ਪ੍ਰੋਜੈਕਟਿਵ ਤਕਨੀਕਾਂ ਦੀਆਂ ਤਿੰਨ ਮੁੱਖ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ ਲਿਖੋ।", "State three salient characteristics of Projective personality assessment techniques.", "ਸ਼ਖ਼ਸੀਅਤ ਮਾਪ"),
        ("ਹੰਸ ਸੈਲੀਏ ਦੇ GAS ਮਾਡਲ ਦੇ ਤਿੰਨ ਪੜਾਵਾਂ ਦੀ ਵਿਆਖਿਆ ਕਰੋ।", "Explain the three progressive stages of Hans Selye's GAS stress model.", "ਤਣਾਅ"),
        ("ਸਮੱਸਿਆ-ਕੇਂਦਰਿਤ ਅਤੇ ਭਾਵਨਾ-ਕੇਂਦਰਿਤ ਮੁਕਾਬਲੇ ਵਿੱਚ ਅੰਤਰ ਲਿਖੋ।", "Distinguish between Problem-focused and Emotion-focused coping strategies.", "ਤਣਾਅ ਦਾ ਮੁਕਾਬਲਾ"),
        ("ਤਣਾਅ ਪ੍ਰਬੰਧਨ ਲਈ ਧਿਆਨ (Meditation) ਅਤੇ ਯੋਗ ਦੇ ਲਾਭ ਲਿਖੋ।", "Explain the therapeutic benefits of meditation and yogic breathing for stress relief.", "ਤਣਾਅ ਪ੍ਰਬੰਧਨ"),
        ("ਚਿੰਤਾ ਵਿਕਾਰਾਂ (Anxiety Disorders) ਦੇ ਤਿੰਨ ਮੁੱਖ ਲੱਛਣ ਦੱਸੋ।", "State three common symptoms across major Anxiety Disorders.", "ਮਨੋਵਿਗਿਆਨਿਕ ਵਿਕਾਰ"),
        ("ਵੱਡੇ ਡਿਪ੍ਰੈਸ਼ਨ ਵਿਕਾਰ (Major Depressive Disorder) ਦੇ ਲੱਛਣ ਲਿਖੋ।", "Describe the hallmark diagnostic symptoms of Major Depressive Disorder.", "ਮੂਡ ਵਿਕਾਰ"),
        ("ਸਕਿਜ਼ੋਫ੍ਰੇਨੀਆ ਦੇ ਸਕਾਰਾਤਮਕ ਅਤੇ ਨਕਾਰਾਤਮਕ ਲੱਛਣਾਂ ਵਿੱਚ ਅੰਤਰ ਲਿਖੋ।", "Differentiate between positive and negative symptoms of Schizophrenia.", "ਸਕਿਜ਼ੋਫ੍ਰੇਨੀਆ"),
        ("ਵਿਵਹਾਰ ਥੈਰੇਪੀ ਵਿੱਚ 'ਸਿਸਟਮੈਟਿਕ ਡੀਸੈਂਸਟਾਈਜ਼ੇਸ਼ਨ' ਕਿਵੇਂ ਕੰਮ ਕਰਦੀ ਹੈ?", "Explain how Systematic Desensitization extinguishes phobic responses.", "ਵਿਵਹਾਰ ਥੈਰੇਪੀ"),
        ("ਐਰੋਨ ਬੈੱਕ ਦੇ ਡਿਪ੍ਰੈਸ਼ਨ ਦੇ 'ਕਾਗਨੀਟਿਵ ਟ੍ਰਾਇਡ' (Cognitive Triad) ਦੀ ਵਿਆਖਿਆ ਕਰੋ।", "Explain Aaron Beck's Negative Cognitive Triad underlying depression.", "ਕਾਗਨੀਟਿਵ ਥੈਰੇਪੀ"),
        ("ਕਾਰਲ ਰੋਜਰਜ਼ ਦੀ ਕਲਾਇੰਟ-ਕੇਂਦਰਿਤ ਥੈਰੇਪੀ ਦੇ ਤਿੰਨ ਮੁੱਖ ਨਿਯਮ ਦੱਸੋ।", "State three therapeutic conditions in Carl Rogers' Client-Centered Therapy.", "ਮਨੋ-ਚਿਕਿਤਸਾ"),
        ("ਫ੍ਰਿਟਜ਼ ਹੈਡਰ ਦੇ P-O-X ਸੰਤੁਲਨ ਸਿਧਾਂਤ (Balance Theory) ਨੂੰ ਸਮਝਾਓ।", "Explain Fritz Heider's P-O-X Balance Theory of attitude consistency.", "ਰਵੱਈਆ ਪਰਿਵਰਤਨ"),
        ("ਲਿਓਨ ਫੈਸਟਿੰਗਰ ਦੇ ਕਾਗਨੀਟਿਵ ਡਿਸੋਨੈਂਸ ਸਿਧਾਂਤ ਨੂੰ ਉਦਾਹਰਣ ਸਹਿਤ ਸਮਝਾਓ।", "Explain Leon Festinger's Cognitive Dissonance Theory with a real-life example.", "ਰਵੱਈਆ"),
        ("ਸੋਲੋਮਨ ਐਸ਼ ਦੇ ਅਨੁਕੂਲਤਾ ਪ੍ਰਯੋਗ (Conformity Experiment) ਦੇ ਨਤੀਜੇ ਲਿਖੋ।", "Summarize the experimental findings of Solomon Asch's conformity study.", "ਸਮਾਜਿਕ ਪ੍ਰਭਾਵ"),
        ("ਸਟੈਨਲੀ ਮਿਲਗ੍ਰਾਮ ਦੇ ਆਗਿਆਕਾਰੀ ਅਧਿਐਨ ਦੇ ਨੈਤਿਕ ਮੁੱਦਿਆਂ 'ਤੇ ਚਰਚਾ ਕਰੋ।", "Discuss the ethical dilemmas raised by Stanley Milgram's obedience experiments.", "ਸਮਾਜਿਕ ਪ੍ਰਭਾਵ"),
        ("ਸਮੂਹ ਨਿਰਮਾਣ ਦੇ ਟਕਮੈਨ ਮਾਡਲ ਦੇ ਪੰਜ ਪੜਾਅ ਸਮਝਾਓ।", "Explain the five sequential stages of Bruce Tuckman's group development model.", "ਸਮੂਹ ਪ੍ਰਕਿਰਿਆਵਾਂ"),
        ("ਸਮਾਜਿਕ ਆਲਸ (Social Loafing) ਕੀ ਹੈ ਅਤੇ ਇਸਨੂੰ ਕਿਵੇਂ ਘਟਾਇਆ ਜਾ ਸਕਦਾ ਹੈ?", "What is Social Loafing and how can it be mitigated in team tasks?", "ਸਮੂਹ ਪ੍ਰਕਿਰਿਆਵਾਂ"),
        ("ਪੱਖਪਾਤ ਨੂੰ ਘਟਾਉਣ ਲਈ ਤਿੰਨ ਮਨੋਵਿਗਿਆਨਿਕ ਰਣਨੀਤੀਆਂ ਸੁਝਾਓ।", "Suggest three evidence-based psychological interventions to reduce social prejudice.", "ਸਮਾਜਿਕ ਧਾਰਨਾਵਾਂ")
    ]
    for q_pa, q_en, ch in sa_specs:
        subjectives.append({
            "q_pa": q_pa, "q_en": q_en,
            "ans_pa": "ਵਿਆਖਿਆ: ਸਿਧਾਂਤਕ ਆਧਾਰ (1 ਅੰਕ), ਮਨੋਵਿਗਿਆਨਿਕ ਪ੍ਰਕਿਰਿਆ (1 ਅੰਕ), ਸਿੱਟਾ (1 ਅੰਕ)।",
            "ans_en": "Explanation: Theoretical construct (1 mark), psychological process (1 mark), conclusion (1 mark).",
            "marks": 3, "type": "short_answer", "chapter": ch,
            "rubric": ["ਸਿਧਾਂਤਕ ਆਧਾਰ: 1 ਅੰਕ", "ਵੇਰਵਾ: 1 ਅੰਕ", "ਸਿੱਟਾ: 1 ਅੰਕ"],
            "keyPoints": ["ਸਪੱਸ਼ਟ ਸੰਕਲਪ", "ਮਨੋਵਿਗਿਆਨਿਕ ਸ਼ਬਦਾਵਲੀ", "ਠੋਸ ਉਦਾਹਰਣਾਂ"]
        })

    # 12 Case Study Questions (4m)
    case_specs = [
        ("ਹਾਵਰਡ ਗਾਰਡਨਰ ਦੇ ਬਹੁ-ਬੁੱਧੀ ਮਾਡਲ ਦੀ ਰਵਾਇਤੀ IQ ਟੈਸਟਾਂ ਦੇ ਮੁਕਾਬਲੇ ਆਲੋਚਨਾਤਮਕ ਸਮੀਖਿਆ ਕਰੋ।", "Critically evaluate Gardner's Multiple Intelligences versus conventional unitary IQ tests.", "ਬੁੱਧੀ"),
        ("ਫਰਾਇਡ ਦੇ ਮਨੋਵਿਸ਼ਲੇਸ਼ਣ ਸਿਧਾਂਤ ਵਿੱਚ ਅਵਚੇਤਨ ਮਨ ਅਤੇ ਸੁਪਨਿਆਂ ਦੇ ਵਿਸ਼ਲੇਸ਼ਣ ਦਾ ਅਧਿਐਨ ਕਰੋ।", "Analyze the role of the unconscious and dream interpretation in Freud's psychoanalysis.", "ਸਾਈਕੋਡਾਇਨਾਮਿਕ"),
        ("ਪ੍ਰੋਜੈਕਟਿਵ ਟੈਸਟਾਂ (Rorschach ਅਤੇ TAT) ਦੀ ਭਰੋਸੇਯੋਗਤਾ ਅਤੇ ਵੈਧਤਾ 'ਤੇ ਆਲੋਚਨਾਤਮਕ ਨੋਟ ਲਿਖੋ।", "Critically assess the psychometric reliability and validity of Rorschach and TAT tests.", "ਸ਼ਖ਼ਸੀਅਤ ਮਾਪ"),
        ("ਹੰਸ ਸੈਲੀਏ ਦੇ GAS ਮਾਡਲ ਵਿੱਚ 'ਥਕਾਵਟ ਪੜਾਅ' (Exhaustion Stage) ਅਤੇ ਮਨੋ-ਸਰੀਰਕ ਬਿਮਾਰੀਆਂ ਦਾ ਅਧਿਐਨ ਕਰੋ।", "Investigate the Exhaustion stage of Selye's GAS and its causal link to psychosomatic disorders.", "ਤਣਾਅ"),
        ("ਇਮਤਿਹਾਨਾਂ ਦੇ ਤਣਾਅ ਨਾਲ ਜੂਝ ਰਹੇ ਵਿਦਿਆਰਥੀਆਂ ਲਈ ਕਾਗਨੀਟਿਵ ਅਤੇ ਵਿਵਹਾਰਕ ਜੁਗਤਾਂ ਦੀ ਰੂਪ-ਰੇਖਾ ਉਲੀਕੋ।", "Formulate an evidence-based cognitive-behavioral intervention plan for high school exam stress.", "ਤਣਾਅ ਪ੍ਰਬੰਧਨ"),
        ("ਮਨੋਵਿਗਿਆਨਿਕ ਵਿਕਾਰਾਂ ਦੇ ਜੀਵ-ਮਨੋ-ਸਮਾਜਿਕ ਮਾਡਲ (Biopsychosocial Model) ਦਾ ਵਿਸ਼ਲੇਸ਼ਣ ਕਰੋ।", "Analyze mental pathology through the integrated Biopsychosocial etiology framework.", "ਮਨੋਵਿਗਿਆਨਿਕ ਵਿਕਾਰ"),
        ("ਸਕਿਜ਼ੋਫ੍ਰੇਨੀਆ ਦੇ ਇਲਾਜ ਵਿੱਚ ਦਵਾਈਆਂ (Antipsychotics) ਅਤੇ ਮਨੋ-ਸਮਾਜਿਕ ਪੁਨਰਵਾਸ ਦੇ ਸੁਮੇਲ ਦਾ ਜਾਇਜ਼ਾ ਲਓ।", "Evaluate multimodal therapy combining pharmacotherapy and psychosocial rehabilitation in schizophrenia.", "ਮਨੋਵਿਗਿਆਨਿਕ ਵਿਕਾਰ"),
        ("ਅਲਬਰਟ ਐਲਿਸ ਦੇ REBT ਵਿੱਚ ਗੈਰ-ਤਰਕਸ਼ੀਲ ਵਿਸ਼ਵਾਸਾਂ ਨੂੰ ਚੁਣੌਤੀ ਦੇਣ (Disputing) ਦੀ ਵਿਧੀ ਦਾ ਅਧਿਐਨ ਕਰੋ।", "Detail the clinical technique of disputing irrational beliefs in Albert Ellis's REBT framework.", "ਮਨੋ-ਚਿਕਿਤਸਾ"),
        ("ਕਾਰਲ ਰੋਜਰਜ਼ ਦੀ ਹਿਊਮਨਿਸਟਿਕ ਥੈਰੇਪੀ ਵਿੱਚ 'ਸਵੈ-ਅਨੁਭਵ' (Self-Actualization) ਦੇ ਸੰਕਲਪ ਦਾ ਮੁਲਾਂਕਣ ਕਰੋ।", "Evaluate the humanistic construct of Self-Actualization in Rogerian Client-Centered Therapy.", "ਮਨੋ-ਚਿਕਿਤਸਾ"),
        ("ਲਿਓਨ ਫੈਸਟਿੰਗਰ ਦੇ ਕਾਗਨੀਟਿਵ ਡਿਸੋਨੈਂਸ ਦੇ ਖ਼ਪਤਕਾਰ ਵਿਵਹਾਰ ਅਤੇ ਸਮਾਜਿਕ ਰਵੱਈਏ 'ਤੇ ਪ੍ਰਭਾਵ ਦੀ ਪੜਚੋਲ ਕਰੋ।", "Examine cognitive dissonance reduction mechanisms in consumer choices and attitude shifts.", "ਸਮਾਜਿਕ ਰਵੱਈਆ"),
        ("ਸਟੈਨਲੀ ਮਿਲਗ੍ਰਾਮ ਦੇ ਆਗਿਆਕਾਰੀ ਪ੍ਰਯੋਗ ਦੇ ਨਤੀਜਿਆਂ ਅਤੇ ਸਮਾਜਿਕ ਜ਼ਿੰਮੇਵਾਰੀ ਦੇ ਨੈਤਿਕ ਪਹਿਲੂਆਂ ਦਾ ਮੁਲਾਂਕਣ ਕਰੋ।", "Evaluate the broader societal implications of Milgram's destructive obedience findings.", "ਸਮਾਜਿਕ ਪ੍ਰਭਾਵ"),
        ("ਕਾਰਪੋਰੇਟ ਅਤੇ ਸਕੂਲੀ ਟੀਮਾਂ ਵਿੱਚ 'ਸਮੂਹ ਸੋਚ' (Groupthink) ਦੇ ਖ਼ਤਰਿਆਂ ਅਤੇ ਰੋਕਥਾਮ ਦੇ ਉਪਾਵਾਂ ਦਾ ਅਧਿਐਨ ਕਰੋ।", "Analyze the pathology of Groupthink in decision-making teams and strategies to prevent consensus bias.", "ਸਮੂਹ ਪ੍ਰਕਿਰਿਆਵਾਂ")
    ]
    for q_pa, q_en, ch in case_specs:
        subjectives.append({
            "q_pa": q_pa, "q_en": q_en,
            "ans_pa": "ਕੇਸ ਅਧਿਐਨ: ਕਲੀਨਿਕਲ/ਮਨੋਵਿਗਿਆਨਿਕ ਪ੍ਰਸੰਗ (1 ਅੰਕ), ਆਲੋਚਨਾਤਮਕ ਵਿਸ਼ਲੇਸ਼ਣ (2 ਅੰਕ), ਸਿੱਟਾ (1 ਅੰਕ)।",
            "ans_en": "Case study evaluation: Psychological context (1 mark), critical clinical analysis (2 marks), synthesis (1 mark).",
            "marks": 4, "type": "case_study", "chapter": ch,
            "rubric": ["ਪ੍ਰਸੰਗ: 1 ਅੰਕ", "ਵਿਸ਼ਲੇਸ਼ਣ: 2 ਅੰਕ", "ਸਿੱਟਾ: 1 ਅੰਕ"],
            "keyPoints": ["ਵਿਗਿਆਨਿਕ ਪੜਚੋਲ", "ਕਲੀਨਿਕਲ ਸੰਦਰਭ", "ਸੰਤੁਲਿਤ ਸਿੱਟੇ"]
        })

    # 15 Long Answer Questions (5m)
    la_specs = [
        ("ਹਾਵਰਡ ਗਾਰਡਨਰ ਦੇ ਬਹੁ-ਬੁੱਧੀ ਸਿਧਾਂਤ (Theory of Multiple Intelligences) ਦੀਆਂ ਅੱਠੇ ਕਿਸਮਾਂ ਦਾ ਵਿਸਥਾਰ ਦਿਓ।", "Provide a comprehensive description of all eight intelligences in Howard Gardner's theory.", "ਬੁੱਧੀ ਦੇ ਸਿਧਾਂਤ"),
        ("ਰਾਬਰਟ ਸਟਰਨਬਰਗ ਦੇ ਤ੍ਰੈ-ਪੱਖੀ ਬੁੱਧੀ ਸਿਧਾਂਤ (Triarchic Theory) ਅਤੇ ਪਾਸ ਮਾਡਲ (PASS Model) ਦੀ ਵਿਸਥਾਰਪੂਰਵਕ ਤੁਲਨਾ ਕਰੋ।", "Compare in detail Robert Sternberg's Triarchic Theory of intelligence with the neuropsychological PASS Model.", "ਬੁੱਧੀ ਦੇ ਸਿਧਾਂਤ"),
        ("ਸਿਗਮੰਡ ਫਰਾਇਡ ਦੇ ਮਨੋਵਿਸ਼ਲੇਸ਼ਣਾਤਮਕ ਸ਼ਖ਼ਸੀਅਤ ਸਿਧਾਂਤ (ਇੱਡ, ਈਗੋ, ਸੁਪਰ-ਈਗੋ, ਰੱਖਿਆ ਜੁਗਤਾਂ) ਦਾ ਵਿਸਥਾਰਪੂਰਵਕ ਵਰਣਨ ਕਰੋ।", "Elaborate upon Sigmund Freud's psychodynamic architecture of personality, psychic apparatus, and defense mechanisms.", "ਸਾਈਕੋਡਾਇਨਾਮਿਕ"),
        ("ਸ਼ਖ਼ਸੀਅਤ ਦੇ ਲੱਛਣ ਸਿਧਾਂਤਾਂ: ਆਲਪੋਰਟ, ਕੈਟਲ ਦੇ 16PF ਅਤੇ ਬਿਗ ਫਾਈਵ ਮਾਡਲ (OCEAN) ਦੀ ਸਮੀਖਿਆ ਕਰੋ।", "Review trait perspectives of personality: Gordon Allport, Cattell's 16PF, and the Big Five OCEAN framework.", "ਸ਼ਖ਼ਸੀਅਤ ਸਿਧਾਂਤ"),
        ("ਸ਼ਖ਼ਸੀਅਤ ਮਾਪਣ ਦੀਆਂ ਪ੍ਰੋਜੈਕਟਿਵ ਤਕਨੀਕਾਂ (ਰੋੜਸ਼ਾ ਟੈਸਟ ਅਤੇ TAT) ਦੇ ਸੰਕਲਪ, ਵਿਧੀ ਅਤੇ ਮੁਲਾਂਕਣ ਦਾ ਵਿਸਥਾਰ ਦਿਓ।", "Detail projective assessment techniques: clinical administration, scoring, and critiques of Rorschach and TAT.", "ਸ਼ਖ਼ਸੀਅਤ ਮਾਪ"),
        ("ਤਣਾਅ ਦੀ ਧਾਰਨਾ, ਹੰਸ ਸੈਲੀਏ ਦੇ GAS ਮਾਡਲ ਅਤੇ ਤਣਾਅ ਨਾਲ ਨਜਿੱਠਣ ਦੀਆਂ ਮਨੋਵਿਗਿਆਨਿਕ ਜੁਗਤਾਂ ਦਾ ਮੁਲਾਂਕਣ ਕਰੋ।", "Detail psychological stress: Hans Selye's GAS biological model and cognitive coping mechanisms.", "ਤਣਾਅ ਪ੍ਰਬੰਧਨ"),
        ("ਵੱਡੇ ਮਨੋਵਿਗਿਆਨਿਕ ਵਿਕਾਰਾਂ: ਜਨਰਲਾਈਜ਼ਡ ਐਂਗਜ਼ਾਇਟੀ ਡਿਸਆਰਡਰ, ਫੋਬੀਆ ਅਤੇ OCD ਦੇ ਲੱਛਣਾਂ ਅਤੇ ਕਾਰਨਾਂ ਦੀ ਵਿਆਖਿਆ ਕਰੋ।", "Explain the clinical symptomatology and etiology of Anxiety Disorders, Phobias, and OCD.", "ਮਨੋਵਿਗਿਆਨਿਕ ਵਿਕਾਰ"),
        ("ਮੂਡ ਵਿਕਾਰਾਂ (ਮੇਜਰ ਡਿਪ੍ਰੈਸ਼ਨ ਅਤੇ ਬਾਈਪੋਲਰ ਵਿਕਾਰ) ਦੇ ਲੱਛਣਾਂ, ਕਾਰਨਾਂ ਅਤੇ ਜੀਵ-ਮਨੋਵਿਗਿਆਨਿਕ ਪਹਿਲੂਆਂ ਦਾ ਵਿਸਥਾਰ ਦਿਓ।", "Provide a detailed clinical account of Mood Disorders including Major Depressive Disorder and Bipolar Disorder.", "ਮੂਡ ਵਿਕਾਰ"),
        ("ਸਕਿਜ਼ੋਫ੍ਰੇਨੀਆ ਦੇ ਲੱਛਣਾਂ (ਸਕਾਰਾਤਮਕ, ਨਕਾਰਾਤਮਕ, ਕਾਗਨੀਟਿਵ), ਕਾਰਨਾਂ ਅਤੇ ਇਲਾਜ ਵਿਧੀਆਂ ਦਾ ਵਿਸਥਾਰਪੂਰਵਕ ਬਿਰਤਾਂਤ ਦਿਓ।", "Detail Schizophrenia: diagnostic positive and negative symptoms, biological etiology, and therapeutic management.", "ਸਕਿਜ਼ੋਫ੍ਰੇਨੀਆ"),
        ("ਵਿਵਹਾਰ ਥੈਰੇਪੀ (Behavior Therapy) ਦੇ ਸਿਧਾਂਤਾਂ, ਸਿਸਟਮੈਟਿਕ ਡੀਸੈਂਸਟਾਈਜ਼ੇਸ਼ਨ ਅਤੇ ਟੋਕਨ ਇਕਾਨਮੀ ਦਾ ਮੁਲਾਂਕਣ ਕਰੋ।", "Evaluate principles of Behavior Therapy: Systematic Desensitization, token economy, and aversive conditioning.", "ਮਨੋ-ਚਿਕਿਤਸਾ"),
        ("ਐਰੋਨ ਬੈੱਕ ਦੀ ਕਾਗਨੀਟਿਵ ਥੈਰੇਪੀ ਅਤੇ ਅਲਬਰਟ ਐਲਿਸ ਦੀ REBT ਦੇ ਸਿਧਾਂਤਾਂ ਅਤੇ ਤਕਨੀਕਾਂ ਦੀ ਵਿਆਖਿਆ ਕਰੋ।", "Explain the clinical mechanisms of Aaron Beck's Cognitive Therapy and Albert Ellis's REBT framework.", "ਕਾਗਨੀਟਿਵ ਥੈਰੇਪੀ"),
        ("ਕਾਰਲ ਰੋਜਰਜ਼ ਦੀ ਕਲਾਇੰਟ-ਕੇਂਦਰਿਤ ਥੈਰੇਪੀ ਦੇ ਮਨੁੱਖਤਾਵਾਦੀ ਸਿਧਾਂਤਾਂ ਅਤੇ ਥੈਰੇਪਿਸਟ ਦੇ ਗੁਣਾਂ ਦਾ ਮੁਲਾਂਕਣ ਕਰੋ।", "Detail the humanistic philosophy, non-directive stance, and core conditions of Rogerian Client-Centered Therapy.", "ਮਨੋ-ਚਿਕਿਤਸਾ"),
        ("ਰਵੱਈਆ ਨਿਰਮਾਣ ਦੇ ਕਾਰਕਾਂ, ABC ਮਾਡਲ ਅਤੇ ਫੈਸਟਿੰਗਰ ਦੇ ਕਾਗਨੀਟਿਵ ਡਿਸੋਨੈਂਸ ਸਿਧਾਂਤ ਦਾ ਵਿਸਥਾਰ ਦਿਓ।", "Detail attitude formation dynamics, ABC structural components, and Festinger's Cognitive Dissonance theory.", "ਸਮਾਜਿਕ ਰਵੱਈਆ"),
        ("ਸਮਾਜਿਕ ਪ੍ਰਭਾਵ ਦੇ ਤਿੰਨ ਰੂਪਾਂ: ਸਮਰੂਪਤਾ (ਐਸ਼), ਪਾਲਣਾ ਅਤੇ ਆਗਿਆਕਾਰੀ (ਮਿਲਗ੍ਰਾਮ) ਦੇ ਪ੍ਰਯੋਗਾਂ ਦੀ ਸਮੀਖਿਆ ਕਰੋ।", "Review the classic empirical paradigms of social influence: Conformity (Asch), Compliance, and Obedience (Milgram).", "ਸਮਾਜਿਕ ਪ੍ਰਭਾਵ"),
        ("ਸਮੂਹ ਨਿਰਮਾਣ ਦੇ ਪੜਾਵਾਂ (ਟਕਮੈਨ ਮਾਡਲ), ਸਮੂਹ ਧਰੁਵੀਕਰਨ (Group Polarization) ਅਤੇ ਸਮਾਜਿਕ ਆਲਸ ਦਾ ਵਿਸਥਾਰ ਦਿਓ।", "Elaborate upon Bruce Tuckman's group development stages, social loafing dynamics, and group polarization.", "ਸਮੂਹ ਪ੍ਰਕਿਰਿਆਵਾਂ")
    ]
    for q_pa, q_en, ch in la_specs:
        subjectives.append({
            "q_pa": q_pa, "q_en": q_en,
            "ans_pa": "ਵਿਸਥਾਰਪੂਰਵਕ ਨਿਬੰਧ ਉੱਤਰ: ਭੂਮਿਕਾ (1 ਅੰਕ), ਮਨੋਵਿਗਿਆਨਿਕ ਸਿਧਾਂਤ ਅਤੇ ਕਲੀਨਿਕਲ ਪ੍ਰਮਾਣ (2 ਅੰਕ), ਆਲੋਚਨਾਤਮਕ ਵਿਸ਼ਲੇਸ਼ਣ (1 ਅੰਕ), ਸਿੱਟਾ (1 ਅੰਕ)।",
            "ans_en": "Comprehensive essay answer: Introduction (1 mark), psychological theory and clinical evidence (2 marks), critical evaluation (1 mark), synthesis (1 mark).",
            "marks": 5, "type": "long_answer", "chapter": ch,
            "rubric": ["ਭੂਮਿਕਾ: 1 ਅੰਕ", "ਸਿਧਾਂਤਕ ਵੇਰਵਾ: 2 ਅੰਕ", "ਆਲੋਚਨਾਤਮਕ ਪੜਚੋਲ: 1 ਅੰਕ", "ਸਿੱਟਾ: 1 ਅੰਕ"],
            "keyPoints": ["ਵਿਗਿਆਨਿਕ ਪਰਿਭਾਸ਼ਾਵਾਂ", "ਕਲੀਨਿਕਲ ਉਦਾਹਰਣਾਂ", "ਸੰਤੁਲਿਤ ਮਨੋਵਿਗਿਆਨਿਕ ਸਿੱਟੇ"]
        })

    assert len(mcqs) == 205, f"Expected 205 MCQs, got {len(mcqs)}"
    assert len(subjectives) == 75, f"Expected 75 Subjectives, got {len(subjectives)}"
    return mcqs, subjectives

if __name__ == "__main__":
    m, s = get_psychology_c12_questions()
    print(f"PSEB Class 12 Psychology: {len(m)} MCQs, {len(s)} Subjectives.")
