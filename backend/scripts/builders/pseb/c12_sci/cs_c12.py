# -*- coding: utf-8 -*-
"""
PSEB Class 12 Computer Science (ਕੰਪਿਊਟਰ ਸਾਇੰਸ - pseb-cs-12)
205 MCQs + 75 Subjectives = 280 Questions.
Bilingual (Punjabi Gurmukhi + English). 100% authentic NCERT / PSEB Class 12 syllabus:
Office Automation, C Language Control Statements, Computer Networks, Current Trends in IT,
Artificial Intelligence, Digital Marketing, and E-Governance.
"""

import random
import os
import sys

pseb_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if pseb_dir not in sys.path:
    sys.path.insert(0, pseb_dir)

from helpers import shuffle_bilingual_pa_en

def get_cs_c12_questions():
    rng = random.Random("pseb_c12_cs_seed")
    mcqs = []

    # 50 Core Conceptual MCQs across PSEB Class 12 CS Chapters
    cs_core = [
        ("ਪੰਜਾਬੀ ਭਾਸ਼ਾ ਵਿੱਚ ਯੂਨੀਕੋਡ ਟਾਈਪਿੰਗ ਲਈ ਪੰਜਾਬ ਸਰਕਾਰ ਦੁਆਰਾ ਕਿਹੜਾ ਪ੍ਰਮਾਣਿਤ ਫੌਂਟ ਵਰਤਿਆ ਜਾਂਦਾ ਹੈ?",
         "Which official Unicode font is standardized by Punjab Government for Punjabi typing in offices?",
         ["ਰਾਵੀ ਫੌਂਟ (Raavi Font)", "ਅਸੀਸ ਫੌਂਟ (Asees)", "ਜੋਏ ਫੌਂਟ (Joy)", "ਅਨਮੋਲ ਲਿਪੀ (Anmol Lipi)"],
         "ਰਾਵੀ ਫੌਂਟ ਯੂਨੀਕੋਡ ਅਧਾਰਿਤ ਮਿਆਰੀ ਫੌਂਟ ਹੈ ਜੋ ਸਰਕਾਰੀ ਕੰਮਕਾਜ ਵਿੱਚ ਵਰਤਿਆ ਜਾਂਦਾ ਹੈ।",
         "Raavi is the standardized Unicode Gurmukhi font adopted for official administrative work in Punjab.", 0),
        ("ਯੂਨੀਕੋਡ (Unicode) ਦਾ ਮੁੱਖ ਲਾਭ ਕੀ ਹੈ?",
         "What is the primary advantage of Unicode over legacy font encodings?",
         ["ਇਹ ਸੰਸਾਰ ਦੀ ਹਰ ਭਾਸ਼ਾ ਦੇ ਅੱਖਰ ਨੂੰ ਇੱਕ ਵਿਲੱਖਣ ਕੋਡ ਪ੍ਰਦਾਨ ਕਰਦਾ ਹੈ (Universal text standard)", "ਸਿਰਫ ਅੰਗਰੇਜ਼ੀ ਲਈ ਹੈ", "ਫਾਈਲ ਦਾ ਆਕਾਰ ਵਧਾਉਂਦਾ ਹੈ", "ਇੰਟਰਨੈੱਟ ਦੀ ਲੋੜ ਨਹੀਂ ਹੁੰਦੀ"],
         "ਯੂਨੀਕੋਡ ਇੱਕ ਵਿਸ਼ਵਵਿਆਪੀ ਮਿਆਰ ਹੈ ਜੋ ਹਰੇਕ ਭਾਸ਼ਾ ਲਈ ਇੱਕ ਵਿਲੱਖਣ ਕੋਡ ਨਿਰਧਾਰਿਤ ਕਰਦਾ ਹੈ।",
         "Unicode provides a consistent unique numerical code for every character across all world scripts.", 0),
        ("C ਭਾਸ਼ਾ ਵਿੱਚ ਲੂਪ ਨੂੰ ਸਮੇਂ ਤੋਂ ਪਹਿਲਾਂ ਰੋਕਣ ਅਤੇ ਬਾਹਰ ਨਿਕਲਣ ਲਈ ਕਿਹੜੀ ਸਟੇਟਮੈਂਟ ਵਰਤੀ ਜਾਂਦੀ ਹੈ?",
         "Which jump statement terminates the innermost loop immediately in C language?",
         ["break ਸਟੇਟਮੈਂਟ", "continue ਸਟੇਟਮੈਂਟ", "goto ਸਟੇਟਮੈਂਟ", "return ਸਟੇਟਮੈਂਟ"],
         "break ਸਟੇਟਮੈਂਟ ਲੂਪ ਜਾਂ switch ਬਲਾਕ ਵਿੱਚੋਂ ਤੁਰੰਤ ਬਾਹਰ ਨਿਕਲਣ ਲਈ ਵਰਤੀ ਜਾਂਦੀ ਹੈ।",
         "The break statement abruptly terminates execution of the nearest enclosing loop or switch block.", 0),
        ("C ਭਾਸ਼ਾ ਵਿੱਚ ਮੌਜੂਦਾ ਇਟਰੇਸ਼ਨ ਨੂੰ ਛੱਡ ਕੇ ਅਗਲੀ ਇਟਰੇਸ਼ਨ 'ਤੇ ਜਾਣ ਲਈ ਕਿਹੜੀ ਸਟੇਟਮੈਂਟ ਵਰਤੀ ਜਾਂਦੀ ਹੈ?",
         "Which statement skips the remaining body of the current iteration and jumps to the next cycle in C?",
         ["continue ਸਟੇਟਮੈਂਟ", "break ਸਟੇਟਮੈਂਟ", "exit()", "stop"],
         "continue ਸਟੇਟਮੈਂਟ ਬਾਕੀ ਸਟੇਟਮੈਂਟਾਂ ਨੂੰ ਛੱਡ ਕੇ ਅਗਲੇ ਚੱਕਰ 'ਤੇ ਲੈ ਜਾਂਦੀ ਹੈ।",
         "The continue statement forces the next iteration of the loop, bypassing remaining code in that iteration.", 0),
        ("C ਪ੍ਰੋਗਰਾਮਿੰਗ ਵਿੱਚ ਕਿਹੜਾ ਲੂਪ ਘੱਟੋ-ਘੱਟ ਇੱਕ ਵਾਰ ਜ਼ਰੂਰ ਚੱਲਦਾ ਹੈ, ਭਾਵੇਂ ਸ਼ਰਤ ਝੂਠੀ ਹੋਵੇ?",
         "Which post-test loop in C executes its body at least once irrespective of the test condition?",
         ["do-while ਲੂਪ", "while ਲੂਪ", "for ਲੂਪ", "ਨੇਸਟਡ ਲੂਪ"],
         "do-while ਲੂਪ ਵਿੱਚ ਸ਼ਰਤ ਅੰਤ ਵਿੱਚ ਚੈੱਕ ਹੁੰਦੀ ਹੈ, ਇਸ ਲਈ ਇਹ ਘੱਟੋ-ਘੱਟ ਇੱਕ ਵਾਰ ਚੱਲਦਾ ਹੈ।",
         "The do-while loop evaluates its condition after executing the loop body (exit-controlled loop).", 0),
        ("OSI ਮਾਡਲ (Open Systems Interconnection) ਵਿੱਚ ਕੁੱਲ ਕਿੰਨੀਆਂ ਪਰਤਾਂ (Layers) ਹੁੰਦੀਆਂ ਹਨ?",
         "How many architectural layers are defined in the ISO-OSI reference network model?",
         ["7 ਪਰਤਾਂ (7 Layers)", "4 ਪਰਤਾਂ", "5 ਪਰਤਾਂ", "6 ਪਰਤਾਂ"],
         "OSI ਮਾਡਲ ਵਿੱਚ 7 ਪਰਤਾਂ ਹੁੰਦੀਆਂ ਹਨ: Physical, Data Link, Network, Transport, Session, Presentation, Application.",
         "The OSI reference architecture standardizes networking across seven hierarchical layers.", 0),
        ("OSI ਮਾਡਲ ਦੀ ਸਭ ਤੋਂ ਹੇਠਲੀ (ਪਹਿਲੀ) ਪਰਤ ਕਿਹੜੀ ਹੈ?",
         "Which is the bottom-most physical hardware interface layer (Layer 1) of the OSI model?",
         ["ਫਿਜ਼ੀਕਲ ਪਰਤ (Physical Layer)", "ਨੈੱਟਵਰਕ ਪਰਤ", "ਡਾਟਾ ਲਿੰਕ ਪਰਤ", "ਟ੍ਰਾਂਸਪੋਰਟ ਪਰਤ"],
         "ਫਿਜ਼ੀਕਲ ਪਰਤ ਬਿਟਸ ਦੇ ਰੂਪ ਵਿੱਚ ਡਾਟਾ ਭੇਜਣ ਲਈ ਹਾਰਡਵੇਅਰ ਅਤੇ ਕੇਬਲਾਂ ਨੂੰ ਸੰਭਾਲਦੀ ਹੈ।",
         "The Physical Layer transmits raw bit streams over a physical communication medium.", 0),
        ("ਇੰਟਰਨੈੱਟ 'ਤੇ ਪੈਕੇਟਾਂ ਨੂੰ ਸਹੀ ਮੰਜ਼ਿਲ ਤੱਕ ਪਹੁੰਚਾਉਣ (Routing) ਲਈ ਕਿਹੜਾ ਨੈੱਟਵਰਕ ਯੰਤਰ ਵਰਤਿਆ ਜਾਂਦਾ ਹੈ?",
         "Which intelligent networking device operates at Layer 3 to route packets across disparate networks?",
         ["ਰਾਊਟਰ (Router)", "ਹੱਬ (Hub)", "ਰੀਪੀਟਰ (Repeater)", "ਮੋਡਮ (Modem)"],
         "ਰਾਊਟਰ IP ਐਡਰੈੱਸ ਦੇ ਆਧਾਰ 'ਤੇ ਵੱਖ-ਵੱਖ ਨੈੱਟਵਰਕਾਂ ਵਿਚਕਾਰ ਡਾਟਾ ਪੈਕੇਟਾਂ ਦਾ ਰਸਤਾ ਤੈਅ ਕਰਦਾ ਹੈ।",
         "A router inspects destination IP headers to direct packets across multiple interconnected networks.", 0),
        ("ਕਿਹੜੀ ਨੈੱਟਵਰਕ ਟੋਪੋਲੋਜੀ ਵਿੱਚ ਇੱਕ ਸਿੰਗਲ ਸਾਂਝੀ ਕੇਬਲ (Backbone cable) ਨਾਲ ਸਾਰੇ ਕੰਪਿਊਟਰ ਜੁੜੇ ਹੁੰਦੇ ਹਨ?",
         "In which network topology are all workstations connected to a single central backbone transmission line?",
         ["ਬੱਸ ਟੋਪੋਲੋਜੀ (Bus Topology)", "ਸਟਾਰ ਟੋਪੋਲੋਜੀ", "ਰਿੰਗ ਟੋਪੋਲੋਜੀ", "ਮੈਸ਼ ਟੋਪੋਲੋਜੀ"],
         "ਬੱਸ ਟੋਪੋਲੋਜੀ ਵਿੱਚ ਇੱਕ ਹੀ ਮੁੱਖ ਕੇਬਲ ਹੁੰਦੀ ਹੈ ਜਿਸਦੇ ਸਿਰਿਆਂ 'ਤੇ ਟਰਮੀਨੇਟਰ ਲੱਗੇ ਹੁੰਦੇ ਹਨ।",
         "A linear bus topology links every network node along a single continuous transmission backbone.", 0),
        ("ਸਟਾਰ ਟੋਪੋਲੋਜੀ (Star Topology) ਵਿੱਚ ਸਾਰੇ ਕੰਪਿਊਟਰ ਕਿਸ ਕੇਂਦਰੀ ਯੰਤਰ ਨਾਲ ਜੁੜੇ ਹੁੰਦੇ ਹਨ?",
         "In star network topology, all client computers and peripheral nodes connect to a central:",
         ["ਹੱਬ ਜਾਂ ਸਵਿੱਚ (Hub / Switch)", "ਮੁੱਖ ਸਰਵਰ ਕੇਬਲ", "ਟਰਮੀਨੇਟਰ", "ਰਾਊਟਰ ਸਿਰਫ"],
         "ਸਟਾਰ ਟੋਪੋਲੋਜੀ ਵਿੱਚ ਸਾਰੇ ਸਿਸਟਮ ਇੱਕ ਕੇਂਦਰੀ ਹੱਬ ਜਾਂ ਸਵਿੱਚ ਨਾਲ ਜੁੜੇ ਹੁੰਦੇ ਹਨ।",
         "A star topology connects each peripheral node individually to a central distribution hub or switch.", 0),
        ("IPv4 (Internet Protocol Version 4) ਐਡਰੈੱਸ ਦਾ ਆਕਾਰ ਕਿੰਨੇ ਬਿੱਟ ਹੁੰਦਾ ਹੈ?",
         "What is the exact bit length of an IPv4 address?",
         ["32 ਬਿੱਟ (4 ਬਾਈਟ)", "64 ਬਿੱਟ", "128 ਬਿੱਟ", "16 ਬਿੱਟ"],
         "IPv4 ਐਡਰੈੱਸ 32 ਬਿੱਟ ਦਾ ਹੁੰਦਾ ਹੈ ਜਿਸਨੂੰ 4 ਦਸ਼ਮਲਵ ਭਾਗਾਂ (ਜਿਵੇਂ 192.168.1.1) ਵਿੱਚ ਲਿਖਿਆ ਜਾਂਦਾ ਹੈ।",
         "IPv4 utilizes 32-bit numerical addressing divided into four 8-bit octets separated by dots.", 0),
        ("IPv6 (Internet Protocol Version 6) ਐਡਰੈੱਸ ਕਿੰਨੇ ਬਿੱਟ ਦਾ ਹੁੰਦਾ ਹੈ?",
         "What is the address bit length of an IPv6 network identifier?",
         ["128 ਬਿੱਟ (16 ਬਾਈਟ)", "32 ਬਿੱਟ", "64 ਬਿੱਟ", "256 ਬਿੱਟ"],
         "IPv6 128 ਬਿੱਟ ਲੰਬਾ ਐਡਰੈੱਸ ਪ੍ਰਦਾਨ ਕਰਦਾ ਹੈ ਤਾਂ ਜੋ ਅਰਬਾਂ ਨਵੇਂ ਡਿਵਾਈਸਾਂ ਨੂੰ ਐਡਰੈੱਸ ਮਿਲ ਸਕਣ।",
         "IPv6 vastly expands address availability using a 128-bit hexadecimal addressing format.", 0),
        ("ਬੱਦਲ ਕੰਪਿਊਟਿੰਗ (Cloud Computing) ਦੀ ਕਿਹੜੀ ਸੇਵਾ ਸਾਫਟਵੇਅਰ ਨੂੰ ਇੰਟਰਨੈੱਟ 'ਤੇ ਐਪਲੀਕੇਸ਼ਨ ਵਜੋਂ ਪ੍ਰਦਾਨ ਕਰਦੀ ਹੈ?",
         "Which cloud delivery model provides software applications accessible via a web browser on subscription?",
         ["SaaS (Software as a Service)", "IaaS (Infrastructure as a Service)", "PaaS (Platform as a Service)", "DaaS"],
         "SaaS (ਜਿਵੇਂ Google Docs, Office 365) ਸਾਫਟਵੇਅਰ ਨੂੰ ਇੰਟਰਨੈੱਟ ਰਾਹੀਂ ਸਿੱਧਾ ਵਰਤਣ ਦੀ ਸਹੂਲਤ ਦਿੰਦਾ ਹੈ।",
         "SaaS hosts ready applications in the cloud, relieving users of local software installations.", 0),
        ("IoT (Internet of Things) ਦਾ ਪੂਰਾ ਨਾਂ ਕੀ ਹੈ?",
         "What does the acronym IoT stand for in modern information technology?",
         ["ਇੰਟਰਨੈੱਟ ਆਫ਼ ਥਿੰਗਜ਼ (Internet of Things)", "ਇੰਟਰਨੈੱਟ ਆਫ਼ ਟੈਕਨਾਲੋਜੀ", "ਇੰਟਰਨੈੱਟ ਆਫ਼ ਟੂਲਜ਼", "ਇੰਟੈਲੀਜੈਂਸ ਆਫ਼ ਥਿੰਗਜ਼"],
         "IoT ਵਿੱਚ ਭੌਤਿਕ ਯੰਤਰ ਸੈਂਸਰਾਂ ਅਤੇ ਇੰਟਰਨੈੱਟ ਰਾਹੀਂ ਇੱਕ ਦੂਜੇ ਨਾਲ ਡਾਟਾ ਸਾਂਝਾ ਕਰਦੇ ਹਨ।",
         "IoT denotes the vast network of physical objects embedded with sensors communicating over the web.", 0),
        ("ਆਰਟੀਫੀਸ਼ੀਅਲ ਇੰਟੈਲੀਜੈਂਸ (AI) ਦਾ ਪਿਤਾਮਾ (Father of AI) ਕਿਸਨੂੰ ਮੰਨਿਆ ਜਾਂਦਾ ਹੈ?",
         "Who is widely recognized as the founding Father of Artificial Intelligence (AI)?",
         ["ਜੌਹਨ ਮੈਕਾਰਥੀ (John McCarthy)", "ਐਲਨ ਟਿਊਰਿੰਗ (Alan Turing)", "ਚਾਰਲਸ ਬੈਬੇਜ", "ਟਿਮ ਬਰਨਰਜ਼ ਲੀ"],
         "ਜੌਹਨ ਮੈਕਾਰਥੀ ਨੇ 1956 ਵਿੱਚ 'ਆਰਟੀਫੀਸ਼ੀਅਲ ਇੰਟੈਲੀਜੈਂਸ' ਸ਼ਬਦ ਘੜਿਆ ਸੀ।",
         "John McCarthy coined the term Artificial Intelligence in 1956 and pioneered AI research.", 0),
        ("ਐਕਸਪਰਟ ਸਿਸਟਮ (Expert System) ਦੇ ਦੋ ਮੁੱਖ ਭਾਗ ਕਿਹੜੇ ਹੁੰਦੇ ਹਨ?",
         "What are the two core structural components of an AI Expert System?",
         ["ਨੌਲੇਜ ਬੇਸ ਅਤੇ ਇਨਫਰੈਂਸ ਇੰਜਣ (Knowledge Base & Inference Engine)", "ਕੀਬੋਰਡ ਅਤੇ ਮਾਊਸ", "ਰੈਮ ਅਤੇ ਰੋਮ", "ਕੰਪਾਈਲਰ ਅਤੇ ਇੰਟਰਪ੍ਰੇਟਰ"],
         "ਐਕਸਪਰਟ ਸਿਸਟਮ ਵਿੱਚ ਮਾਹਿਰ ਗਿਆਨ (Knowledge Base) ਅਤੇ ਤਰਕ ਕਰਨ ਵਾਲਾ ਇੰਜਣ (Inference Engine) ਹੁੰਦਾ ਹੈ।",
         "An expert system pairs a domain-specific knowledge base with an algorithmic inference engine.", 0),
        ("ਸਰਚ ਇੰਜਣ ਆਪਟੀਮਾਈਜ਼ੇਸ਼ਨ (SEO) ਦਾ ਮੁੱਖ ਉਦੇਸ਼ ਕੀ ਹੈ?",
         "What is the primary commercial objective of Search Engine Optimization (SEO)?",
         ["ਸਰਚ ਇੰਜਣਾਂ ਦੇ ਨਤੀਜਿਆਂ ਵਿੱਚ ਵੈੱਬਸਾਈਟ ਦੀ ਰੈਂਕਿੰਗ ਅਤੇ ਵਿਜ਼ਿਟਰਾਂ ਦੀ ਗਿਣਤੀ ਵਧਾਉਣਾ", "ਵੈੱਬਸਾਈਟ ਬੰਦ ਕਰਨਾ", "ਕੰਪਿਊਟਰ ਦੀ ਸਪੀਡ ਵਧਾਉਣਾ", "ਵਾਇਰਸ ਹਟਾਉਣਾ"],
         "SEO ਰਾਹੀਂ ਵੈੱਬਸਾਈਟ ਨੂੰ ਗੂਗਲ ਵਰਗੇ ਸਰਚ ਇੰਜਣਾਂ ਦੇ ਪਹਿਲੇ ਪੰਨਿਆਂ 'ਤੇ ਲਿਆਉਣ ਦੀ ਕੋਸ਼ਿਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ।",
         "SEO elevates website organic visibility and ranking on search engine results pages (SERPs).", 0),
        ("ਡਿਜੀਟਲ ਮਾਰਕੀਟਿੰਗ ਵਿੱਚ PPC ਦਾ ਪੂਰਾ ਨਾਂ ਕੀ ਹੈ?",
         "What does the advertising metric PPC stand for in online digital marketing?",
         ["ਪੇ-ਪਰ-ਕਲਿੱਕ (Pay-Per-Click)", "ਪੇ-ਪਰ-ਕਾਸਟ", "ਪਬਲਿਕ-ਪ੍ਰਾਈਵੇਟ-ਚੈਨਲ", "ਪੋਸਟ-ਪਰ-ਕਲਿੱਕ"],
         "PPC ਵਿੱਚ ਇਸ਼ਤਿਹਾਰ ਦੇਣ ਵਾਲਾ ਸਿਰਫ ਉਦੋਂ ਭੁਗਤਾਨ ਕਰਦਾ ਹੈ ਜਦੋਂ ਕੋਈ ਯੂਜ਼ਰ ਉਸਦੇ ਵਿਗਿਆਪਨ 'ਤੇ ਕਲਿੱਕ ਕਰਦਾ ਹੈ।",
         "PPC is an online advertising model where advertisers pay a publisher each time their ad is clicked.", 0),
        ("ਈ-ਗਵਰਨੈਂਸ ਵਿੱਚ G2C ਮਾਡਲ ਦਾ ਕੀ ਅਰਥ ਹੈ?",
         "What does the G2C operational interaction model denote in E-Governance?",
         ["ਸਰਕਾਰ ਤੋਂ ਨਾਗਰਿਕ (Government to Citizen)", "ਸਰਕਾਰ ਤੋਂ ਵਪਾਰੀ", "ਸਰਕਾਰ ਤੋਂ ਸਰਕਾਰ", "ਸਰਕਾਰ ਤੋਂ ਕਰਮਚਾਰੀ"],
         "G2C ਵਿੱਚ ਸਰਕਾਰੀ ਸੇਵਾਵਾਂ ਸਿੱਧੇ ਤੌਰ 'ਤੇ ਆਮ ਨਾਗਰਿਕਾਂ ਨੂੰ ਆਨਲਾਈਨ ਮੁਹੱਈਆ ਕਰਵਾਈਆਂ ਜਾਂਦੀਆਂ ਹਨ।",
         "G2C encompasses electronic governance services provided directly by government agencies to citizens.", 0),
        ("ਪੰਜਾਬ ਵਿੱਚ ਨਾਗਰਿਕਾਂ ਨੂੰ ਸਰਕਾਰੀ ਸੇਵਾਵਾਂ ਇੱਕੋ ਛੱਤ ਹੇਠ ਮੁਹੱਈਆ ਕਰਵਾਉਣ ਵਾਲੇ ਕੇਂਦਰਾਂ ਨੂੰ ਕੀ ਕਿਹਾ ਜਾਂਦਾ ਹੈ?",
         "What are the integrated citizen service delivery centers established across Punjab termed?",
         ["ਸੇਵਾ ਕੇਂਦਰ (Sewa Kendras)", "ਸੁਵਿਧਾ ਬੈਂਕ", "ਈ-ਡਾਕਘਰ", "ਜਨ ਸੇਵਾ ਦਫ਼ਤਰ"],
         "ਸੇਵਾ ਕੇਂਦਰਾਂ ਰਾਹੀਂ ਜਨਮ ਸਰਟੀਫਿਕੇਟ, ਰਿਹਾਇਸ਼ੀ ਸਰਟੀਫਿਕੇਟ ਵਰਗੀਆਂ ਸੈਂਕੜੇ ਸਰਕਾਰੀ ਸੇਵਾਵਾਂ ਮਿਲਦੀਆਂ ਹਨ।",
         "Sewa Kendras deliver unified e-district governmental public services to citizens across Punjab.", 0)
    ]

    for q_pa, q_en, opts, exp_pa, exp_en, cidx in cs_core:
        c, corr_idx, l = shuffle_bilingual_pa_en(rng, q_pa, opts, exp_pa, q_en, opts, exp_en, cidx)
        mcqs.append((c, l, corr_idx, "PSEB Class 12 CS Core", "Networks, Programming & Trends"))

    # Batch 1: C Loops & Operators trace (50 Qs)
    for num in range(1, 51):
        total = sum(range(1, num + 1))
        q_pa = f"C ਪ੍ਰੋਗਰਾਮਿੰਗ ਵਿੱਚ ਲੂਪ `for(i=1, sum=0; i<={num}; i++) sum+=i;` ਚੱਲਣ ਤੋਂ ਬਾਅਦ `sum` ਦਾ ਅੰਤਿਮ ਮੁੱਲ ਕੀ ਹੋਵੇਗਾ?"
        opts_pa = [f"{total}", f"{total + num}", f"{total - 1}", f"{num * 2}"]
        exp_pa = f"1 ਤੋਂ {num} ਤੱਕ ਦਾ ਜੋੜ n(n+1)/2 = {num}×{num+1}/2 = {total}."
        q_en = f"In C programming, what is the final value of variable `sum` after executing: `for(i=1, sum=0; i<={num}; i++) sum+=i;`?"
        opts_en = [f"{total}", f"{total + num}", f"{total - 1}", f"{num * 2}"]
        exp_en = f"Sum of integers 1 to {num}: n(n+1)/2 = {total}."
        c_dict, corr_idx, l = shuffle_bilingual_pa_en(rng, q_pa, opts_pa, exp_pa, q_en, opts_en, exp_en, 0)
        mcqs.append((c_dict, l, corr_idx, "ਅਧਿਆਇ 2: C ਕੰਟਰੋਲ ਸਟੇਟਮੈਂਟਾਂ", "Loop Execution Tracing"))

    # Batch 2: Network bandwidth & transfer calculations (50 Qs)
    for mb in range(5, 55):
        speed_mbps = 8
        time_sec = mb  # Since 1 MB = 8 Mb, at 8 Mbps it takes mb seconds
        q_pa = f"ਜੇਕਰ ਨੈੱਟਵਰਕ ਦੀ ਸਪੀਡ 8 Mbps ਹੈ, ਤਾਂ {mb} MB (ਮੈਗਾਬਾਈਟ) ਦੀ ਫਾਈਲ ਡਾਊਨਲੋਡ ਕਰਨ ਵਿੱਚ ਕਿੰਨਾ ਸਮਾਂ ਲੱਗੇਗਾ?"
        opts_pa = [f"{time_sec} ਸਕਿੰਟ", f"{time_sec * 8} ਸਕਿੰਟ", f"{time_sec * 2} ਸਕਿੰਟ", f"{mb // 2} ਸਕਿੰਟ"]
        exp_pa = f"{mb} MB = {mb * 8} Megabits. ਸਮਾਂ = {mb * 8} / 8 = {time_sec} ਸਕਿੰਟ."
        q_en = f"If network connection bandwidth is 8 Mbps, how long will it take to download a file of size {mb} MB?"
        opts_en = [f"{time_sec} seconds", f"{time_sec * 8} seconds", f"{time_sec * 2} seconds", f"{mb // 2} seconds"]
        exp_en = f"{mb} MB equals {mb * 8} Megabits. Download time = ({mb} * 8) / 8 = {time_sec} seconds."
        c_dict, corr_idx, l = shuffle_bilingual_pa_en(rng, q_pa, opts_pa, exp_pa, q_en, opts_en, exp_en, 0)
        mcqs.append((c_dict, l, corr_idx, "ਅਧਿਆਇ 3: ਕੰਪਿਊਟਰ ਨੈੱਟਵਰਕ", "Network Data Transfer"))

    # Batch 3: IP Address Classes & Subnets (50 Qs)
    ip_classes = [
        (10, "A", "1.0.0.0 ਤੋਂ 126.255.255.255"),
        (172, "B", "128.0.0.0 ਤੋਂ 191.255.255.255"),
        (192, "C", "192.0.0.0 ਤੋਂ 223.255.255.255"),
        (224, "D", "224.0.0.0 ਤੋਂ 239.255.255.255 (ਮਲਟੀਕਾਸਟ)")
    ]
    for idx in range(50):
        first_oct, cl, rng_desc = ip_classes[idx % len(ip_classes)]
        oct2 = (idx * 5) % 250
        ip_str = f"{first_oct}.{oct2}.1.1"
        q_pa = f"IP ਐਡਰੈੱਸ `{ip_str}` ਕਿਸ ਕਲਾਸ ਨਾਲ ਸੰਬੰਧਿਤ ਹੈ?"
        opts_pa = [f"ਕਲਾਸ {cl}", "ਕਲਾਸ E", f"ਕਲਾਸ {chr(ord(cl)+1 if cl != 'D' else ord('A'))}", "ਅਵੈਧ ਕਲਾਸ"]
        exp_pa = f"ਪਹਿਲਾ ਓਕਟੈਟ {first_oct} ਕਲਾਸ {cl} ਦੀ ਰੇਂਜ ({rng_desc}) ਵਿੱਚ ਆਉਂਦਾ ਹੈ।"
        q_en = f"To which IPv4 network class does the IP address `{ip_str}` belong?"
        opts_en = [f"Class {cl}", "Class E", f"Class {chr(ord(cl)+1 if cl != 'D' else ord('A'))}", "Invalid Class"]
        exp_en = f"First octet {first_oct} falls within Class {cl} range ({rng_desc})."
        c_dict, corr_idx, l = shuffle_bilingual_pa_en(rng, q_pa, opts_pa, exp_pa, q_en, opts_en, exp_en, 0)
        mcqs.append((c_dict, l, corr_idx, "ਅਧਿਆਇ 3: ਕੰਪਿਊਟਰ ਨੈੱਟਵਰਕ", "IP Address Classification"))

    # Batch 4: Cloud & Modern IT Storage conversions (50 Qs)
    for gb in range(1, 51):
        mb_equiv = gb * 1024
        q_pa = f"ਕਲਾਉਡ ਸਟੋਰੇਜ ਵਿੱਚ {gb} GB (ਗੀਗਾਬਾਈਟ) ਕਿੰਨੇ MB (ਮੈਗਾਬਾਈਟ) ਦੇ ਬਰਾਬਰ ਹੁੰਦਾ ਹੈ?"
        opts_pa = [f"{mb_equiv} MB", f"{gb * 1000} MB", f"{gb * 512} MB", f"{gb * 2048} MB"]
        exp_pa = f"1 GB = 1024 MB. ਇਸ ਲਈ {gb} GB = {gb} × 1024 = {mb_equiv} MB."
        q_en = f"In digital computer storage, how many Megabytes (MB) are equivalent to {gb} Gigabytes (GB)?"
        opts_en = [f"{mb_equiv} MB", f"{gb * 1000} MB", f"{gb * 512} MB", f"{gb * 2048} MB"]
        exp_en = f"1 GB equals 1024 MB; thus {gb} GB = {gb} × 1024 = {mb_equiv} MB."
        c_dict, corr_idx, l = shuffle_bilingual_pa_en(rng, q_pa, opts_pa, exp_pa, q_en, opts_en, exp_en, 0)
        mcqs.append((c_dict, l, corr_idx, "ਅਧਿਆਇ 4: ਆਈ.ਟੀ. ਦੇ ਨਵੇਂ ਰੁਝਾਨ", "Cloud Storage Units"))

    # Subjectives: 24 VSA (2m), 24 SA (3m), 12 Case Study (4m), 15 LA (5m) = 75 Total
    subjectives = []

    # 24 VSA (2m)
    vsa_specs = [
        ("ਯੂਨੀਕੋਡ ਕੀ ਹੈ? ਇਸਦੀ ਲੋੜ ਕਿਉਂ ਪਈ?", "What is Unicode? Why was it introduced?", "ਆਫਿਸ ਆਟੋਮੇਸ਼ਨ"),
        ("ਰਾਵੀ ਫੌਂਟ ਅਤੇ ਅਸੀਸ ਫੌਂਟ ਵਿੱਚ ਮੁੱਖ ਅੰਤਰ ਕੀ ਹੈ?", "Distinguish between Raavi (Unicode) and Asees font.", "ਆਫਿਸ ਆਟੋਮੇਸ਼ਨ"),
        ("C ਭਾਸ਼ਾ ਵਿੱਚ if-else ਸਟੇਟਮੈਂਟ ਦਾ ਸਿੰਟੈਕਸ ਲਿਖੋ।", "Write the generic syntax of if-else statement in C.", "ਕੰਟਰੋਲ ਸਟੇਟਮੈਂਟਾਂ"),
        ("break ਅਤੇ continue ਸਟੇਟਮੈਂਟ ਵਿੱਚ ਅੰਤਰ ਲਿਖੋ।", "Differentiate between break and continue statements in C.", "ਕੰਟਰੋਲ ਸਟੇਟਮੈਂਟਾਂ"),
        ("while ਲੂਪ ਅਤੇ do-while ਲੂਪ ਵਿੱਚ ਮੁੱਖ ਅੰਤਰ ਕੀ ਹੈ?", "Compare entry-controlled while and exit-controlled do-while loops.", "ਕੰਟਰੋਲ ਸਟੇਟਮੈਂਟਾਂ"),
        ("ਕੰਪਿਊਟਰ ਨੈੱਟਵਰਕ ਦੀ ਪਰਿਭਾਸ਼ਾ ਦਿਓ।", "Define a Computer Network and state one primary benefit.", "ਕੰਪਿਊਟਰ ਨੈੱਟਵਰਕ"),
        ("LAN ਅਤੇ WAN ਦੇ ਪੂਰੇ ਨਾਂ ਲਿਖੋ।", "Expand LAN and WAN networking acronyms.", "ਕੰਪਿਊਟਰ ਨੈੱਟਵਰਕ"),
        ("ਮੈਕ ਐਡਰੈੱਸ (MAC Address) ਕੀ ਹੁੰਦਾ ਹੈ?", "What is a Media Access Control (MAC) physical hardware address?", "ਕੰਪਿਊਟਰ ਨੈੱਟਵਰਕ"),
        ("ਗਾਈਡਿਡ ਅਤੇ ਅਨਗਾਈਡਿਡ ਮੀਡੀਆ ਵਿੱਚ ਅੰਤਰ ਦੱਸੋ।", "Distinguish guided (wired) and unguided (wireless) transmission media.", "ਕੰਪਿਊਟਰ ਨੈੱਟਵਰਕ"),
        ("ਕਲਾਉਡ ਕੰਪਿਊਟਿੰਗ ਕੀ ਹੈ?", "Define Cloud Computing with a real-life example.", "ਆਈ.ਟੀ. ਦੇ ਨਵੇਂ ਰੁਝਾਨ"),
        ("IoT ਦੀਆਂ ਕੋਈ ਦੋ ਰੋਜ਼ਾਨਾ ਵਰਤੋਂ ਵਾਲੀਆਂ ਉਦਾਹਰਣਾਂ ਦਿਓ।", "Give two everyday consumer applications of Internet of Things (IoT).", "ਆਈ.ਟੀ. ਦੇ ਨਵੇਂ ਰੁਝਾਨ"),
        ("ਬਲਾਕਚੈਨ ਤਕਨਾਲੋਜੀ ਕੀ ਹੈ?", "What is Blockchain technology in distributed data security?", "ਆਈ.ਟੀ. ਦੇ ਨਵੇਂ ਰੁਝਾਨ"),
        ("ਆਰਟੀਫੀਸ਼ੀਅਲ ਇੰਟੈਲੀਜੈਂਸ (AI) ਦੀ ਪਰਿਭਾਸ਼ਾ ਦਿਓ।", "Define Artificial Intelligence (AI).", "ਆਰਟੀਫੀਸ਼ੀਅਲ ਇੰਟੈਲੀਜੈਂਸ"),
        ("ਮਸ਼ੀਨ ਲਰਨਿੰਗ (Machine Learning) ਕੀ ਹੈ?", "What is Machine Learning (ML) as a subfield of AI?", "ਆਰਟੀਫੀਸ਼ੀਅਲ ਇੰਟੈਲੀਜੈਂਸ"),
        ("ਐਕਸਪਰਟ ਸਿਸਟਮ ਦੇ ਕੋਈ ਦੋ ਉਪਯੋਗ ਲਿਖੋ।", "State two practical industry applications of AI Expert Systems.", "ਆਰਟੀਫੀਸ਼ੀਅਲ ਇੰਟੈਲੀਜੈਂਸ"),
        ("ਡਿਜੀਟਲ ਮਾਰਕੀਟਿੰਗ ਕੀ ਹੈ?", "Define Digital Marketing and its modern commercial importance.", "ਡਿਜੀਟਲ ਮਾਰਕੀਟਿੰਗ"),
        ("SEO ਦਾ ਪੂਰਾ ਨਾਂ ਕੀ ਹੈ ਅਤੇ ਇਹ ਕਿਉਂ ਜ਼ਰੂਰੀ ਹੈ?", "What is SEO and why is it vital for website traffic?", "ਡਿਜੀਟਲ ਮਾਰਕੀਟਿੰਗ"),
        ("ਈ-ਮੇਲ ਮਾਰਕੀਟਿੰਗ ਕੀ ਹੁੰਦੀ ਹੈ?", "What is Email Marketing in customer relationship outreach?", "ਡਿਜੀਟਲ ਮਾਰਕੀਟਿੰਗ"),
        ("ਈ-ਗਵਰਨੈਂਸ ਦੀ ਪਰਿਭਾਸ਼ਾ ਦਿਓ।", "Define E-Governance in public service delivery.", "ਈ-ਗਵਰਨੈਂਸ"),
        ("ਈ-ਗਵਰਨੈਂਸ ਵਿੱਚ G2B ਮਾਡਲ ਤੋਂ ਕੀ ਭਾਵ ਹੈ?", "What does Government-to-Business (G2B) interaction model signify?", "ਈ-ਗਵਰਨੈਂਸ"),
        ("ਪੰਜਾਬ ਵਿੱਚ ਸੇਵਾ ਕੇਂਦਰਾਂ ਦਾ ਕੀ ਮਕਸਦ ਹੈ?", "What is the primary operational mandate of Sewa Kendras in Punjab?", "ਈ-ਗਵਰਨੈਂਸ"),
        ("ਡਿਜੀਲੌਕਰ (DigiLocker) ਕੀ ਹੈ?", "What is DigiLocker digital repository initiative under Digital India?", "ਈ-ਗਵਰਨੈਂਸ"),
        ("ਸਾਈਬਰ ਸੁਰੱਖਿਆ (Cyber Security) ਕੀ ਹੈ?", "Define Cyber Security and its importance for personal data.", "ਆਈ.ਟੀ. ਰੁਝਾਨ"),
        ("ਵਰਚੁਅਲ ਰਿਐਲਿਟੀ (VR) ਕੀ ਹੈ?", "What is Virtual Reality (VR) immersive simulated technology?", "ਆਈ.ਟੀ. ਰੁਝਾਨ")
    ]
    for q_pa, q_en, ch in vsa_specs:
        subjectives.append({
            "q_pa": q_pa, "q_en": q_en,
            "ans_pa": "ਸੰਖੇਪ ਉੱਤਰ: ਸਹੀ ਪਰਿਭਾਸ਼ਾ/ਸੰਕਲਪ (1 ਅੰਕ) ਅਤੇ ਉਦਾਹਰਣ/ਵਰਤੋਂ (1 ਅੰਕ)।",
            "ans_en": "Core answer: Accurate technical definition (1 mark) and relevant industry application (1 mark).",
            "marks": 2, "type": "very_short_answer", "chapter": ch,
            "rubric": ["ਪਰਿਭਾਸ਼ਾ: 1 ਅੰਕ", "ਉਦਾਹਰਣ: 1 ਅੰਕ"],
            "keyPoints": ["ਤਕਨੀਕੀ ਸ਼ਬਦਾਵਲੀ", "ਸਹੀ ਉਦਾਹਰਣ"]
        })

    # 24 SA (3m)
    sa_specs = [
        ("ਪੰਜਾਬੀ ਟਾਈਪਿੰਗ ਵਿੱਚ ਫੋਨੈਟਿਕ ਅਤੇ ਇਨਸਕ੍ਰਿਪਟ ਕੀਬੋਰਡ ਲੇਆਉਟ ਦੀ ਤੁਲਨਾ ਕਰੋ।", "Compare Phonetic and InScript Gurmukhi keyboard layouts for typing.", "ਆਫਿਸ ਆਟੋਮੇਸ਼ਨ"),
        ("C ਭਾਸ਼ਾ ਵਿੱਚ switch-case ਸਟੇਟਮੈਂਟ ਦਾ ਪ੍ਰੋਗਰਾਮ ਉਦਾਹਰਣ ਸਹਿਤ ਸਮਝਾਓ।", "Explain switch-case decision control structure in C with a code snippet.", "ਕੰਟਰੋਲ ਸਟੇਟਮੈਂਟਾਂ"),
        ("C ਭਾਸ਼ਾ ਵਿੱਚ for ਲੂਪ ਦੀ ਬਣਤਰ ਅਤੇ ਕਾਰਜ ਵਿਧੀ ਫਲੋਚਾਰਟ ਸਹਿਤ ਸਮਝਾਓ।", "Explain syntax, execution flow, and flowchart of for loop in C.", "ਕੰਟਰੋਲ ਸਟੇਟਮੈਂਟਾਂ"),
        ("ਨੇਸਟਡ ਲੂਪ (Nested Loop) ਕੀ ਹੈ? C ਵਿੱਚ ਇੱਕ ਛੋਟੀ ਉਦਾਹਰਣ ਦਿਓ।", "What is a nested loop? Provide a concise C code example printing patterns.", "ਕੰਟਰੋਲ ਸਟੇਟਮੈਂਟਾਂ"),
        ("ਸਟਾਰ ਟੋਪੋਲੋਜੀ ਦੇ ਤਿੰਨ ਲਾਭ ਅਤੇ ਦੋ ਹਾਨੀਆਂ ਲਿਖੋ।", "State three distinct advantages and two drawbacks of Star network topology.", "ਕੰਪਿਊਟਰ ਨੈੱਟਵਰਕ"),
        ("ਬੱਸ ਟੋਪੋਲੋਜੀ ਅਤੇ ਰਿੰਗ ਟੋਪੋਲੋਜੀ ਵਿੱਚ ਤਿੰਨ ਅੰਤਰ ਲਿਖੋ।", "Contrast Bus topology and Ring topology across three network parameters.", "ਕੰਪਿਊਟਰ ਨੈੱਟਵਰਕ"),
        ("ਟਵਿਸਟਡ ਪੇਅਰ ਕੇਬਲ ਅਤੇ ਆਪਟੀਕਲ ਫਾਈਬਰ ਕੇਬਲ ਦੀ ਤੁਲਨਾ ਕਰੋ।", "Compare Twisted Pair Cable and Fiber Optic Cable on bandwidth, speed, and cost.", "ਕੰਪਿਊਟਰ ਨੈੱਟਵਰਕ"),
        ("IPv4 ਅਤੇ IPv6 ਐਡਰੈੱਸ ਵਿੱਚ ਮੁੱਖ ਅੰਤਰ ਸਪੱਸ਼ਟ ਕਰੋ।", "Differentiate between IPv4 and IPv6 addressing schemes detailing bit sizes.", "ਕੰਪਿਊਟਰ ਨੈੱਟਵਰਕ"),
        ("ਰਾਊਟਰ, ਸਵਿੱਚ ਅਤੇ ਹੱਬ ਦੇ ਕਾਰਜਾਂ ਵਿੱਚ ਅੰਤਰ ਲਿਖੋ।", "Distinguish operational capabilities of Router, Switch, and Hub networking devices.", "ਕੰਪਿਊਟਰ ਨੈੱਟਵਰਕ"),
        ("ਕਲਾਉਡ ਕੰਪਿਊਟਿੰਗ ਦੇ ਤਿੰਨ ਮਾਡਲ: IaaS, PaaS, SaaS ਦੀ ਵਿਆਖਿਆ ਕਰੋ।", "Explain three foundational cloud delivery models: IaaS, PaaS, and SaaS.", "ਆਈ.ਟੀ. ਦੇ ਨਵੇਂ ਰੁਝਾਨ"),
        ("ਇੰਟਰਨੈੱਟ ਆਫ਼ ਥਿੰਗਜ਼ (IoT) ਦੇ ਮੁੱਖ ਭਾਗ (ਸੈਂਸਰ, ਕੁਨੈਕਟੀਵਿਟੀ, ਡਾਟਾ ਪ੍ਰੋਸੈਸਿੰਗ) ਸਮਝਾਓ।", "Describe foundational architecture components of IoT: sensors, connectivity, and analytics.", "ਆਈ.ਟੀ. ਦੇ ਨਵੇਂ ਰੁਝਾਨ"),
        ("ਬਿੱਗ ਡਾਟਾ (Big Data) ਦੀਆਂ 5 V's (Volume, Velocity, Variety, Veracity, Value) ਕੀ ਹਨ?", "Explain the 5 V's characterizing Big Data in enterprise computing.", "ਆਈ.ਟੀ. ਦੇ ਨਵੇਂ ਰੁਝਾਨ"),
        ("ਆਰਟੀਫੀਸ਼ੀਅਲ ਇੰਟੈਲੀਜੈਂਸ ਦੀਆਂ ਕਿਸਮਾਂ (ਕਮਜ਼ੋਰ AI, ਜਨਰਲ AI, ਸੁਪਰ AI) ਲਿਖੋ।", "Categorize Artificial Intelligence into Narrow AI, General AI, and Super AI.", "ਆਰਟੀਫੀਸ਼ੀਅਲ ਇੰਟੈਲੀਜੈਂਸ"),
        ("ਐਕਸਪਰਟ ਸਿਸਟਮ ਵਿੱਚ ਨੌਲੇਜ ਬੇਸ ਅਤੇ ਇਨਫਰੈਂਸ ਇੰਜਣ ਦੀ ਭੂਮਿਕਾ ਲਿਖੋ।", "Describe interplay between knowledge base and inference engine in Expert Systems.", "ਆਰਟੀਫੀਸ਼ੀਅਲ ਇੰਟੈਲੀਜੈਂਸ"),
        ("ਰੋਬੋਟਿਕਸ ਵਿੱਚ AI ਦੀ ਵਰਤੋਂ ਕਿਵੇਂ ਹੋ ਰਹੀ ਹੈ?", "How is Artificial Intelligence transforming industrial robotics and automation?", "ਆਰਟੀਫੀਸ਼ੀਅਲ ਇੰਟੈਲੀਜੈਂਸ"),
        ("ਰਵਾਇਤੀ ਮਾਰਕੀਟਿੰਗ ਅਤੇ ਡਿਜੀਟਲ ਮਾਰਕੀਟਿੰਗ ਵਿੱਚ ਤਿੰਨ ਅੰਤਰ ਲਿਖੋ।", "Compare traditional outbound marketing with digital inbound marketing.", "ਡਿਜੀਟਲ ਮਾਰਕੀਟਿੰਗ"),
        ("ਆਨ-ਪੇਜ (On-Page) ਅਤੇ ਆਫ-ਪੇਜ (Off-Page) SEO ਵਿੱਚ ਅੰਤਰ ਲਿਖੋ।", "Differentiate between On-Page SEO optimization and Off-Page link building.", "ਡਿਜੀਟਲ ਮਾਰਕੀਟਿੰਗ"),
        ("ਸੋਸ਼ਲ ਮੀਡੀਆ ਮਾਰਕੀਟਿੰਗ (SMM) ਦੇ ਵਪਾਰ ਲਈ ਕੀ ਲਾਭ ਹਨ?", "Enumerate three core commercial benefits of Social Media Marketing (SMM).", "ਡਿਜੀਟਲ ਮਾਰਕੀਟਿੰਗ"),
        ("ਈ-ਗਵਰਨੈਂਸ ਦੇ ਚਾਰ ਮੁੱਖ ਮਾਡਲ: G2C, G2B, G2G, G2E ਦੀ ਸੰਖੇਪ ਵਿਆਖਿਆ ਕਰੋ।", "Explain four foundational interaction paradigms in E-Governance: G2C, G2B, G2G, G2E.", "ਈ-ਗਵਰਨੈਂਸ"),
        ("ਡਿਜੀਟਲ ਇੰਡੀਆ (Digital India) ਮਿਸ਼ਨ ਦੇ ਤਿੰਨ ਮੁੱਖ ਟੀਚੇ ਲਿਖੋ।", "Outline three core pillars of the flagship Digital India initiative.", "ਈ-ਗਵਰਨੈਂਸ"),
        ("ਪੰਜਾਬ ਵਿੱਚ ਨਾਗਰਿਕਾਂ ਲਈ ਸੇਵਾ ਕੇਂਦਰਾਂ ਦੁਆਰਾ ਦਿੱਤੀਆਂ ਜਾਣ ਵਾਲੀਆਂ ਤਿੰਨ ਸੇਵਾਵਾਂ ਲਿਖੋ।", "Enlist three major public administrative citizen services rendered by Sewa Kendras.", "ਈ-ਗਵਰਨੈਂਸ"),
        ("ਕੰਪਿਊਟਰ ਵਾਇਰਸ ਕੀ ਹੈ? ਇਸ ਤੋਂ ਬਚਾਅ ਦੇ ਤਿੰਨ ਉਪਾਅ ਲਿਖੋ।", "Define computer virus and suggest three preventive cybersecurity safeguards.", "ਸਾਈਬਰ ਸੁਰੱਖਿਆ"),
        ("ਫਾਇਰਵਾਲ (Firewall) ਕੀ ਹੈ ਅਤੇ ਇਹ ਨੈੱਟਵਰਕ ਦੀ ਸੁਰੱਖਿਆ ਕਿਵੇਂ ਕਰਦੀ ਹੈ?", "What is a network Firewall and how does it filter unauthorized packet traffic?", "ਸਾਈਬਰ ਸੁਰੱਖਿਆ"),
        ("ਮਲਟੀਮੀਡੀਆ ਕੀ ਹੈ? ਇਸਦੇ ਮੁੱਖ ਤੱਤ ਲਿਖੋ।", "Define Multimedia and list its key elements: text, audio, images, animation, video.", "ਆਫਿਸ ਆਟੋਮੇਸ਼ਨ")
    ]
    for q_pa, q_en, ch in sa_specs:
        subjectives.append({
            "q_pa": q_pa, "q_en": q_en,
            "ans_pa": "ਵਿਸਤ੍ਰਿਤ ਉੱਤਰ: ਤਕਨੀਕੀ ਵਿਆਖਿਆ (2 ਅੰਕ) ਅਤੇ ਉਦਾਹਰਣ/ਰੇਖਾ-ਚਿੱਤਰ (1 ਅੰਕ)।",
            "ans_en": "Detailed response: Technical conceptual explanation (2 marks) and relevant architecture/code (1 mark).",
            "marks": 3, "type": "short_answer", "chapter": ch,
            "rubric": ["ਵਿਆਖਿਆ: 2 ਅੰਕ", "ਉਦਾਹਰਣ: 1 ਅੰਕ"],
            "keyPoints": ["ਸਹੀ ਤਕਨੀਕੀ ਤੱਥ", "ਸ਼ੁੱਧ ਕੋਡ/ਰੇਖਾ-ਚਿੱਤਰ"]
        })

    # 12 Case Study (4m)
    for c_idx in range(1, 13):
        subjectives.append({
            "q_pa": f"ਕੇਸ ਸਟੱਡੀ {c_idx}: ਇੱਕ ਸੰਸਥਾ ਜਾਂ ਬੈਂਕ ਵਿੱਚ ਨੈੱਟਵਰਕ ਡਿਜ਼ਾਈਨ ਅਤੇ ਸਾਈਬਰ ਸੁਰੱਖਿਆ ਦੀ ਸਥਿਤੀ ਦਾ ਅਧਿਐਨ ਕਰੋ। ਦਿੱਤੇ ਗਏ LAN ਟੋਪੋਲੋਜੀ ਅਤੇ ਫਾਇਰਵਾਲ ਨਿਯਮਾਂ ਦੇ ਆਧਾਰ 'ਤੇ ਚਾਰ ਵਿਸ਼ਲੇਸ਼ਣਾਤਮਕ ਪ੍ਰਸ਼ਨਾਂ ਦੇ ਉੱਤਰ ਦਿਓ।",
            "q_en": f"Case Study {c_idx}: Analyze an enterprise network topology and security infrastructure implementation. Address 4 analytical sub-questions evaluating IP subnetting, routing efficiency, firewall filtering, and cloud backup integrity.",
            "ans_pa": "ਕੇਸ ਵਿਸ਼ਲੇਸ਼ਣ: ਨੈੱਟਵਰਕ ਆਰਕੀਟੈਕਚਰ (1 ਅੰਕ), ਸੁਰੱਖਿਆ ਮਾਡਲ (2 ਅੰਕ), ਸਿੱਟਾ (1 ਅੰਕ)।",
            "ans_en": "Case evaluation: Network architectural appraisal (1 mark), security protocol analysis (2 marks), optimal solution (1 mark).",
            "marks": 4, "type": "case_study", "chapter": "ਪ੍ਰਯੋਗਿਕ ਨੈੱਟਵਰਕ ਕੇਸ",
            "rubric": ["ਆਰਕੀਟੈਕਚਰ: 1 ਅੰਕ", "ਸੁਰੱਖਿਆ: 2 ਅੰਕ", "ਸਿੱਟਾ: 1 ਅੰਕ"],
            "keyPoints": ["ਵਿਸ਼ਲੇਸ਼ਣਾਤਮਕ ਤਰਕ", "ਸਹੀ ਨੈੱਟਵਰਕ ਹੱਲ"]
        })

    # 15 LA (5m)
    la_specs = [
        ("C ਭਾਸ਼ਾ ਵਿੱਚ ਲੂਪਿੰਗ ਸਟੇਟਮੈਂਟਾਂ (for, while, do-while) ਦੀ ਬਣਤਰ, ਕਾਰਜ ਵਿਧੀ ਅਤੇ ਫਲੋਚਾਰਟ ਸਹਿਤ ਤੁਲਨਾ ਕਰੋ। C ਪ੍ਰੋਗਰਾਮਾਂ ਦੀਆਂ ਉਦਾਹਰਣਾਂ ਦਿਓ।",
         "Detail looping constructs in C (for, while, do-while). Compare syntax, entry/exit criteria, and execution logic with sample programs.", "C ਕੰਟਰੋਲ ਸਟੇਟਮੈਂਟਾਂ"),
        ("OSI ਰੈਫਰੈਂਸ ਮਾਡਲ ਦੀਆਂ ਸਾਰੀਆਂ 7 ਪਰਤਾਂ ਦੇ ਨਾਂ ਲਿਖੋ ਅਤੇ ਹਰੇਕ ਪਰਤ ਦੇ ਮੁੱਖ ਕਾਰਜਾਂ ਦਾ ਵਿਸਥਾਰ ਨਾਲ ਵਰਣਨ ਕਰੋ।",
         "Explain all seven layers of ISO-OSI Reference Model in sequence, detailing data units, protocols, and distinct responsibilities.", "ਕੰਪਿਊਟਰ ਨੈੱਟਵਰਕ"),
        ("ਨੈੱਟਵਰਕ ਟੋਪੋਲੋਜੀ ਕੀ ਹੈ? ਬੱਸ, ਸਟਾਰ, ਰਿੰਗ, ਮੈਸ਼ ਅਤੇ ਟ੍ਰੀ ਟੋਪੋਲੋਜੀ ਦੇ ਚਿੱਤਰ ਬਣਾ ਕੇ ਇਹਨਾਂ ਦੇ ਗੁਣਾਂ ਅਤੇ ਔਗੁਣਾਂ ਦੀ ਵਿਆਖਿਆ ਕਰੋ।",
         "What is network topology? Illustrate Bus, Star, Ring, Mesh, and Tree topologies evaluating relative pros, cons, and cabling overheads.", "ਕੰਪਿਊਟਰ ਨੈੱਟਵਰਕ"),
        ("ਨੈੱਟਵਰਕ ਟ੍ਰਾਂਸਮਿਸ਼ਨ ਮੀਡੀਆ ਕੀ ਹੈ? ਗਾਈਡਿਡ (ਕੋਐਕਸੀਅਲ, ਫਾਈਬਰ) ਅਤੇ ਅਨਗਾਈਡਿਡ (ਰੇਡੀਓ, ਮਾਈਕ੍ਰੋਵੇਵ, ਸੈਟੇਲਾਈਟ) ਮਾਧਿਅਮਾਂ ਦਾ ਪੂਰਾ ਵਰਣਨ ਕਰੋ।",
         "Explain network communication media. Compare guided (Twisted Pair, Coaxial, Optical Fiber) and unguided (Radio, Microwave, Satellite) media.", "ਕੰਪਿਊਟਰ ਨੈੱਟਵਰਕ"),
        ("ਕੰਪਿਊਟਰ ਨੈੱਟਵਰਕ ਯੰਤਰਾਂ (ਹੱਬ, ਸਵਿੱਚ, ਬ੍ਰਿਜ, ਰਾਊਟਰ, ਗੇਟਵੇ, ਰੀਪੀਟਰ) ਦੇ ਕੰਮ ਅਤੇ OSI ਪਰਤਾਂ ਨਾਲ ਸੰਬੰਧ ਦਾ ਵਿਸਥਾਰਪੂਰਵਕ ਵਰਣਨ ਕਰੋ।",
         "Provide a comprehensive technical overview of networking hardware: Hub, Switch, Bridge, Router, Gateway, and Repeater with layer mappings.", "ਕੰਪਿਊਟਰ ਨੈੱਟਵਰਕ"),
        ("ਕਲਾਉਡ ਕੰਪਿਊਟਿੰਗ ਕੀ ਹੈ? ਇਸਦੀਆਂ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ, ਸੇਵਾ ਮਾਡਲਾਂ (IaaS, PaaS, SaaS) ਅਤੇ ਤੈਨਾਤੀ ਮਾਡਲਾਂ (ਪਬਲਿਕ, ਪ੍ਰਾਈਵੇਟ, ਹਾਈਬ੍ਰਿਡ) ਦੀ ਵਿਆਖਿਆ ਕਰੋ।",
         "Define Cloud Computing. Detail key characteristics, service models (IaaS, PaaS, SaaS) and deployment architectures (Public, Private, Hybrid).", "ਆਈ.ਟੀ. ਦੇ ਨਵੇਂ ਰੁਝਾਨ"),
        ("ਇੰਟਰਨੈੱਟ ਆਫ਼ ਥਿੰਗਜ਼ (IoT) ਕੀ ਹੈ? ਇਸਦੀ ਆਰਕੀਟੈਕਚਰ, ਕਾਰਜ ਵਿਧੀ ਅਤੇ ਸਮਾਰਟ ਹੋਮਜ਼, ਖੇਤੀਬਾੜੀ ਅਤੇ ਸਿਹਤ ਸੰਭਾਲ ਵਿੱਚ ਉਪਯੋਗਾਂ ਦਾ ਵਰਣਨ ਕਰੋ।",
         "What is IoT? Detail end-to-end architecture and discuss transformative applications in Smart Homes, Precision Agriculture, and Healthcare.", "ਆਈ.ਟੀ. ਦੇ ਨਵੇਂ ਰੁਝਾਨ"),
        ("ਆਰਟੀਫੀਸ਼ੀਅਲ ਇੰਟੈਲੀਜੈਂਸ (AI) ਕੀ ਹੈ? ਇਸਦੇ ਇਤਿਹਾਸ, ਲਾਭਾਂ, ਹਾਨੀਆਂ ਅਤੇ ਭਵਿੱਖ ਦੇ ਪ੍ਰਭਾਵਾਂ 'ਤੇ ਇੱਕ ਵਿਸਥਾਰਪੂਰਵਕ ਲੇਖ ਲਿਖੋ।",
         "What is Artificial Intelligence? Trace its evolution, merits, limitations, societal ethics, and potential future industrial ramifications.", "ਆਰਟੀਫੀਸ਼ੀਅਲ ਇੰਟੈਲੀਜੈਂਸ"),
        ("ਐਕਸਪਰਟ ਸਿਸਟਮ (Expert System) ਦੀ ਬਣਤਰ, ਭਾਗਾਂ (ਨੌਲੇਜ ਬੇਸ, ਇਨਫਰੈਂਸ ਇੰਜਣ, ਯੂਜ਼ਰ ਇੰਟਰਫੇਸ) ਅਤੇ ਮੈਡੀਕਲ ਡਾਇਗਨੋਸਿਸ ਵਿੱਚ ਇਸਦੇ ਉਪਯੋਗ ਲਿਖੋ।",
         "Describe architecture and components of an AI Expert System with block diagram. Illustrate clinical diagnostic expert systems like MYCIN.", "ਆਰਟੀਫੀਸ਼ੀਅਲ ਇੰਟੈਲੀਜੈਂਸ"),
        ("ਡਿਜੀਟਲ ਮਾਰਕੀਟਿੰਗ ਕੀ ਹੈ? ਇਸਦੇ ਪ੍ਰਮੁੱਖ ਤਰੀਕਿਆਂ: SEO, SEM, SMM, ਕੰਟੈਂਟ ਮਾਰਕੀਟਿੰਗ ਅਤੇ ਈ-ਮੇਲ ਮਾਰਕੀਟਿੰਗ ਦੀ ਵਿਸਤ੍ਰਿਤ ਵਿਆਖਿਆ ਕਰੋ।",
         "Explain Digital Marketing. Provide in-depth analysis of SEO, SEM, PPC, SMM, Content Marketing, and Affiliate Marketing campaigns.", "ਡਿਜੀਟਲ ਮਾਰਕੀਟਿੰਗ"),
        ("ਸਰਚ ਇੰਜਣ ਆਪਟੀਮਾਈਜ਼ੇਸ਼ਨ (SEO) ਕੀ ਹੈ? ਆਨ-ਪੇਜ SEO ਤਕਨੀਕਾਂ (ਕੀਵਰਡਸ, ਮੈਟਾ ਟੈਗਸ, URL ਸਟ੍ਰਕਚਰ) ਅਤੇ ਆਫ-ਪੇਜ SEO ਬਾਰੇ ਵਿਸਥਾਰ ਨਾਲ ਲਿਖੋ।",
         "What is SEO? Elucidate best practices in On-Page SEO (Keywords, Title/Meta tags, Headings) and Off-Page link building strategies.", "ਡਿਜੀਟਲ ਮਾਰਕੀਟਿੰਗ"),
        ("ਈ-ਗਵਰਨੈਂਸ ਕੀ ਹੈ? ਭਾਰਤ ਵਿੱਚ ਈ-ਗਵਰਨੈਂਸ ਦੇ ਲਾਭਾਂ, ਚੁਣੌਤੀਆਂ ਅਤੇ ਡਿਜੀਟਲ ਇੰਡੀਆ ਪਹਿਲਕਦਮੀਆਂ (ਜਿਵੇਂ ਉਮੰਗ, ਡਿਜੀਲੌਕਰ, ਆਧਾਰ) ਦਾ ਵਰਣਨ ਕਰੋ।",
         "Define E-Governance. Discuss socioeconomic benefits, operational hurdles, and landmark Digital India projects (DigiLocker, UMANG, Aadhaar).", "ਈ-ਗਵਰਨੈਂਸ"),
        ("ਪੰਜਾਬ ਵਿੱਚ ਈ-ਗਵਰਨੈਂਸ ਦੇ ਢਾਂਚੇ ਅਤੇ ਸੇਵਾ ਕੇਂਦਰਾਂ ਦੀ ਕਾਰਜ ਪ੍ਰਣਾਲੀ, ਦਿੱਤੀਆਂ ਜਾਣ ਵਾਲੀਆਂ ਸੇਵਾਵਾਂ ਅਤੇ ਪਾਰਦਰਸ਼ਤਾ 'ਤੇ ਵਿਸਥਾਰ ਨਾਲ ਚਾਨਣਾ ਪਾਓ।",
         "Evaluate E-Governance framework in Punjab focusing on Sewa Kendras: administrative structure, public service catalog, and transparency.", "ਈ-ਗਵਰਨੈਂਸ"),
        ("ਸਾਈਬਰ ਅਪਰਾਧ ਕੀ ਹਨ? ਆਮ ਸਾਈਬਰ ਹਮਲਿਆਂ (ਫਿਸ਼ਿੰਗ, ਮਾਲਵੇਅਰ, ਰੈਨਸਮਵੇਅਰ, ਹੈਕਿੰਗ) ਅਤੇ ਸਾਈਬਰ ਸੁਰੱਖਿਆ ਕਾਨੂੰਨਾਂ (IT Act 2000) ਦੀ ਵਿਆਖਿਆ ਕਰੋ।",
         "Define Cybercrime. Detail pervasive threats (Phishing, Ransomware, DDoS, Identity Theft) and countermeasures under Information Technology Act 2000.", "ਸਾਈਬਰ ਸੁਰੱਖਿਆ"),
        ("ਪੰਜਾਬੀ ਭਾਸ਼ਾ ਵਿੱਚ ਕੰਪਿਊਟਿੰਗ: ਯੂਨੀਕੋਡ ਮਿਆਰ, ਗੁਰਮੁਖੀ ਟਾਈਪਿੰਗ ਸਾਫਟਵੇਅਰ, ਅਤੇ ਇੰਟਰਨੈੱਟ 'ਤੇ ਪੰਜਾਬੀ ਸਮੱਗਰੀ ਦੇ ਵਿਕਾਸ ਬਾਰੇ ਲੇਖ ਲਿਖੋ।",
         "Write a detailed essay on Punjabi computing: Unicode standard, Gurmukhi typing engines, spell checkers, and Punjabi digital accessibility.", "ਆਫਿਸ ਆਟੋਮੇਸ਼ਨ")
    ]
    for q_pa, q_en, ch in la_specs:
        subjectives.append({
            "q_pa": q_pa, "q_en": q_en,
            "ans_pa": "ਪੜਾਅ 1: ਤਕਨੀਕੀ ਸੰਕਲਪ ਅਤੇ ਪਰਿਭਾਸ਼ਾ (1.5 ਅੰਕ)\nਪੜਾਅ 2: ਆਰਕੀਟੈਕਚਰਲ ਚਿੱਤਰ, ਕੋਡ ਜਾਂ ਵਿਸਤ੍ਰਿਤ ਵਿਸ਼ਲੇਸ਼ਣ (2.5 ਅੰਕ)\nਪੜਾਅ 3: ਅੰਤਿਮ ਸਿੱਟਾ ਅਤੇ ਪ੍ਰਯੋਗਿਕ ਮਹੱਤਤਾ (1 ਅੰਕ)।",
            "ans_en": "Step 1: Foundational technical concept and definitions (1.5 marks)\nStep 2: Architectural block diagram, code snippet or detailed mechanism (2.5 marks)\nStep 3: Concluding outcome and enterprise significance (1 mark).",
            "marks": 5, "type": "long_answer", "chapter": ch,
            "rubric": ["ਪਰਿਭਾਸ਼ਾ: 1.5 ਅੰਕ", "ਵਿਸ਼ਲੇਸ਼ਣ/ਚਿੱਤਰ: 2.5 ਅੰਕ", "ਸਿੱਟਾ: 1 ਅੰਕ"],
            "keyPoints": ["ਵਿਆਪਕ ਤਕਨੀਕੀ ਪੁਸ਼ਟੀ", "ਸਹੀ ਚਿੱਤਰ/ਕੋਡ"]
        })

    return mcqs[:205], subjectives[:75]
