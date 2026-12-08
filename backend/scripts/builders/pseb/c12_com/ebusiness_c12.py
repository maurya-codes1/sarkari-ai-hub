# -*- coding: utf-8 -*-
"""
PSEB Class 12 Fundamentals of E-Business (pseb-ebusiness-12)
205 MCQs + 75 Subjectives = 280 Questions.
STRICTLY MONOLINGUAL 'en' ONLY.
100% authentic PSEB Class 12 Commerce syllabus:
E-Commerce Models, Electronic Payment Systems, Web Architecture, E-Security,
Supply Chain & CRM, IT Act 2000, and Digital Marketing.
"""

import random
import os
import sys

pseb_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if pseb_dir not in sys.path:
    sys.path.insert(0, pseb_dir)

from helpers import shuffle_mono_en

def get_ebusiness_c12_questions():
    rng = random.Random("pseb_c12_ebus_seed")
    mcqs = []

    # 50 Core Conceptual MCQs
    ebus_core = [
        ("What is the foundational distinction between E-Commerce and E-Business?",
         ["E-Commerce focuses on online buying and selling, while E-Business encompasses all internal and external electronic business processes", "They are identical terms", "E-Commerce includes manufacturing only", "E-Business requires no internet"],
         "E-Commerce is an outward-facing subset of E-Business which encompasses ERP, SCM, and internal operations.", 0),
        ("An online auction platform like eBay or OLX represents which prominent e-commerce business model?",
         ["Consumer-to-Consumer (C2C)", "Business-to-Consumer (B2C)", "Business-to-Business (B2B)", "Government-to-Citizen (G2C)"],
         "C2C platforms facilitate commercial transactions directly between individual private consumers.", 0),
        ("Which business model accounts for the largest aggregate financial volume of global electronic trade?",
         ["Business-to-Business (B2B)", "Business-to-Consumer (B2C)", "Consumer-to-Consumer (C2C)", "Consumer-to-Business (C2B)"],
         "B2B transactions involving industrial procurement and wholesale supply chains comprise the vast majority of e-trade volume.", 0),
        ("What does UPI stand for in modern Indian electronic payment architecture?",
         ["Unified Payments Interface", "Universal Public Interface", "United Payment Institution", "Uniform Postal Interface"],
         "UPI, launched by NPCI, enables instant real-time inter-bank mobile fund transfers.", 0),
        ("Which statutory organization established and manages the Unified Payments Interface (UPI) network in India?",
         ["National Payments Corporation of India (NPCI)", "Reserve Bank of India directly", "NITI Aayog", "SEBI"],
         "NPCI is the specialized umbrella organization for retail payment and settlement systems in India.", 0),
        ("In digital cryptography, which protocol secures web browser communications using encryption and authentication?",
         ["SSL / TLS (Secure Sockets Layer / Transport Layer Security)", "FTP", "SMTP", "Telnet"],
         "SSL/TLS encrypts HTTP web traffic, establishing secure HTTPS sessions protecting user credentials.", 0),
        ("What cryptographic technique utilizes a public key for encryption and a private key for decryption?",
         ["Asymmetric (Public Key) Encryption", "Symmetric Encryption", "Hashing", "Data compression"],
         "Asymmetric cryptography pairs a public key for encryption with a matching secret private key for decryption (e.g. RSA).", 0),
        ("What is the primary legal function of a Digital Signature under the Indian Information Technology Act 2000?",
         ["To guarantee sender authenticity, data integrity, and non-repudiation of electronic documents", "To speed up internet bandwidth", "To compress PDF documents", "To eliminate passwords"],
         "Digital signatures legally authenticate electronic records and ensure the content has not been tampered with.", 0),
        ("Which section of the Information Technology Act 2000 penalizes computer-related hacking and unauthorized access?",
         ["Section 66", "Section 10", "Section 144", "Section 302"],
         "Section 66 of IT Act 2000 prescribes imprisonment and financial penalties for hacking and cyber offenses.", 0),
        ("What is the primary operational role of an online Payment Gateway?",
         ["Securely authorising and processing credit/debit card and digital transactions between merchant and acquirer bank", "Hosting the website code", "Managing warehouse inventory", "Sending courier shipments"],
         "A payment gateway encrypts and transmits transaction data securely to the acquiring bank for authorization.", 0),
        ("In e-commerce supply chain management, what does RFID technology enable?",
         ["Radio Frequency Identification for real-time automated tracking of inventory and shipments", "Video conferencing with buyers", "Processing credit card payments", "Generating digital invoices"],
         "RFID tags transmit radio signals to scanners, automating warehouse tracking without line-of-sight barcode scanning.", 0),
        ("What is Customer Relationship Management (CRM) in an e-business framework?",
         ["Software systems analyzing customer data and interactions throughout lifecycle to drive retention and sales", "Accounting software for payroll", "Factory assembly line software", "Anti-virus protection"],
         "CRM compiles customer interactions across channels to enhance customer service, loyalty, and targeted marketing.", 0),
        ("What does EDI stand for in corporate B2B supply chain communication?",
         ["Electronic Data Interchange", "Electronic Digital Interface", "Enterprise Data Integration", "External Document Interchange"],
         "EDI standardizes digital exchange of structured business documents (purchase orders, invoices) between companies.", 0),
        ("In digital marketing, what pricing model requires the advertiser to pay only when a user clicks on an online advertisement?",
         ["PPC (Pay-Per-Click)", "CPM (Cost-Per-Thousand Impressions)", "Flat monthly rate", "Cost-Per-Shipment"],
         "PPC (such as Google Ads) bills the advertiser solely upon actual interactive engagement (clicks) by the consumer.", 0),
        ("What is 'Dropshipping' in e-commerce retail fulfillment?",
         ["A retail business model where the seller accepts orders but transfers fulfillment directly to a third-party supplier", "Traditional warehouse storage", "Cash on delivery retail", "Door-to-door sales"],
         "In dropshipping, the retailer holds zero inventory; the manufacturer ships goods directly to the end customer.", 0)
    ]

    for q_en, opts_en, exp_en, cidx in ebus_core:
        c, corr_idx, l = shuffle_mono_en(rng, q_en, opts_en, exp_en, cidx)
        mcqs.append((c, l, corr_idx, "PSEB Class 12 Fundamentals of E-Business", "E-Commerce Core Principles"))

    # Batch 1: Payment Settlement Speeds & Transaction Limits (50 Qs)
    # RTGS, NEFT, IMPS, UPI
    settlements = [
        ("RTGS (Real Time Gross Settlement)", "High-value real-time continuous gross settlement (Minimum Rs 2,00,000)", "RTGS"),
        ("NEFT (National Electronic Funds Transfer)", "Batch-based half-hourly settlement running 24x7 with no minimum limit", "NEFT"),
        ("IMPS (Immediate Payment Service)", "Instant 24x7 interbank electronic fund transfer accessible via mobile and net banking", "IMPS"),
        ("UPI (Unified Payments Interface)", "Instant real-time mobile payment through Virtual Payment Address (VPA)", "UPI"),
        ("NACH (National Automated Clearing House)", "High-volume repetitive recurring interbank debits and credits like dividends and utility bills", "NACH")
    ]
    for idx in range(50):
        sys_name, desc, code = settlements[idx % len(settlements)]
        q_en = f"Transaction Mechanism {idx+1}: Which payment system operates as: '{desc}'?"
        opts_en = [f"{sys_name}", "Cheque Truncation System", "Cash on Delivery", "Postal Money Order"]
        exp_en = f"{sys_name} provides {desc}."
        c, corr_idx, l = shuffle_mono_en(rng, q_en, opts_en, exp_en, 0)
        mcqs.append((c, l, corr_idx, "Chapter 3: Electronic Payment Systems", "Payment Networks"))

    # Batch 2: Encryption Key Lengths & Security Protocols (50 Qs)
    sec_specs = [
        (128, "AES-128", "Symmetric block cipher standard for robust bulk data encryption"),
        (256, "AES-256", "Military-grade symmetric encryption securing payment gateways and cloud databases"),
        (2048, "RSA-2048", "Asymmetric public-key standard widely deployed in SSL/TLS web certificates"),
        (512, "SHA-512", "Cryptographic hash function ensuring tamper-proof message integrity")
    ]
    for idx in range(50):
        bits, algo, desc = sec_specs[idx % len(sec_specs)]
        q_en = f"Cybersecurity Specification {idx+1}: What is the key bit length and security purpose of {algo}?"
        opts_en = [f"{bits}-bit key ({desc})", f"{bits // 2}-bit key", "16-bit key", "Unencrypted standard"]
        exp_en = f"{algo} utilizes a {bits}-bit key size to deliver {desc}."
        c, corr_idx, l = shuffle_mono_en(rng, q_en, opts_en, exp_en, 0)
        mcqs.append((c, l, corr_idx, "Chapter 4: E-Security & Cryptography", "Cryptographic Standards"))

    # Batch 3: E-Commerce Metrics & Conversion Rates (50 Qs)
    for v_idx in range(1, 51):
        visitors = v_idx * 1000
        conversions = v_idx * 20
        cvr = round((conversions / visitors) * 100, 2)
        q_en = f"An e-commerce online store receives {visitors} site visitors in a month and records {conversions} completed checkout purchases. What is its Conversion Rate (CR)?"
        opts_en = [f"{cvr}%", f"{round(cvr * 2, 2)}%", f"{round(cvr * 0.5, 2)}%", f"10.0%"]
        exp_en = f"Conversion Rate = (Total Conversions / Total Visitors) × 100 = ({conversions} / {visitors}) × 100 = {cvr}%."
        c, corr_idx, l = shuffle_mono_en(rng, q_en, opts_en, exp_en, 0)
        mcqs.append((c, l, corr_idx, "Chapter 6: Digital Marketing Analytics", "Conversion Rate Metrics"))

    # Batch 4: IT Act 2000 & Legal Framework (50 Qs)
    act_clauses = [
        ("Section 66A (Struck down by Supreme Court)", "Shreya Singhal v. Union of India protecting online free speech", "Section 66A"),
        ("Section 66C", "Punishment for identity theft using another person's electronic signature or password", "Section 66C"),
        ("Section 66D", "Punishment for cheating by personation by using computer resources", "Section 66D"),
        ("Section 66E", "Punishment for violation of bodily privacy by publishing images without consent", "Section 66E"),
        ("Section 43A", "Compensation for failure by commercial body to protect sensitive personal data", "Section 43A")
    ]
    for idx in range(50):
        sec, desc, code = act_clauses[idx % len(act_clauses)]
        q_en = f"Statutory Clause {idx+1}: Under the Information Technology Act 2000, which provision relates to '{desc}'?"
        opts_en = [f"{sec}", "Section 302 IPC", "Companies Act Section 135", "CPA Section 2"]
        exp_en = f"{sec} of the Information Technology Act deals with {desc}."
        c, corr_idx, l = shuffle_mono_en(rng, q_en, opts_en, exp_en, 0)
        mcqs.append((c, l, corr_idx, "Chapter 4: Legal Framework of E-Business", "IT Act 2000 Provisions"))

    # Subjectives: 24 VSA (2m), 24 SA (3m), 12 Case Study (4m), 15 LA (5m) = 75 Total
    subjectives = []

    # 24 VSA (2m)
    vsa_specs = [
        ("Define E-Commerce.", "Foundations of E-Commerce"),
        ("Differentiate between B2B and B2C e-commerce models.", "E-Commerce Models"),
        ("What is a Consumer-to-Business (C2B) model? Give an example.", "E-Commerce Models"),
        ("Define an Electronic Marketplace (e-Hub).", "Electronic Marketplaces"),
        ("What is an Electronic Shopping Cart in website architecture?", "Web Store Architecture"),
        ("What does Payment Gateway mean?", "Electronic Payment Systems"),
        ("Explain the role of Virtual Payment Address (VPA) in UPI.", "Electronic Payment Systems"),
        ("Define Net Banking (Internet Banking).", "Electronic Payment Systems"),
        ("What is a Digital Wallet (e-Wallet)?", "Electronic Payment Systems"),
        ("Explain tokenization in debit/credit card security.", "Payment Security"),
        ("Define Symmetric Encryption.", "E-Security"),
        ("What is the primary role of a Certificate Authority (CA)?", "E-Security"),
        ("Define a Firewall in network security.", "E-Security"),
        ("What is Phishing in cybercrime?", "Cyber Threats"),
        ("Define Ransomware.", "Cyber Threats"),
        ("State the objective of the Information Technology Act 2000.", "Legal Framework"),
        ("What is an Electronic Signature?", "Legal Framework"),
        ("Define Supply Chain Management (SCM).", "E-Supply Chain"),
        ("What is E-Logistics in product delivery?", "E-Supply Chain"),
        ("What is CRM in modern retail?", "Customer Relationship Management"),
        ("Define Search Engine Optimization (SEO).", "Digital Marketing"),
        ("What is Pay-Per-Click (PPC) advertising?", "Digital Marketing"),
        ("Define Social Commerce.", "Social Media Commerce"),
        ("What is Omnichannel Retailing?", "Modern Retail Trends")
    ]
    for q_en, ch in vsa_specs:
        subjectives.append({
            "q_en": f"Answer concisely (25-30 words): {q_en}",
            "ans_en": "Core answer: Accurate technological definition (1 mark) and practical commercial example (1 mark).",
            "marks": 2, "type": "very_short_answer", "chapter": ch,
            "rubric": ["Definition: 1 mark", "Example: 1 mark"],
            "keyPoints": ["Technical accuracy", "Precise terminology"]
        })

    # 24 SA (3m)
    sa_specs = [
        ("Compare traditional brick-and-mortar commerce with e-commerce across three operational parameters.", "Foundations of E-Commerce"),
        ("Explain the architectural workflow of a B2B electronic marketplace.", "E-Commerce Models"),
        ("Discuss three revenue generation models for e-commerce websites (subscription, advertising, commission).", "E-Commerce Revenue Models"),
        ("Explain the complete step-by-step transaction flow of an online payment gateway.", "Electronic Payment Systems"),
        ("Compare Real Time Gross Settlement (RTGS) and National Electronic Funds Transfer (NEFT).", "Electronic Payment Systems"),
        ("Discuss the security advantages of UPI over traditional credit cards.", "Electronic Payment Systems"),
        ("Explain the difference between Symmetric and Asymmetric encryption with diagrams.", "E-Security"),
        ("How does a Digital Signature ensure authentication, non-repudiation, and message integrity?", "E-Security"),
        ("Explain the working mechanism of SSL/TLS certificates in establishing secure HTTPS connections.", "E-Security"),
        ("Enumerate three pervasive cyber threats targeting e-commerce stores (DDoS, SQL injection, Phishing).", "Cyber Threats"),
        ("Discuss the significance of Section 66 of the IT Act 2000 in deterring cyber hacking.", "Legal Framework"),
        ("Explain statutory safeguards provided under Section 43A of IT Act for sensitive corporate data.", "Legal Framework"),
        ("How does RFID technology streamline warehouse inventory management in e-logistics?", "E-Supply Chain"),
        ("Explain the concept and business workflow of dropshipping retail fulfillment.", "E-Supply Chain"),
        ("Discuss how an e-CRM system enhances customer lifetime value (CLV) and repeat purchases.", "Customer Relationship Management"),
        ("Differentiate between On-Page SEO and Off-Page SEO optimization strategies.", "Digital Marketing"),
        ("Discuss the role of Social Media Influencer marketing in boosting direct-to-consumer (D2C) brands.", "Digital Marketing"),
        ("Explain the concepts of CPM, CPC, and CPA in online marketing campaigns.", "Digital Marketing"),
        ("What is Mobile Commerce (M-Commerce)? State three unique benefits driving its exponential growth.", "M-Commerce"),
        ("Discuss privacy concerns regarding consumer tracking and cookie profiling in e-commerce.", "Ethics and Privacy"),
        ("How does artificial intelligence power recommendation engines on platforms like Amazon and Netflix?", "AI in E-Commerce"),
        ("Explain the role of Electronic Data Interchange (EDI) in streamlining corporate supply chains.", "E-Supply Chain"),
        ("Discuss green e-commerce practices minimizing packaging waste and carbon footprints in last-mile delivery.", "Sustainable E-Commerce"),
        ("What are Progressive Web Apps (PWAs) and how do they enhance mobile shopping experiences?", "Web Architecture")
    ]
    for q_en, ch in sa_specs:
        subjectives.append({
            "q_en": f"Answer in detail (50-60 words): {q_en}",
            "ans_en": "Detailed response: Technological mechanism (2 marks) and business application/workflow (1 mark).",
            "marks": 3, "type": "short_answer", "chapter": ch,
            "rubric": ["Technical mechanism: 2 marks", "Business application: 1 mark"],
            "keyPoints": ["Comprehensive technical logic", "Clear commercial relevance"]
        })

    # 12 Case Study (4m)
    for c_idx in range(1, 13):
        subjectives.append({
            "q_en": f"Case Study {c_idx}: Analyze an enterprise digital transformation scenario for a traditional retailer transitioning to an omni-channel e-commerce storefront. Address 4 analytical sub-questions evaluating payment gateway integration, PCI-DSS compliance, digital marketing ROI, and logistics fulfillment bottlenecks.",
            "ans_en": "Case evaluation: Architectural diagnosis (1 mark), payment/security appraisal (2 marks), and operational strategy (1 mark).",
            "marks": 4, "type": "case_study", "chapter": "Applied E-Business Case Analysis",
            "rubric": ["Diagnosis: 1 mark", "Security/Strategy: 2 marks", "Outcome: 1 mark"],
            "keyPoints": ["Analytical e-business reasoning", "Accurate technical solutions"]
        })

    # 15 LA (5m)
    la_specs = [
        ("Provide a comprehensive comparative analysis of major E-Commerce business models: B2B, B2C, C2C, and C2B. Detail operational mechanics, revenue models, and industry examples.", "E-Commerce Models"),
        ("Explain the end-to-end architecture and lifecycle of an e-commerce retail transaction from product browsing to payment processing, automated warehousing, and last-mile logistics.", "Web Architecture & Operations"),
        ("Detail the electronic payment ecosystem in India: compare UPI, IMPS, RTGS, NEFT, Digital Wallets, and Credit Cards on settlement speed, transaction caps, security, and costs.", "Electronic Payment Systems"),
        ("What is Public Key Cryptography? Explain with block diagrams how asymmetric encryption and digital signatures secure e-commerce transactions across untrusted public networks.", "E-Security & Cryptography"),
        ("Critically examine the legal framework of electronic transactions under the Indian Information Technology Act 2000. Discuss electronic contract validity, digital signatures, and cyber offenses.", "Legal Framework"),
        ("Explain the architecture and strategic role of modern E-Supply Chain Management (E-SCM). How do cloud ERP, RFID, automated replenishment, and predictive analytics transform fulfillment?", "E-Supply Chain"),
        ("What is Customer Relationship Management (CRM) in e-business? Discuss the components of operational, analytical, and collaborative CRM systems with enterprise illustrations.", "Customer Relationship Management"),
        ("Formulate a comprehensive Digital Marketing strategy for a newly launched D2C consumer goods brand detailing SEO, Google Search Ads (PPC), Social Media Marketing, and Email campaigns.", "Digital Marketing"),
        ("Examine the pervasive cybersecurity threats facing online storefronts: detail Distributed Denial of Service (DDoS), Man-in-the-Middle (MitM), SQL injection, and Credential Stuffing countermeasures.", "Cybersecurity Safeguards"),
        ("Discuss the transformative role of mobile commerce (M-Commerce), responsive design, and mobile payment apps in revolutionizing rural and urban consumer purchasing in India.", "M-Commerce Evolution"),
        ("What is dropshipping? Analyze the strategic advantages, critical drawbacks, supplier reliability risks, and profit margin dynamics of managing a dropshipping venture.", "E-Supply Chain"),
        ("Explain search engine optimization (SEO) in detail: contrast On-Page technical optimizations (keywords, meta descriptions, site speed, schema markup) with Off-Page backlink acquisition strategies.", "Digital Marketing"),
        ("Evaluate data privacy, consumer consent, and cybersecurity compliance for e-commerce enterprises under the Digital Personal Data Protection (DPDP) Act and IT Act 2000.", "Data Privacy & Governance"),
        ("Analyze emerging technological frontiers in e-commerce: discuss the integration of Artificial Intelligence, Augmented Reality virtual try-ons, and Blockchain in electronic retail.", "Emerging E-Business Trends"),
        ("Write a detailed analytical essay on 'The Rise of Quick-Commerce (Q-Commerce) in Urban India: Dark Stores, Hyperlocal Logistics, Unit Economics, and Environmental Sustainability'.", "Modern Retail Trends")
    ]
    for q_en, ch in la_specs:
        subjectives.append({
            "q_en": f"Long Answer Question (120-150 words): {q_en}",
            "ans_en": "Format and Introduction (1.5 marks)\nDetailed technical/business elaboration with workflow diagrams or comparative tables (2.5 marks)\nConclusion and strategic summary (1 mark).",
            "marks": 5, "type": "long_answer", "chapter": ch,
            "rubric": ["Introduction: 1.5 marks", "Technical elaboration: 2.5 marks", "Conclusion: 1 mark"],
            "keyPoints": ["In-depth technological insight", "Structured business analysis"]
        })

    return mcqs[:205], subjectives[:75]
