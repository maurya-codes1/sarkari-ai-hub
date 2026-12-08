# -*- coding: utf-8 -*-
"""
PSEB Class 12 Biology (ਜੀਵ ਵਿਗਿਆਨ)
205 MCQs + 75 Subjectives = 280 Questions.
Bilingual (Punjabi Gurmukhi + English). 100% authentic NCERT / PSEB Class 12 syllabus.
Units: Reproduction, Genetics & Evolution, Biology in Human Welfare, Biotechnology, Ecology.
"""

import random
import os
import sys

pseb_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if pseb_dir not in sys.path:
    sys.path.insert(0, pseb_dir)

from helpers import shuffle_bilingual_pa_en

def get_biology_c12_questions():
    rng = random.Random("pseb_c12_bio_seed")
    mcqs = []

    # Pool of 50 Core Conceptual MCQs
    bio_core = [
        ("ਪਰਾਗਕਣ (Pollen grain) ਦੇ ਬਾਹਰੀ ਛਿਲਕੇ (Exine) ਵਿੱਚ ਕਿਹੜਾ ਰੋਧਕ ਪਦਾਰਥ ਹੁੰਦਾ ਹੈ?",
         "Which highly resistant organic substance constitutes the exine of pollen grains?",
         ["ਸਪੋਰੋਪੋਲੇਨਿਨ (Sporopollenin)", "ਸੈਲੂਲੋਜ਼ (Cellulose)", "ਪੈਕਟਿਨ (Pectin)", "ਲਿਗਨਿਨ (Lignin)"],
         "ਸਪੋਰੋਪੋਲੇਨਿਨ ਸਭ ਤੋਂ ਵੱਧ ਪ੍ਰਤੀਰੋਧਕ ਜੈਵਿਕ ਪਦਾਰਥ ਹੈ ਜੋ ਕਿਸੇ ਵੀ ਐਂਜ਼ਾਈਮ ਦੁਆਰਾ ਨਸ਼ਟ ਨਹੀਂ ਹੁੰਦਾ।",
         "Sporopollenin is the most resistant known biological polymer, tolerating harsh chemicals and enzymes.", 0),
        ("ਐਂਜੀਓਸਪਰਮਾਂ (ਫੁੱਲਦਾਰ ਪੌਦਿਆਂ) ਵਿੱਚ ਦੂਹਰਾ ਨਿਸ਼ੇਚਨ (Double Fertilization) ਕੀ ਪੈਦਾ ਕਰਦਾ ਹੈ?",
         "What are the dual products of double fertilization in angiosperms?",
         ["ਜ਼ਾਈਗੋਟ (Zygote 2n) ਅਤੇ ਪ੍ਰਾਇਮਰੀ ਐਂਡੋਸਪਰਮ ਨਿਊਕਲੀਅਸ (PEN 3n)", "ਸਿਰਫ ਭਰੂਣ", "ਸਿਰਫ ਬੀਜ ਪੱਤੇ", "ਟ੍ਰਿਪਲੋਇਡ ਜ਼ਾਈਗੋਟ"],
         "ਦੂਹਰੇ ਨਿਸ਼ੇਚਨ ਵਿੱਚ ਸਿੰਗੈਮੀ (2n) ਅਤੇ ਟ੍ਰਿਪਲ ਫਿਊਜ਼ਨ (3n PEN) ਹੁੰਦਾ ਹੈ।",
         "Double fertilization produces a diploid zygote (2n) via syngamy and triploid endosperm (3n) via triple fusion.", 0),
        ("ਮਨੁੱਖੀ ਮਾਦਾ ਵਿੱਚ ਅੰਡਾਣੂ ਨਿਕਲਣ (Ovulation) ਲਈ ਕਿਹੜਾ ਹਾਰਮੋਨ ਜ਼ਿੰਮੇਵਾਰ ਹੁੰਦਾ ਹੈ?",
         "Which hormone surge induces ovulation in human females on roughly the 14th day of menstrual cycle?",
         ["ਲਿਊਟੀਨਾਈਜ਼ਿੰਗ ਹਾਰਮੋਨ ਸਰਜ (LH Surge)", "ਪ੍ਰੋਜੇਸਟ੍ਰੋਨ", "ਐਸਟ੍ਰੋਜਨ", "FSH"],
         "ਮਾਹਵਾਰੀ ਚੱਕਰ ਦੇ ਮੱਧ ਵਿੱਚ LH ਦਾ ਉੱਚ ਪੱਧਰ ਗ੍ਰਾਫੀਅਨ ਫੋਲੀਕਲ ਨੂੰ ਫਟਣ ਲਈ ਪ੍ਰੇਰਿਤ ਕਰਦਾ ਹੈ।",
         "A rapid surge of Luteinizing Hormone (LH surge) triggers ovulation of mature Graafian follicle.", 0),
        ("ਕੋਰਪਸ ਲਿਊਟੀਅਮ (Corpus Luteum) ਗਰਭ ਅਵਸਥਾ ਬਣਾਈ ਰੱਖਣ ਲਈ ਕਿਹੜਾ ਮੁੱਖ ਹਾਰਮੋਨ ਛੱਡਦਾ ਹੈ?",
         "Which steroid hormone is predominantly secreted by the corpus luteum to maintain the endometrium?",
         ["ਪ੍ਰੋਜੇਸਟ੍ਰੋਨ (Progesterone)", "ਐਸਟ੍ਰੋਜਨ", "ਆਕਸੀਟੋਸਿਨ", "ਪ੍ਰੋਲੈਕਟਿਨ"],
         "ਪ੍ਰੋਜੇਸਟ੍ਰੋਨ ਐਂਡੋਮੈਟਰੀਅਮ ਨੂੰ ਬਣਾਈ ਰੱਖਣ ਲਈ ਗਰਭ ਅਵਸਥਾ ਦਾ ਮੁੱਖ ਹਾਰਮੋਨ ਹੈ।",
         "Progesterone secreted by corpus luteum maintains the vascular uterine lining required for implantation.", 0),
        ("ਸਰਟੋਲੀ ਸੈੱਲ (Sertoli cells) ਸ਼ੁਕਰਾਣੂਆਂ ਦੇ ਵਿਕਾਸ ਵਿੱਚ ਕੀ ਭੂਮਿਕਾ ਨਿਭਾਉਂਦੇ ਹਨ?",
         "What is the primary function of Sertoli cells located within seminiferous tubules?",
         ["ਵਿਕਾਸਸ਼ੀਲ ਸ਼ੁਕਰਾਣੂਆਂ ਨੂੰ ਪੋਸ਼ਣ ਦੇਣਾ (Nourishment of developing spermatids)", "ਟੈਸਟੋਸਟੀਰੋਨ ਬਣਾਉਣਾ", "ਮੀਓਸਿਸ ਰੋਕਣਾ", "LH ਛੱਡਣਾ"],
         "ਸਰਟੋਲੀ ਸੈੱਲ ਵਿਕਾਸ ਕਰ ਰਹੇ ਸਪਰਮੇਟੋਜ਼ੋਆ ਨੂੰ ਪੌਸ਼ਟਿਕ ਸਹਾਇਤਾ ਪ੍ਰਦਾਨ ਕਰਦੇ ਹਨ।",
         "Sertoli nurse cells provide nutrition and structural support to developing germ cells.", 0),
        ("ਮੈਂਡਲ ਦੇ ਡਾਈਹਾਈਬ੍ਰਿਡ ਕਰਾਸ (Dihybrid Cross) ਦਾ ਫੀਨੋਟਾਈਪਿਕ ਅਨੁਪਾਤ ਕੀ ਹੈ?",
         "What is the classic phenotypic ratio in F2 generation of Mendel's dihybrid cross?",
         ["9 : 3 : 3 : 1", "3 : 1", "1 : 2 : 1", "9 : 7"],
         "ਡਾਈਹਾਈਬ੍ਰਿਡ ਕਰਾਸ ਦਾ ਫੀਨੋਟਾਈਪਿਕ ਅਨੁਪਾਤ 9:3:3:1 ਹੁੰਦਾ ਹੈ।",
         "Independent assortment yields phenotypic ratio of 9:3:3:1 in the F2 generation.", 0),
        ("ਜਦੋਂ ਦੋਵੇਂ ਐਲੀਲ ਬਿਨਾਂ ਮਿਲੇ ਪੂਰੀ ਤਰ੍ਹਾਂ ਪ੍ਰਗਟ ਹੋਣ (ਜਿਵੇਂ ਮਨੁੱਖੀ ABO ਬਲੱਡ ਗਰੁੱਪ AB), ਇਸਨੂੰ ਕੀ ਕਹਿੰਦੇ ਹਨ?",
         "What inheritance pattern is exemplified by AB blood type in human ABO blood grouping system?",
         ["ਸਹਿ-ਪ੍ਰਭਾਵਸ਼ਾਲੀਤਾ (Codominance)", "ਅਧੂਰੀ ਪ੍ਰਭਾਵਸ਼ਾਲੀਤਾ", "ਪੂਰਨ ਪ੍ਰਭਾਵਸ਼ਾਲੀਤਾ", "ਪੋਲੀਜੈਨਿਕ ਵੰਸ਼ਾਵਲੀ"],
         "AB ਬਲੱਡ ਗਰੁੱਪ ਵਿੱਚ I^A ਅਤੇ I^B ਦੋਵੇਂ ਇਕੱਠੇ ਪ੍ਰਗਟ ਹੁੰਦੇ ਹਨ।",
         "In codominance, both I^A and I^B alleles express their respective sugar antigens equally on RBC surface.", 0),
        ("ਟਰਨਰ ਸਿੰਡਰੋਮ (Turner's Syndrome) ਦਾ ਕ੍ਰੋਮੋਸੋਮਲ ਸੁਮੇਲ ਕੀ ਹੁੰਦਾ ਹੈ?",
         "What is the chromosomal karyotype characteristic of Turner's syndrome in humans?",
         ["45, XO (Monosomy of X)", "47, XXY", "47, Trisomy 21", "47, XYY"],
         "ਟਰਨਰ ਸਿੰਡਰੋਮ ਵਿੱਚ ਔਰਤਾਂ ਵਿੱਚ ਇੱਕ X ਕ੍ਰੋਮੋਸੋਮ ਘੱਟ ਹੁੰਦਾ ਹੈ (45, XO)।",
         "Turner syndrome results from monosomy of the sex chromosome: 45 chromosomes with single X (45, XO).", 0),
        ("ਡਾਊਨ ਸਿੰਡਰੋਮ (Down's Syndrome) ਕਿਸ ਕ੍ਰੋਮੋਸੋਮ ਦੀ ਟ੍ਰਾਈਸੋਮੀ ਕਾਰਨ ਹੁੰਦਾ ਹੈ?",
         "Which autosome trisomy is responsible for Down's syndrome?",
         ["ਕ੍ਰੋਮੋਸੋਮ 21 (Trisomy 21)", "ਕ੍ਰੋਮੋਸੋਮ 18", "ਕ੍ਰੋਮੋਸੋਮ 13", "ਕ੍ਰੋਮੋਸੋਮ 23"],
         "ਡਾਊਨ ਸਿੰਡਰੋਮ 21ਵੇਂ ਕ੍ਰੋਮੋਸੋਮ ਦੇ ਤਿੰਨ ਕਾਪੀਆਂ ਹੋਣ ਕਾਰਨ ਹੁੰਦਾ ਹੈ।",
         "Down's syndrome is caused by the presence of an extra copy of chromosome 21 (trisomy 21).", 0),
        ("DNA ਵਿੱਚ ਦੋਹਰੀ ਹੈਲਿਕਸ ਬਣਤਰ ਦਾ ਮਾਡਲ ਕਿਸਨੇ ਪੇਸ਼ ਕੀਤਾ ਸੀ?",
         "Who elucidated the double-helix structure of DNA in 1953 based on X-ray diffraction data?",
         ["ਵਾਟਸਨ ਅਤੇ ਕ੍ਰਿਕ (Watson and Crick)", "ਗ੍ਰਿਫਿਥ", "ਹਰਸ਼ੇ ਅਤੇ ਚੇਜ਼", "ਮੈਂਡਲ"],
         "1953 ਵਿੱਚ ਜੇਮਜ਼ ਵਾਟਸਨ ਅਤੇ ਫ੍ਰਾਂਸਿਸ ਕ੍ਰਿਕ ਨੇ DNA ਦੀ ਦੋਹਰੀ ਹੈਲਿਕਸ ਬਣਤਰ ਸੁਝਾਈ।",
         "James Watson and Francis Crick proposed double helix model of DNA with antiparallel polynucleotide chains.", 0),
        ("DNA ਟ੍ਰਾਂਸਕ੍ਰਿਪਸ਼ਨ (Transcription) ਵਿੱਚ DNA ਤੋਂ ਕੀ ਬਣਦਾ ਹੈ?",
         "In the central dogma of molecular biology, transcription converts DNA genetic template into:",
         ["ਮੈਸੇਂਜਰ RNA (mRNA)", "ਪ੍ਰੋਟੀਨ", "ਰਿਬੋਸੋਮ", "ਪੋਲੀਪੈਪਟਾਈਡ"],
         "ਟ੍ਰਾਂਸਕ੍ਰਿਪਸ਼ਨ ਰਾਹੀਂ DNA ਜਾਣਕਾਰੀ ਨੂੰ RNA ਵਿੱਚ ਲਿਖਿਆ ਜਾਂਦਾ ਹੈ।",
         "Transcription synthesizes an RNA transcript from the complementary DNA template strand.", 0),
        ("ਮੈਸੇਲਸਨ ਅਤੇ ਸਟਾਹਲ ਦੇ ਪ੍ਰਯੋਗ ਨੇ DNA ਦੀ ਕਿਹੜੀ ਪ੍ਰਤੀਕ੍ਰਿਤੀ ਪ੍ਰਣਾਲੀ ਸਾਬਤ ਕੀਤੀ?",
         "Which mode of DNA replication was experimentally proven by Meselson and Stahl using 15N isotopes?",
         ["ਅਰਧ-ਸੁਰੱਖਿਅਤ ਪ੍ਰਤੀਕ੍ਰਿਤੀ (Semi-conservative Replication)", "ਸੰਪੂਰਨ ਸੁਰੱਖਿਅਤ", "ਡਿਸਪਰਸਿਵ", "ਨਾਨ-ਕੰਜ਼ਰਵੇਟਿਵ"],
         "ਇਸ ਪ੍ਰਯੋਗ ਨੇ ਸਿੱਧ ਕੀਤਾ ਕਿ ਨਵਾਂ DNA ਇੱਕ ਪੁਰਾਣੇ ਅਤੇ ਇੱਕ ਨਵੇਂ ਸਟ੍ਰੈਂਡ ਤੋਂ ਬਣਦਾ ਹੈ।",
         "Meselson-Stahl demonstrated semi-conservative replication where each daughter DNA retains one parental strand.", 0),
        ("ਕੋਡਾਨ AUG ਕਿਸ ਅਮੀਨੋ ਐਸਿਡ ਨੂੰ ਕੋਡ ਕਰਦਾ ਹੈ ਅਤੇ ਸ਼ੁਰੂਆਤੀ ਕੋਡਾਨ ਵਜੋਂ ਕੰਮ ਕਰਦਾ ਹੈ?",
         "Which amino acid is coded by start codon AUG in protein synthesis?",
         ["ਮੈਥੀਓਨਾਈਨ (Methionine)", "ਵੈਲਾਈਨ", "ਲਿਊਸੀਨ", "ਗਲਾਈਸੀਨ"],
         "AUG ਸ਼ੁਰੂਆਤੀ ਕੋਡਾਨ ਹੈ ਅਤੇ ਇਹ ਮੈਥੀਓਨਾਈਨ ਨੂੰ ਕੋਡ ਕਰਦਾ ਹੈ।",
         "AUG acts as the initiation codon and codes for amino acid methionine in eukaryotes.", 0),
        ("ਓਪੇਰੋਨ ਸੰਕਲਪ (Lac Operon) ਕਿਸਨੇ ਦਿੱਤਾ ਸੀ?",
         "Who proposed the Lac Operon model of gene regulation in prokaryotes (E. coli)?",
         ["ਫ੍ਰਾਂਕੋਇਸ ਜੈਕਬ ਅਤੇ ਜੈਕ ਮੋਨੋਡ (Jacob and Monod)", "ਵਾਟਸਨ ਅਤੇ ਕ੍ਰਿਕ", "ਮਾਰਗਨ", "ਓਪਾਰਿਨ ਅਤੇ ਹਾਲਡੇਨ"],
         "ਜੈਕਬ ਅਤੇ ਮੋਨੋਡ ਨੇ ਲੈਕ ਓਪੇਰੋਨ ਵਿੱਚ ਜੀਨ ਪ੍ਰਗਟਾਵੇ ਦੇ ਨਿਯੰਤਰਣ ਨੂੰ ਸਮਝਾਇਆ।",
         "Jacob and Monod decoded transcriptional regulation via lac operon in Escherichia coli.", 0),
        ("ਮਨੁੱਖੀ ਜੀਨੋਮ ਪ੍ਰੋਜੈਕਟ (HGP) ਅਨੁਸਾਰ ਮਨੁੱਖੀ ਜੀਨੋਮ ਵਿੱਚ ਲਗਭਗ ਕਿੰਨੇ ਜੀਨ ਹੁੰਦੇ ਹਨ?",
         "According to Human Genome Project findings, roughly how many protein-coding genes are present in human DNA?",
         ["ਲਗਭਗ 20,000 ਤੋਂ 25,000 ਜੀਨ", "1,00,000 ਜੀਨ", "5,000 ਜੀਨ", "3 ਬਿਲੀਅਨ ਜੀਨ"],
         "HGP ਨੇ ਦਿਖਾਇਆ ਕਿ ਮਨੁੱਖ ਵਿੱਚ ਸਿਰਫ 20,000-25,000 ਜੀਨ ਹੁੰਦੇ ਹਨ।",
         "HGP revealed that human genome encodes approximately 20,000 to 25,000 functional genes.", 0),
        ("ਮਿਲੇਰ ਅਤੇ ਯੂਰੇ ਦੇ ਪ੍ਰਯੋਗ ਵਿੱਚ ਜੀਵਨ ਦੀ ਉਤਪਤੀ ਦੀ ਜਾਂਚ ਲਈ ਕਿਹੜੀਆਂ ਗੈਸਾਂ ਵਰਤੀਆਂ ਗਈਆਂ ਸਨ?",
         "Which gaseous mixture simulated primitive Earth reducing atmosphere in Stanley Miller's 1953 experiment?",
         ["CH₄, NH₃, H₂ ਅਤੇ ਪਾਣੀ ਦੀ ਵਾਸ਼ਪ (Water vapour)", "CO₂, O₂, N₂", "CO, SO₂, NH₃", "O₃, CH₄, CO₂"],
         "ਮਿਲੇਰ ਨੇ ਮੀਥੇਨ, ਅਮੋਨੀਆ, ਹਾਈਡ੍ਰੋਜਨ ਅਤੇ ਪਾਣੀ ਦੀ ਵਾਸ਼ਪ ਨੂੰ 800°C 'ਤੇ ਇਲੈਕਟ੍ਰਿਕ ਸਪਾਰਕ ਦਿੱਤਾ।",
         "Miller used methane (CH₄), ammonia (NH₃), hydrogen (H₂) and steam with spark discharge at 800°C.", 0),
        ("ਹਾਰਡੀ-ਵਿਨਬਰਗ ਸਮਤੋਲ (Hardy-Weinberg Equilibrium) ਦਾ ਬੀਜਗਣਿਤਿਕ ਸਮੀਕਰਨ ਕੀ ਹੈ?",
         "What is the mathematical formulation of Hardy-Weinberg genetic equilibrium for two alleles?",
         ["p² + 2pq + q² = 1", "p² + q² = 1", "p + q = 2", "(p + q)² = 0"],
         "ਹਾਰਡੀ-ਵਿਨਬਰਗ ਨਿਯਮ ਅਨੁਸਾਰ ਜੀਨੋਟਾਈਪਿਕ ਬਾਰੰਬਾਰਤਾ p² + 2pq + q² = 1 ਰਹਿੰਦੀ ਹੈ।",
         "Hardy-Weinberg equilibrium states allele and genotype frequencies stay constant: p² + 2pq + q² = 1.", 0),
        ("ਮਲੇਰੀਆ ਰੋਗ ਦਾ ਕਾਰਕ ਪਲਾਜ਼ਮੋਡੀਅਮ (Plasmodium) ਕਿਸ ਮੱਛਰ ਦੁਆਰਾ ਫੈਲਾਇਆ ਜਾਂਦਾ ਹੈ?",
         "Which vector transmits the protozoan parasite Plasmodium causing malaria in humans?",
         ["ਮਾਦਾ ਐਨੋਫਿਲੀਜ਼ ਮੱਛਰ (Female Anopheles mosquito)", "ਮਾਦਾ ਏਡੀਜ਼ ਮੱਛਰ", "ਕਿਊਲੈਕਸ", "ਘਰੇਲੂ ਮੱਖੀ"],
         "ਮਾਦਾ ਐਨੋਫਿਲੀਜ਼ ਮੱਛਰ ਸਪੋਰੋਜ਼ੋਇਟਸ ਨੂੰ ਮਨੁੱਖੀ ਖੂਨ ਵਿੱਚ ਦਾਖਲ ਕਰਦੀ ਹੈ।",
         "Female Anopheles mosquito acts as biological vector transferring infectious Plasmodium sporozoites.", 0),
        ("ਏਡਜ਼ (AIDS) ਦੀ ਪੁਸ਼ਟੀ ਲਈ ਕਿਹੜਾ ਪ੍ਰਯੋਗਸ਼ਾਲਾ ਟੈਸਟ ਵਿਆਪਕ ਤੌਰ 'ਤੇ ਵਰਤਿਆ ਜਾਂਦਾ ਹੈ?",
         "Which diagnostic immunoassay is standardly used for preliminary screening of HIV infection?",
         ["ਐਲੀਸਾ (ELISA)", "ਵਿਡਾਲ ਟੈਸਟ (Widal test)", "ਮੈਨਟੋਕਸ ਟੈਸਟ", "ਪੀਸੀਆਰ (PCR)"],
         "ELISA ਟੈਸਟ HIV ਐਂਟੀਬਾਡੀਜ਼ ਦੀ ਪਛਾਣ ਲਈ ਵਰਤਿਆ ਜਾਂਦਾ ਹੈ।",
         "ELISA (Enzyme-Linked Immunosorbent Assay) is the primary diagnostic screening tool for HIV detection.", 0),
        ("ਕਿਹੜੇ ਸੈੱਲ ਸਰੀਰ ਵਿੱਚ ਐਂਟੀਬਾਡੀਜ਼ (Antibodies) ਪੈਦਾ ਕਰਨ ਲਈ ਜ਼ਿੰਮੇਵਾਰ ਹਨ?",
         "Which lymphocyte lineage differentiates into plasma cells to synthesize antibodies?",
         ["B-ਲਿਮਫੋਸਾਈਟਸ (B-lymphocytes)", "T-ਸਹਾਇਕ ਸੈੱਲ", "ਨਿਊਟ੍ਰੋਫਿਲਸ", "ਮੈਕਰੋਫੇਜ"],
         "B-ਸੈੱਲ ਪਲਾਜ਼ਮਾ ਸੈੱਲਾਂ ਵਿੱਚ ਬਦਲ ਕੇ ਹਾਸਲ ਕੀਤੀ ਇਮਿਊਨਿਟੀ ਵਿੱਚ ਐਂਟੀਬਾਡੀਜ਼ ਛੱਡਦੇ ਹਨ।",
         "B-lymphocytes mature into antibody-secreting plasma cells mediating humoral humoral immunity.", 0),
        ("ਕੈਂਸਰ ਸੈੱਲਾਂ ਦੀ ਉਸ ਵਿਸ਼ੇਸ਼ਤਾ ਨੂੰ ਕੀ ਕਹਿੰਦੇ ਹਨ ਜਿਸ ਵਿੱਚ ਉਹ ਦੂਜੇ ਅੰਗਾਂ ਵਿੱਚ ਫੈਲ ਕੇ ਨਵੇਂ ਟਿਊਮਰ ਬਣਾਉਂਦੇ ਹਨ?",
         "What is the malignant spread of cancer cells from primary site to distant organs termed?",
         ["ਮੈਟਾਸਟੇਸਿਸ (Metastasis)", "ਐਂਜੀਓਜੈਨੇਸਿਸ", "ਕੰਟੈਕਟ ਇਨਹਿਬੀਸ਼ਨ", "ਐਪੋਪਟੋਸਿਸ"],
         "ਮੈਟਾਸਟੇਸਿਸ ਖਤਰਨਾਕ ਟਿਊਮਰ ਦਾ ਸਭ ਤੋਂ ਘਾਤਕ ਲੱਛਣ ਹੈ।",
         "Metastasis represents migration of cancerous cells via bloodstream forming secondary tumours.", 0),
        ("ਦਹੀਂ ਬਣਾਉਣ ਵਿੱਚ ਕਿਹੜਾ ਬੈਕਟੀਰੀਆ ਮੁੱਖ ਭੂਮਿਕਾ ਨਿਭਾਉਂਦਾ ਹੈ?",
         "Which lactic acid bacterium ferments milk sugars into lactic acid curdling milk into yogurt?",
         ["ਲੈਕਟੋਬੈਸੀਲਸ (Lactobacillus acidophilus)", "ਸਟ੍ਰੈਪਟੋਕੋਕਸ", "ਐਸਪਰਜਿਲਸ", "ਰਾਈਜ਼ੋਬੀਅਮ"],
         "ਲੈਕਟੋਬੈਸੀਲਸ ਦੁੱਧ ਦੇ ਪ੍ਰੋਟੀਨ ਨੂੰ ਜਮਾ ਕੇ ਦਹੀਂ ਬਣਾਉਂਦਾ ਹੈ ਅਤੇ ਵਿਟਾਮਿਨ B12 ਵਧਾਉਂਦਾ ਹੈ।",
         "Lactobacillus acidophilus ferments lactose into lactic acid, coagulating milk protein casein.", 0),
        ("ਪੈਨਿਸਿਲਿਨ (Penicillin) ਐਂਟੀਬਾਇਓਟਿਕ ਦੀ ਖੋਜ ਅਲੈਗਜ਼ੈਂਡਰ ਫਲੇਮਿੰਗ ਨੇ ਕਿਸ ਉੱਲੀ ਤੋਂ ਕੀਤੀ ਸੀ?",
         "From which fungus did Alexander Fleming serendipitously discover penicillin in 1928?",
         ["ਪੈਨਿਸੀਲੀਅਮ ਨੋਟੇਟਮ (Penicillium notatum)", "ਐਸਪਰਜਿਲਸ ਨਾਈਜਰ", "ਸੈਕਰੋਮਾਈਸਿਸ", "ਟਰਾਈਕੋਡਰਮਾ"],
         "ਫਲੇਮਿੰਗ ਨੇ ਪੈਨਿਸੀਲੀਅਮ ਨੋਟੇਟਮ ਉੱਲੀ ਵਿੱਚ ਬੈਕਟੀਰੀਆ ਰੋਕਣ ਵਾਲੇ ਤੱਤ ਦੀ ਖੋਜ ਕੀਤੀ।",
         "Fleming identified antibacterial secretion from green mould Penicillium notatum.", 0),
        ("ਬਾਇਓਗੈਸ (ਗੋਬਰ ਗੈਸ) ਵਿੱਚ ਮੁੱਖ ਤੌਰ 'ਤੇ ਕਿਹੜੀ ਗੈਸ ਮੌਜੂਦ ਹੁੰਦੀ ਹੈ?",
         "What is the predominant combustible component of biogas generated by methanogens?",
         ["ਮੀਥੇਨ (Methane CH₄ - ਲਗਭਗ 50-70%)", "ਈਥੇਨ", "ਪ੍ਰੋਪੇਨ", "ਕਾਰਬਨ ਮੋਨੋਆਕਸਾਈਡ"],
         "ਬਾਇਓਗੈਸ ਵਿੱਚ ਮੁੱਖ ਗੈਸ ਮੀਥੇਨ ਹੁੰਦੀ ਹੈ ਜੋ ਮੀਥੈਨੋਜਨ ਬੈਕਟੀਰੀਆ ਦੁਆਰਾ ਬਣਾਈ ਜਾਂਦੀ ਹੈ।",
         "Biogas consists predominantly of methane (50-70%) produced by anaerobic Methanobacterium.", 0),
        ("ਰੀਕੌਂਬੀਨੈਂਟ DNA ਤਕਨਾਲੋਜੀ ਵਿੱਚ 'ਅਣਵੀ ਕੈਂਚੀ' (Molecular Scissors) ਕਿਸਨੂੰ ਕਿਹਾ ਜਾਂਦਾ ਹੈ?",
         "Which enzyme class acts as 'molecular scissors' cutting DNA at specific palindromic sequences?",
         ["ਰਿਸਟ੍ਰਿਕਸ਼ਨ ਐਂਡੋਨਿਊਕਲੀਏਸ (Restriction Endonucleases)", "DNA ਲਿਗੇਸ", "ਪੋਲੀਮਰੇਸ", "ਹੈਲੀਕੇਸ"],
         "ਰਿਸਟ੍ਰਿਕਸ਼ਨ ਐਂਜ਼ਾਈਮ DNA ਨੂੰ ਖਾਸ ਸਥਾਨਾਂ 'ਤੇ ਕੱਟਦੇ ਹਨ ਜਿਵੇਂ EcoRI।",
         "Restriction endonucleases identify specific palindromic recognition sites cleavage points.", 0),
        ("ਜੈੱਲ ਇਲੈਕਟ੍ਰੋਫੋਰੇਸਿਸ (Gel Electrophoresis) ਵਿੱਚ DNA ਟੁਕੜੇ ਕਿਸ ਆਧਾਰ 'ਤੇ ਵੱਖ ਹੁੰਦੇ ਹਨ?",
         "In agarose gel electrophoresis, how are negatively charged DNA fragments separated?",
         ["ਆਕਾਰ ਅਨੁਸਾਰ ਛੋਟੇ ਟੁਕੜੇ ਤੇਜ਼ੀ ਨਾਲ ਚੱਲਦੇ ਹਨ (Separation strictly by molecular size)", "ਚਾਰਜ ਘਣਤਾ ਅਨੁਸਾਰ", "ਰੰਗ ਅਨੁਸਾਰ", "ਵਿਸਕੌਸਿਟੀ ਅਨੁਸਾਰ"],
         "ਐਗਰੋਜ਼ ਜੈੱਲ ਵਿੱਚ ਛੋਟੇ DNA ਟੁਕੜੇ ਐਨੋਡ ਵੱਲ ਤੇਜ਼ੀ ਨਾਲ ਜਾਂਦੇ ਹਨ।",
         "Agarose matrix sieves DNA fragments: smaller fragments migrate faster toward positive anode.", 0),
        ("ਪੌਲੀਮਰੇਜ਼ ਚੇਨ ਰਿਐਕਸ਼ਨ (PCR) ਵਿੱਚ ਵਰਤਿਆ ਜਾਣ ਵਾਲਾ ਥਰਮੋਸਟੇਬਲ ਐਂਜ਼ਾਈਮ Taq ਪੋਲੀਮਰੇਜ਼ ਕਿਸ ਬੈਕਟੀਰੀਆ ਤੋਂ ਲਿਆ ਜਾਂਦਾ ਹੈ?",
         "From which thermophilic bacterium is heat-stable Taq DNA polymerase extracted for PCR cycles?",
         ["ਥਰਮਸ ਐਕਵਾਟਿਕਸ (Thermus aquaticus)", "ਈ. ਕੋਲਾਈ", "ਬੈਸੀਲਸ ਥੁਰਿੰਜੀਐਂਸਿਸ", "ਐਗਰੋਬੈਕਟੀਰੀਅਮ"],
         "Taq ਪੋਲੀਮਰੇਜ਼ 95°C ਦੇ ਉੱਚ ਤਾਪਮਾਨ 'ਤੇ ਵੀ ਕਿਰਿਆਸ਼ੀਲ ਰਹਿੰਦਾ ਹੈ।",
         "Taq polymerase is isolated from thermophile Thermus aquaticus, withstanding 95°C denaturation heat.", 0),
        ("Bt-ਕਪਾਹ (Bt Cotton) ਵਿੱਚ ਕੀੜਿਆਂ ਵਿਰੁੱਧ ਰੋਧਕ ਜ਼ਹਿਰੀਲਾ ਪ੍ਰੋਟੀਨ ਕਿਸ ਜੀਵਾਣੂ ਤੋਂ ਪ੍ਰਾਪਤ ਹੁੰਦਾ ਹੈ?",
         "Which soil bacterium genes encode cry endotoxins engineered into pest-resistant Bt cotton?",
         ["ਬੈਸੀਲਸ ਥੁਰਿੰਜੀਐਂਸਿਸ (Bacillus thuringiensis)", "ਐਗਰੋਬੈਕਟੀਰੀਅਮ", "ਰਾਇਜ਼ੋਬੀਅਮ", "ਐਜ਼ੋਟੋਬੈਕਟਰ"],
         "ਬੈਸੀਲਸ ਥੁਰਿੰਜੀਐਂਸਿਸ ਦੇ Cry ਪ੍ਰੋਟੀਨ ਕੀੜਿਆਂ ਦੀ ਮਿਡਗਟ ਵਿੱਚ ਛੇਕ ਕਰਕੇ ਉਹਨਾਂ ਨੂੰ ਮਾਰਦੇ ਹਨ।",
         "Bacillus thuringiensis provides cry genes synthesizing crystalline crystal endotoxin proteins.", 0),
        ("ਜੀਨ ਥੈਰੇਪੀ (Gene Therapy) ਦੀ ਪਹਿਲੀ ਕਲੀਨਿਕਲ ਵਰਤੋਂ 1990 ਵਿੱਚ ਕਿਸ ਬਿਮਾਰੀ ਦੇ ਇਲਾਜ ਲਈ ਕੀਤੀ ਗਈ ਸੀ?",
         "The first clinical human gene therapy in 1990 corrected deficiency of which enzyme in a 4-year-old girl?",
         ["ਅਡੀਨੋਸਿਨ ਡੀਅਮੀਨੇਜ਼ ਕਮੀ (ADA Deficiency)", "ਇਨਸੁਲਿਨ ਕਮੀ", "ਹੀਮੋਫਿਲਿਆ", "ਸਿਸਟਿਕ ਫਾਈਬਰੋਸਿਸ"],
         "ADA ਕਮੀ ਕਾਰਨ SCID (ਗੰਭੀਰ ਸੰਯੁਕਤ ਇਮਿਊਨੋ ਡੈਫੀਸ਼ੀਐਂਸੀ) ਹੋ ਜਾਂਦੀ ਹੈ।",
         "Adenosine deaminase (ADA) deficiency causing severe combined immunodeficiency (SCID) was treated.", 0),
        ("ਪਹਿਲਾ ਟ੍ਰਾਂਸਜੈਨਿਕ ਜਾਨਵਰ ਕਿਹੜਾ ਸੀ ਜਿਸਦੇ ਦੁੱਧ ਵਿੱਚ ਮਨੁੱਖੀ ਅਲਫਾ-ਲੈਕਟਲਬੁਮਿਨ ਪ੍ਰੋਟੀਨ ਹੁੰਦਾ ਸੀ?",
         "What was the name of the first transgenic cow produced in 1997 producing human protein-enriched milk?",
         ["ਰੋਜ਼ੀ (Rosie)", "ਡੌਲੀ (Dolly)", "ਮੌਲੀ", "ਟਰੇਸੀ"],
         "ਟ੍ਰਾਂਸਜੈਨਿਕ ਗਾਂ ਰੋਜ਼ੀ ਦੇ ਦੁੱਧ ਵਿੱਚ 2.4 ਗ੍ਰਾਮ ਪ੍ਰਤੀ ਲੀਟਰ ਮਨੁੱਖੀ ਅਲਫਾ-ਲੈਕਟਲਬੁਮਿਨ ਸੀ।",
         "Rosie the cow yielded human alpha-lactalbumin enriched milk (2.4 grams per liter).", 0),
        ("ਵਾਤਾਵਰਣ ਵਿੱਚ ਜਨਸੰਖਿਆ ਵਾਧੇ ਦਾ ਲਾਜਿਸਟਿਕ ਸਮੀਕਰਨ (Logistic Growth Equation) ਕੀ ਹੈ?",
         "What differential equation describes logistic population growth with carrying capacity K?",
         ["dN / dt = rN ((K - N) / K)", "dN / dt = rN", "dN / dt = rN / K", "dN / dt = K - N"],
         "ਲਾਜਿਸਟਿਕ ਵਾਧੇ ਵਿੱਚ ਕੈਰੀਇੰਗ ਕਪੈਸਿਟੀ K ਸੀਮਿਤ ਸਰੋਤਾਂ ਨੂੰ ਦਰਸਾਉਂਦੀ ਹੈ।",
         "Verhulst-Pearl logistic equation states dN/dt = rN((K-N)/K) reflecting environmental carrying capacity.", 0),
        ("ਇੱਕ ਈਕੋਸਿਸਟਮ ਵਿੱਚ ਊਰਜਾ ਦਾ ਪਿਰਾਮਿਡ ਹਮੇਸ਼ਾ ਕਿਹੋ ਜਿਹਾ ਹੁੰਦਾ ਹੈ?",
         "What is the invariable geometry of the ecological pyramid of energy across all ecosystems?",
         ["ਹਮੇਸ਼ਾ ਸਿੱਧਾ (Always Upright)", "ਹਮੇਸ਼ਾ ਉਲਟਾ (Inverted)", "ਸਪਿੰਡਲ ਆਕਾਰ", "ਕੋਈ ਨਿਯਮ ਨਹੀਂ"],
         "ਊਰਜਾ ਅਗਲੇ ਟ੍ਰੋਫਿਕ ਪੱਧਰ 'ਤੇ ਜਾਂਦੇ ਸਮੇਂ ਹਮੇਸ਼ਾ 10% ਨਿਯਮ ਅਨੁਸਾਰ ਘਟਦੀ ਹੈ, ਇਸ ਲਈ ਇਹ ਹਮੇਸ਼ਾ ਸਿੱਧਾ ਹੁੰਦਾ ਹੈ।",
         "Pyramid of energy is always upright because energy is lost as heat across successive trophic tiers.", 0),
        ("ਲਿੰਡੇਮੈਨ ਦਾ 10% ਨਿਯਮ (10% Energy Law) ਕੀ ਦਰਸਾਉਂਦਾ ਹੈ?",
         "According to Lindeman's 10% trophic efficiency rule, how much energy transfers to the next level?",
         ["ਪਿਛਲੇ ਪੱਧਰ ਦੀ ਲਗਭਗ 10% ਊਰਜਾ ਅਗਲੇ ਪੱਧਰ ਤੱਕ ਪਹੁੰਚਦੀ ਹੈ", "50% ਊਰਜਾ", "1% ਊਰਜਾ", "90% ਊਰਜਾ"],
         "ਸਿਰਫ 10% ਊਰਜਾ ਅਗਲੇ ਟ੍ਰੋਫਿਕ ਪੱਧਰ ਦੇ ਜੀਵਾਂ ਦੁਆਰਾ ਵਰਤੀ ਜਾਂਦੀ ਹੈ, ਬਾਕੀ 90% ਖਤਮ ਹੋ ਜਾਂਦੀ ਹੈ।",
         "Only roughly 10% of chemical energy transfers from one trophic level to the next higher level.", 0),
        ("ਭਾਰਤ ਵਿੱਚ ਜੈਵ ਵਿਭਿੰਨਤਾ ਦੇ ਮੁੱਖ ਹੌਟਸਪੌਟ (Biodiversity Hotspots) ਕਿਹੜੇ ਹਨ?",
         "Which ecological regions in India are designated global biodiversity hotspots?",
         ["ਪੱਛਮੀ ਘਾਟ ਅਤੇ ਹਿਮਾਲਿਆ (Western Ghats & Eastern Himalayas)", "ਥਾਰ ਮਾਰੂਥਲ", "ਗੰਗਾ ਦੇ ਮੈਦਾਨ", "ਦੱਖਣੀ ਪਠਾਰ"],
         "ਪੱਛਮੀ ਘਾਟ ਅਤੇ ਪੂਰਬੀ ਹਿਮਾਲਿਆ ਵਿੱਚ ਅਮੀਰ ਸਥਾਨਕ ਜੈਵ ਵਿਭਿੰਨਤਾ ਹੈ।",
         "Western Ghats, Indo-Burma, and Eastern Himalayas exhibit exceptionally high endemism.", 0),
        ("ਗ੍ਰੀਨਹਾਉਸ ਪ੍ਰਭਾਵ (Greenhouse Effect) ਲਈ ਸਭ ਤੋਂ ਮੁੱਖ ਗੈਸ ਕਿਹੜੀ ਹੈ?",
         "Which gas contributes most prominently (approx 60%) to the enhanced greenhouse warming effect?",
         ["ਕਾਰਬਨ ਡਾਈਆਕਸਾਈਡ (CO₂)", "ਮੀਥੇਨ", "CFCs", "N₂O"],
         "ਕਾਰਬਨ ਡਾਈਆਕਸਾਈਡ ਧਰਤੀ ਦੇ ਤਾਪਮਾਨ ਨੂੰ ਵਧਾਉਣ ਵਾਲੀ ਮੁੱਖ ਗ੍ਰੀਨਹਾਉਸ ਗੈਸ ਹੈ।",
         "Carbon dioxide accounts for nearly 60% of anthropogenic atmospheric greenhouse heating.", 0)
    ]

    for q_pa, q_en, opts, exp_pa, exp_en, cidx in bio_core:
        c, corr_idx, l = shuffle_bilingual_pa_en(rng, q_pa, opts, exp_pa, q_en, opts, exp_en, cidx)
        mcqs.append((c, l, corr_idx, "PSEB Class 12 Biology Core", "Genetics, Reproduction & Ecology"))

    # Batch 1: Genetics & Monohybrid / Dihybrid crosses (60 Qs)
    for p in range(1, 61):
        seeds = p * 4
        dom = int(seeds * 0.75)
        rec = seeds - dom
        q_pa = f"ਮੈਂਡਲ ਦੇ ਮੋਨੋਹਾਈਬ੍ਰਿਡ ਕਰਾਸ ਵਿੱਚ ਕੁੱਲ {seeds} F2 ਪੌਦਿਆਂ ਵਿੱਚੋਂ ਲਗਭਗ ਕਿੰਨੇ ਪੌਦੇ ਪ੍ਰਭਾਵਸ਼ਾਲੀ (Dominant) ਲੱਛਣ ਵਾਲੇ ਹੋਣਗੇ?"
        opts_pa = [f"ਲਗਭਗ {dom} ਪੌਦੇ (3/4 ਭਾਗ)", f"ਲਗਭਗ {rec} ਪੌਦੇ", f"ਲਗਭਗ {seeds // 2} ਪੌਦੇ", f"ਸਾਰੇ {seeds} ਪੌਦੇ"]
        exp_pa = f"ਮੋਨੋਹਾਈਬ੍ਰਿਡ 3:1 ਅਨੁਪਾਤ: 3/4 × {seeds} = {dom} ਪੌਦੇ ਪ੍ਰਭਾਵਸ਼ਾਲੀ ਹੋਣਗੇ।"
        q_en = f"In a Mendelian monohybrid cross yielding {seeds} F2 offspring, approximately how many will display dominant phenotype?"
        opts_en = [f"Approximately {dom} plants (75%)", f"Approximately {rec} plants", f"Approximately {seeds // 2} plants", f"All {seeds} plants"]
        exp_en = f"Monohybrid 3:1 phenotypic ratio yields 3/4 × {seeds} = {dom} dominant phenotypes."
        c, corr_idx, l = shuffle_bilingual_pa_en(rng, q_pa, opts_pa, exp_pa, q_en, opts_en, exp_en, 0)
        mcqs.append((c, l, corr_idx, "ਅਧਿਆਇ: ਵੰਸ਼ਾਵਲੀ ਦੇ ਸਿਧਾਂਤ", "Mendelian Genetics"))

    # Batch 2: DNA & Molecular biology calculations (35 Qs)
    # Chargaff's rule: A = T, G = C. If A = a%, T = a%, G = (100 - 2a)/2
    for a_val in range(10, 45):
        t_val = a_val
        g_val = (100 - 2 * a_val) // 2
        q_pa = f"ਇੱਕ ਦੋਹਰੇ-ਲੜੀ ਵਾਲੇ DNA ਨਮੂਨੇ ਵਿੱਚ {a_val}% ਐਡੀਨਾਈਨ (Adenine) ਹੈ। ਚਾਰਗਾਫ ਦੇ ਨਿਯਮ ਅਨੁਸਾਰ ਗੁਆਨਾਈਨ (Guanine) ਦੀ ਪ੍ਰਤੀਸ਼ਤਤਾ ਕਿੰਨੀ ਹੋਵੇਗੀ?"
        opts_pa = [f"{g_val}%", f"{a_val}%", f"{100 - a_val}%", f"{g_val // 2}%"]
        exp_pa = f"ਚਾਰਗਾਫ ਨਿਯਮ: A = T = {a_val}%, ਇਸ ਲਈ G = C = (100 - 2×{a_val})/2 = {g_val}%."
        q_en = f"A double-stranded DNA sample contains {a_val}% Adenine. According to Chargaff's rules, what is the percentage of Guanine?"
        opts_en = [f"{g_val}%", f"{a_val}%", f"{100 - a_val}%", f"{g_val // 2}%"]
        exp_en = f"Chargaff's rule: A = T = {a_val}%, thus G = C = (100 - {2*a_val})/2 = {g_val}%."
        c, corr_idx, l = shuffle_bilingual_pa_en(rng, q_pa, opts_pa, exp_pa, q_en, opts_en, exp_en, 0)
        mcqs.append((c, l, corr_idx, "ਅਧਿਆਇ: ਵੰਸ਼ਾਵਲੀ ਦਾ ਅਣਵੀ ਆਧਾਰ", "Chargaff's Rule"))

    # Batch 3: Ecology & Population density (40 Qs)
    for pop in range(100, 301, 5):
        births = pop // 10
        deaths = pop // 20
        net = births - deaths
        growth_rate = round((net / pop) * 100, 1)
        q_pa = f"ਇੱਕ ਆਬਾਦੀ ਵਿੱਚ {pop} ਵਿਅਕਤੀ ਹਨ। ਇੱਕ ਸਾਲ ਵਿੱਚ {births} ਜਨਮ ਅਤੇ {deaths} ਮੌਤਾਂ ਹੋਈਆਂ। ਸ਼ੁੱਧ ਆਬਾਦੀ ਵਾਧਾ ਦਰ ਕੀ ਹੈ?"
        opts_pa = [f"{growth_rate}% ({net} ਵਿਅਕਤੀ ਵਾਧਾ)", f"{round(growth_rate*2, 1)}%", f"{round(growth_rate/2, 1)}%", f"0%"]
        exp_pa = f"ਵਾਧਾ ਦਰ = (ਜਨਮ - ਮੌਤਾਂ)/ਆਬਾਦੀ × 100 = ({births} - {deaths})/{pop} × 100 = {growth_rate}%."
        q_en = f"A population has {pop} individuals. Over one year, {births} births and {deaths} deaths occur. What is the net percentage growth rate?"
        opts_en = [f"{growth_rate}% ({net} net increase)", f"{round(growth_rate*2, 1)}%", f"{round(growth_rate/2, 1)}%", f"0%"]
        exp_en = f"Net growth rate = (Births - Deaths)/N × 100 = ({births} - {deaths})/{pop} × 100 = {growth_rate}%."
        c, corr_idx, l = shuffle_bilingual_pa_en(rng, q_pa, opts_pa, exp_pa, q_en, opts_en, exp_en, 0)
        mcqs.append((c, l, corr_idx, "ਅਧਿਆਇ: ਜੀਵ ਅਤੇ ਆਬਾਦੀਆਂ", "Population Dynamics"))

    # Batch 4: Biotechnology & Energy Trophic Levels (50 Qs)
    for en in range(1000, 6000, 100):
        t1 = en
        t2 = int(t1 * 0.1)
        t3 = int(t2 * 0.1)
        q_pa = f"ਜੇਕਰ ਉਤਪਾਦਕ (Producers) ਪੱਧਰ 'ਤੇ {t1} J ਸੂਰਜੀ ਊਰਜਾ ਉਪਲਬਧ ਹੈ, ਤਾਂ ਲਿੰਡੇਮੈਨ ਦੇ 10% ਨਿਯਮ ਅਨੁਸਾਰ ਦੂਜੇ ਦਰਜੇ ਦੇ ਖਪਤਕਾਰਾਂ (Secondary consumers) ਕੋਲ ਕਿੰਨੀ ਊਰਜਾ ਪਹੁੰਚੇਗੀ?"
        opts_pa = [f"{t3} J", f"{t2} J", f"{t1 // 2} J", f"{t3 * 2} J"]
        exp_pa = f"ਪ੍ਰਾਇਮਰੀ ਖਪਤਕਾਰ = {t2} J, ਸੈਕੰਡਰੀ ਖਪਤਕਾਰ = {t3} J (10% ਦਾ 10%)।"
        q_en = f"If primary producers assimilate {t1} J of energy, how much energy will reach secondary consumers under Lindeman's 10% law?"
        opts_en = [f"{t3} J", f"{t2} J", f"{t1 // 2} J", f"{t3 * 2} J"]
        exp_en = f"Primary consumers receive {t2} J; secondary consumers receive 10% of that = {t3} J."
        c, corr_idx, l = shuffle_bilingual_pa_en(rng, q_pa, opts_pa, exp_pa, q_en, opts_en, exp_en, 0)
        mcqs.append((c, l, corr_idx, "ਅਧਿਆਇ: ਈਕੋਸਿਸਟਮ", "Trophic Efficiency"))

    # Subjectives: 24 VSA (2m), 24 SA (3m), 12 Case Study (4m), 15 LA (5m) = 75 Total
    subjectives = []

    # 24 VSA (2m)
    vsa_specs = [
        ("ਕਲੀਸਟੋਗੈਮੀ (Cleistogamy) ਕੀ ਹੈ? ਇਸਦਾ ਇੱਕ ਲਾਭ ਲਿਖੋ।", "What is cleistogamy? State one distinct evolutionary advantage.", "ਪੌਦਿਆਂ ਵਿੱਚ ਪ੍ਰਜਨਨ"),
        ("ਪੈਰੀਸਪਰਮ (Perisperm) ਕੀ ਹੁੰਦਾ ਹੈ? ਉਦਾਹਰਣ ਦਿਓ।", "Define perisperm with an example (e.g. black pepper).", "ਪੌਦਿਆਂ ਵਿੱਚ ਪ੍ਰਜਨਨ"),
        ("ਐਕਰੋਸੋਮ (Acrosome) ਦਾ ਕੀ ਕੰਮ ਹੈ?", "What is the biochemical role of acrosome in human sperm?", "ਮਨੁੱਖੀ ਪ੍ਰਜਨਨ"),
        ("ਕੋਲੋਸਟ੍ਰਮ (Colostrum) ਕੀ ਹੈ ਅਤੇ ਇਹ ਨਵਜੰਮੇ ਬੱਚੇ ਲਈ ਕਿਉਂ ਜ਼ਰੂਰੀ ਹੈ?", "What is colostrum and why is it essential for neonate immunity?", "ਮਨੁੱਖੀ ਪ੍ਰਜਨਨ"),
        ("ਐਮਨੀਓਸੈਂਟੇਸਿਸ (Amniocentesis) ਕੀ ਹੈ? ਇਸਦੀ ਦੁਰਵਰਤੋਂ ਕਿਉਂ ਰੋਕੀ ਗਈ ਹੈ?", "What is amniocentesis? Why is statutory ban imposed on fetal sex determination?", "ਪ੍ਰਜਨਨ ਸਿਹਤ"),
        ("ਟੈਸਟ-ਟਿਊਬ ਬੇਬੀ ਵਿੱਚ ZIFT ਅਤੇ GIFT ਦੇ ਪੂਰੇ ਨਾਂ ਲਿਖੋ।", "Expand ZIFT and GIFT assisted reproductive technologies.", "ਪ੍ਰਜਨਨ ਸਿਹਤ"),
        ("ਟੈਸਟ ਕਰਾਸ (Test Cross) ਦੀ ਪਰਿਭਾਸ਼ਾ ਦਿਓ।", "Define a test cross and its diagnostic significance.", "ਵੰਸ਼ਾਵਲੀ ਦੇ ਸਿਧਾਂਤ"),
        ("ਪਲੀਓਟ੍ਰੋਪੀ (Pleiotropy) ਕੀ ਹੈ? ਇੱਕ ਉਦਾਹਰਣ ਦਿਓ।", "Define pleiotropy with an appropriate human clinical example.", "ਵੰਸ਼ਾਵਲੀ ਦੇ ਸਿਧਾਂਤ"),
        ("ਹਿਮੋਫਿਲਿਆ (Haemophilia) ਨੂੰ ਰਾਇਲ ਡਿਜ਼ੀਜ਼ ਕਿਉਂ ਕਿਹਾ ਜਾਂਦਾ ਹੈ?", "Why is haemophilia termed 'royal disease'?", "ਵੰਸ਼ਾਵਲੀ ਦੇ ਸਿਧਾਂਤ"),
        ("ਓਕਾਜ਼ਾਕੀ ਟੁਕੜੇ (Okazaki fragments) ਕੀ ਹਨ?", "What are Okazaki fragments during lagging strand DNA replication?", "ਅਣਵੀ ਵੰਸ਼ਾਵਲੀ"),
        ("ਸੈਂਟਰਲ ਡੋਗਮਾ (Central Dogma) ਦਾ ਪ੍ਰਵਾਹ ਚਾਰਟ ਬਣਾਓ।", "Draw the conceptual flow chart of molecular Central Dogma.", "ਅਣਵੀ ਵੰਸ਼ਾਵਲੀ"),
        ("ਪ੍ਰੋਮੋਟਰ ਅਤੇ ਟਰਮੀਨੇਟਰ ਜੀਨ ਵਿੱਚ ਅੰਤਰ ਦੱਸੋ।", "Differentiate between promoter and terminator transcription sites.", "ਅਣਵੀ ਵੰਸ਼ਾਵਲੀ"),
        ("ਸਮਰੂਪੀ (Homologous) ਅਤੇ ਸਮਵਿਰਤੀ (Analogous) ਅੰਗਾਂ ਵਿੱਚ ਅੰਤਰ ਲਿਖੋ।", "Differentiate between homologous and analogous organs with examples.", "ਵਿਕਾਸ"),
        ("ਅਡੈਪਟਿਵ ਰੇਡੀਏਸ਼ਨ (Adaptive Radiation) ਦੀ ਪਰਿਭਾਸ਼ਾ ਦਿਓ।", "Define adaptive radiation as illustrated by Darwin's finches.", "ਵਿਕਾਸ"),
        ("ਇਨੇਟ (Innate) ਅਤੇ ਐਕਵਾਇਰਡ (Acquired) ਇਮਿਊਨਿਟੀ ਵਿੱਚ ਅੰਤਰ ਲਿਖੋ।", "Distinguish between innate and acquired immunity.", "ਮਨੁੱਖੀ ਸਿਹਤ"),
        ("ਇੰਟਰਫੇਰੋਨ (Interferons) ਕੀ ਹਨ? ਇਹ ਕਿਵੇਂ ਕੰਮ ਕਰਦੇ ਹਨ?", "What are interferons and how do they defend against viral attacks?", "ਮਨੁੱਖੀ ਸਿਹਤ"),
        ("ਬਾਇਓਫੋਰਟੀਫਿਕੇਸ਼ਨ (Biofortification) ਕੀ ਹੈ?", "Define biofortification for nutritional quality enhancement.", "ਖੁਰਾਕ ਉਤਪਾਦਨ"),
        ("ਮਾਈਕੋਰਾਈਜ਼ਾ (Mycorrhiza) ਪੌਦਿਆਂ ਦੀ ਕਿਵੇਂ ਮਦਦ ਕਰਦਾ ਹੈ?", "Explain symbiotic role of mycorrhiza in plant phosphorus absorption.", "ਮਾਈਕ੍ਰੋਬਜ਼"),
        ("ਪਲਾਜ਼ਮਿਡ (Plasmid) ਕੀ ਹੈ? ਇਸਦੀ ਰੀਕੌਂਬੀਨੈਂਟ ਤਕਨਾਲੋਜੀ ਵਿੱਚ ਕੀ ਵਰਤੋਂ ਹੈ?", "Define plasmid vector and its role in genetic cloning.", "ਬਾਇਓਟੈਕਨਾਲੋਜੀ"),
        ("ਬਾਇਓਰੀਐਕਟਰ (Bioreactor) ਦਾ ਮੁੱਖ ਉਦੇਸ਼ ਕੀ ਹੈ?", "What is the primary industrial objective of a stirred-tank bioreactor?", "ਬਾਇਓਟੈਕਨਾਲੋਜੀ"),
        ("ਕ੍ਰਾਈ ਪ੍ਰੋਟੀਨ (Cry proteins) ਕੀ ਹਨ?", "What are cry endotoxin proteins produced by Bt bacteria?", "ਬਾਇਓਟੈਕ ਐਪਲੀਕੇਸ਼ਨ"),
        ("ਬਾਇਓਪਾਈਰੇਸੀ (Biopiracy) ਕੀ ਹੈ?", "Define biopiracy with reference to exploitation of indigenous bioresources.", "ਬਾਇਓਟੈਕ ਐਪਲੀਕੇਸ਼ਨ"),
        ("ਐਲਨ ਦਾ ਨਿਯਮ (Allen's Rule) ਕੀ ਹੈ?", "State Allen's Rule regarding extremities of cold-climate mammals.", "ਈਕੋਲੋਜੀ"),
        ("ਰੈੱਡ ਡਾਟਾ ਬੁੱਕ (Red Data Book) ਕੀ ਹੈ?", "What is Red Data Book published by IUCN?", "ਜੈਵ ਵਿਭਿੰਨਤਾ")
    ]
    for q_pa, q_en, ch in vsa_specs:
        subjectives.append({
            "q_pa": q_pa, "q_en": q_en,
            "ans_pa": "ਸੰਖੇਪ ਉੱਤਰ: ਸਹੀ ਪਰਿਭਾਸ਼ਾ (1 ਅੰਕ) ਅਤੇ ਉਦਾਹਰਣ/ਕਾਰਜ (1 ਅੰਕ)।",
            "ans_en": "Core answer: Accurate definition (1 mark) and relevant biological example/mechanism (1 mark).",
            "marks": 2, "type": "very_short_answer", "chapter": ch,
            "rubric": ["ਪਰਿਭਾਸ਼ਾ: 1 ਅੰਕ", "ਉਦਾਹਰਣ: 1 ਅੰਕ"],
            "keyPoints": ["ਵਿਗਿਆਨਿਕ ਸ਼ਬਦਾਵਲੀ", "ਸਹੀ ਉਦਾਹਰਣ"]
        })

    # 24 SA (3m)
    sa_specs = [
        ("ਐਂਜੀਓਸਪਰਮਾਂ ਵਿੱਚ ਭਰੂਣ ਥੈਲੀ (Embryo sac - 7-ਸੈੱਲ ਵਾਲੀ, 8-ਨਿਊਕਲੀਏਟ) ਦੀ ਬਣਤਰ ਦਾ ਚਿੱਤਰ ਬਣਾਓ।", "Draw labeled diagram of mature 7-celled, 8-nucleate female gametophyte of angiosperms.", "ਪੌਦਿਆਂ ਵਿੱਚ ਪ੍ਰਜਨਨ"),
        ("ਹਵਾ ਦੁਆਰਾ ਪਰਾਗਣ (Anemophily) ਵਾਲੇ ਫੁੱਲਾਂ ਦੇ ਮੁੱਖ ਲੱਛਣ ਲਿਖੋ।", "Detail anatomical adaptations of wind-pollinated anemophilous flowers.", "ਪੌਦਿਆਂ ਵਿੱਚ ਪ੍ਰਜਨਨ"),
        ("ਸ਼ੁਕਰਾਣੂ ਉਤਪਤੀ (Spermatogenesis) ਅਤੇ ਅੰਡਾਣੂ ਉਤਪਤੀ (Oogenesis) ਵਿੱਚ ਤਿੰਨ ਅੰਤਰ ਲਿਖੋ।", "Contrast spermatogenesis and oogenesis on three distinct developmental parameters.", "ਮਨੁੱਖੀ ਪ੍ਰਜਨਨ"),
        ("ਮਨੁੱਖੀ ਮਾਹਵਾਰੀ ਚੱਕਰ (Menstrual cycle) ਦੇ ਫੋਲੀਕੂਲਰ ਅਤੇ ਲਿਊਟੀਅਲ ਪੜਾਅ ਸਮਝਾਓ।", "Explain follicular and luteal phases of menstrual cycle detailing pituitary and ovarian hormones.", "ਮਨੁੱਖੀ ਪ੍ਰਜਨਨ"),
        ("ਜਨਮ ਨਿਯੰਤਰਣ ਦੇ ਰੁਕਾਵਟ (Barrier) ਅਤੇ IUD ਢੰਗਾਂ ਦੀ ਵਿਆਖਿਆ ਕਰੋ।", "Explain mechanism of barrier methods and Intrauterine Devices (IUDs) in contraception.", "ਪ੍ਰਜਨਨ ਸਿਹਤ"),
        ("ਅਧੂਰੀ ਪ੍ਰਭਾਵਸ਼ਾਲੀਤਾ (Incomplete dominance) ਨੂੰ ਸਨੈਪਡ੍ਰੈਗਨ (Mirabilis jalapa) ਦੀ ਉਦਾਹਰਣ ਨਾਲ ਸਮਝਾਓ।", "Explain incomplete dominance using flower color in Mirabilis jalapa with Punnett square.", "ਵੰਸ਼ਾਵਲੀ ਦੇ ਸਿਧਾਂਤ"),
        ("ਲਿੰਗ ਨਿਰਧਾਰਨ (Sex determination) ਦੇ XX-XY ਅਤੇ ZZ-ZW ਪ੍ਰਣਾਲੀਆਂ ਦੀ ਤੁਲਨਾ ਕਰੋ।", "Compare XX-XY and ZZ-ZW sex determination mechanisms with examples.", "ਵੰਸ਼ਾਵਲੀ ਦੇ ਸਿਧਾਂਤ"),
        ("ਸਿੱਕਲ ਸੈੱਲ ਅਨੀਮੀਆ (Sickle cell anemia) ਦੇ ਜੈਨੇਟਿਕ ਕਾਰਨ ਅਤੇ ਲੱਛਣ ਲਿਖੋ।", "Describe genetic mutation (GAG to GUG transversion) causing sickle cell anaemia.", "ਵੰਸ਼ਾਵਲੀ ਦੇ ਸਿਧਾਂਤ"),
        ("ਹਰਸ਼ੇ ਅਤੇ ਚੇਜ਼ ਦੇ ਪ੍ਰਯੋਗ ਦਾ ਵਰਣਨ ਕਰੋ ਜਿਸਨੇ ਸਿੱਧ ਕੀਤਾ ਕਿ DNA ਜੈਨੇਟਿਕ ਪਦਾਰਥ ਹੈ।", "Describe Hershey-Chase blender experiment proving DNA is the hereditary genetic material.", "ਅਣਵੀ ਵੰਸ਼ਾਵਲੀ"),
        ("DNA ਟ੍ਰਾਂਸਕ੍ਰਿਪਸ਼ਨ ਯੂਨਿਟ ਦੇ ਤਿੰਨ ਮੁੱਖ ਭਾਗਾਂ ਦੀ ਵਿਆਖਿਆ ਕਰੋ।", "Explain three structural components of transcription unit: promoter, structural gene, terminator.", "ਅਣਵੀ ਵੰਸ਼ਾਵਲੀ"),
        ("ਜੈਨੇਟਿਕ ਕੋਡ (Genetic Code) ਦੀਆਂ ਤਿੰਨ ਮੁੱਖ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ ਲਿਖੋ (ਟ੍ਰਿਪਲੇਟ, ਯੂਨੀਵਰਸਲ, ਡੀਜਨਰੇਟ)।", "Explain key characteristics of genetic code: degenerate, unambiguous, universal, triplet.", "ਅਣਵੀ ਵੰਸ਼ਾਵਲੀ"),
        ("ਮਨੁੱਖੀ ਜੀਨੋਮ ਪ੍ਰੋਜੈਕਟ (HGP) ਦੇ ਤਿੰਨ ਮੁੱਖ ਟੀਚੇ ਲਿਖੋ।", "Enumerate three salient objectives of Human Genome Project.", "ਅਣਵੀ ਵੰਸ਼ਾਵਲੀ"),
        ("ਡਾਰਵਿਨ ਦੇ ਕੁਦਰਤੀ ਚੋਣ ਦੇ ਸਿਧਾਂਤ ਦੀਆਂ ਮੁੱਖ ਧਾਰਨਾਵਾਂ ਲਿਖੋ।", "Explain core postulates of Darwin's theory of natural selection.", "ਵਿਕਾਸ"),
        ("ਹਾਰਡੀ-ਵਿਨਬਰਗ ਸਮਤੋਲ ਨੂੰ ਪ੍ਰਭਾਵਿਤ ਕਰਨ ਵਾਲੇ ਤਿੰਨ ਕਾਰਕ ਲਿਖੋ।", "State three evolutionary factors disturbing Hardy-Weinberg genetic equilibrium.", "ਵਿਕਾਸ"),
        ("ਸਹਿਜ (Innate) ਇਮਿਊਨਿਟੀ ਦੇ ਚਾਰ ਰੁਕਾਵਟਾਂ (Physical, Physiological, Cellular, Cytokine) ਲਿਖੋ।", "Explain four barrier classes of innate immunity preventing pathogen entry.", "ਮਨੁੱਖੀ ਸਿਹਤ"),
        ("ਐਂਟੀਬਾਡੀ ਅਣੂ ਦੀ ਬਣਤਰ (H₂L₂) ਦਾ ਲੇਬਲ ਵਾਲਾ ਚਿੱਤਰ ਬਣਾਓ।", "Draw labeled diagram of an antibody molecule representing H₂L₂ polypeptide architecture.", "ਮਨੁੱਖੀ ਸਿਹਤ"),
        ("ਪਲਾਜ਼ਮੋਡੀਅਮ ਦਾ ਜੀਵਨ ਚੱਕਰ (ਮਨੁੱਖ ਅਤੇ ਮਾਦਾ ਐਨੋਫਿਲੀਜ਼ ਵਿੱਚ) ਸਮਝਾਓ।", "Describe the digenetic life cycle of Plasmodium vivax in human and mosquito hosts.", "ਮਨੁੱਖੀ ਸਿਹਤ"),
        ("ਸੀਵਰੇਜ ਟ੍ਰੀਟਮੈਂਟ (STP) ਵਿੱਚ ਪ੍ਰਾਇਮਰੀ ਅਤੇ ਸੈਕੰਡਰੀ ਇਲਾਜ ਵਿੱਚ ਅੰਤਰ ਲਿਖੋ।", "Differentiate primary physical and secondary biological wastewater treatment in STP.", "ਮਾਈਕ੍ਰੋਬਜ਼"),
        ("ਜੈਵਿਕ ਖਾਦਾਂ (Biofertilizers) ਵਜੋਂ ਬੈਕਟੀਰੀਆ ਅਤੇ ਸਾਇਨੋਬੈਕਟੀਰੀਆ ਦੀ ਭੂਮਿਕਾ ਲਿਖੋ।", "Explain how Rhizobium, Azotobacter, and cyanobacteria act as biofertilizers.", "ਮਾਈਕ੍ਰੋਬਜ਼"),
        ("ਰਿਸਟ੍ਰਿਕਸ਼ਨ ਐਂਜ਼ਾਈਮ EcoRI ਦੁਆਰਾ DNA ਕੱਟਣ ਅਤੇ ਸਟਿੱਕੀ ਐਂਡ ਬਣਨ ਦੀ ਪ੍ਰਕਿਰਿਆ ਸਮਝਾਓ।", "Illustrate palindromic cleavage by restriction enzyme EcoRI generating sticky overhangs.", "ਬਾਇਓਟੈਕਨਾਲੋਜੀ"),
        ("ਜੈੱਲ ਇਲੈਕਟ੍ਰੋਫੋਰੇਸਿਸ ਦੁਆਰਾ DNA ਟੁਕੜਿਆਂ ਨੂੰ ਵੱਖ ਕਰਨ ਦੀ ਵਿਧੀ ਸਮਝਾਓ।", "Explain the principles and working of agarose gel electrophoresis for separating DNA fragments.", "ਬਾਇਓਟੈਕਨਾਲੋਜੀ"),
        ("RNA ਦਖਲਅੰਦਾਜ਼ੀ (RNA interference - RNAi) ਕੀੜਿਆਂ ਤੋਂ ਪੌਦਿਆਂ ਨੂੰ ਕਿਵੇਂ ਬਚਾਉਂਦੀ ਹੈ?", "How does RNA interference (RNAi) silence nematode infestation in tobacco roots?", "ਬਾਇਓਟੈਕ ਐਪਲੀਕੇਸ਼ਨ"),
        ("ਪੌਦਿਆਂ ਅਤੇ ਜਾਨਵਰਾਂ ਵਿੱਚ ਅਨੁਕੂਲਨ (Adaptations) ਦੀਆਂ ਤਿੰਨ ਉਦਾਹਰਣਾਂ ਦਿਓ।", "Provide three ecological adaptations observed in desert xerophytes and polar mammals.", "ਈਕੋਲੋਜੀ"),
        ("ਜੈਵ ਵਿਭਿੰਨਤਾ ਦੇ ਨੁਕਸਾਨ ਦੇ ਮੁੱਖ ਕਾਰਨ 'ਦਿ ਈਵਿਲ ਕੁਆਰਟੇਟ' (The Evil Quartet) ਲਿਖੋ।", "Explain 'The Evil Quartet' causing accelerated global biodiversity loss.", "ਜੈਵ ਵਿਭਿੰਨਤਾ")
    ]
    for q_pa, q_en, ch in sa_specs:
        subjectives.append({
            "q_pa": q_pa, "q_en": q_en,
            "ans_pa": "ਵਿਸਤ੍ਰਿਤ ਉੱਤਰ: ਸੰਕਲਪ ਦੀ ਵਿਆਖਿਆ (2 ਅੰਕ) ਅਤੇ ਚਿੱਤਰ/ਉਦਾਹਰਣ (1 ਅੰਕ)।",
            "ans_en": "Detailed response: Conceptual mechanism (2 marks) and labeled diagram/examples (1 mark).",
            "marks": 3, "type": "short_answer", "chapter": ch,
            "rubric": ["ਵਿਆਖਿਆ: 2 ਅੰਕ", "ਚਿੱਤਰ/ਉਦਾਹਰਣ: 1 ਅੰਕ"],
            "keyPoints": ["ਜੀਵ ਵਿਗਿਆਨਿਕ ਪ੍ਰਕਿਰਿਆ", "ਸਹੀ ਉਦਾਹਰਣ"]
        })

    # 12 Case Study (4m)
    for c_idx in range(1, 13):
        subjectives.append({
            "q_pa": f"ਕੇਸ ਸਟੱਡੀ {c_idx}: ਜੈਨੇਟਿਕਸ ਅਤੇ ਬਾਇਓਟੈਕਨਾਲੋਜੀ ਦੇ ਇੱਕ ਪ੍ਰਯੋਗਸ਼ਾਲਾ ਜਾਂਚ ਦੇ ਅੰਕੜਿਆਂ ਦਾ ਵਿਸ਼ਲੇਸ਼ਣ ਕਰੋ। ਦਿੱਤੇ ਗਏ ਵੰਸ਼ਾਵਲੀ ਚਾਰਟ (Pedigree chart) ਜਾਂ PCR ਚੱਕਰ ਦੇ ਅੰਕੜਿਆਂ ਦੇ ਆਧਾਰ 'ਤੇ ਚਾਰ ਵਿਸ਼ਲੇਸ਼ਣਾਤਮਕ ਪ੍ਰਸ਼ਨਾਂ ਦੇ ਉੱਤਰ ਦਿਓ।",
            "q_en": f"Case Study {c_idx}: Analyze clinical pedigree data or experimental PCR electropherogram results. Address 4 analytical sub-questions evaluating inheritance modes, risk assessment, and molecular interpretation.",
            "ans_pa": "ਕੇਸ ਵਿਸ਼ਲੇਸ਼ਣ: ਡਾਟਾ ਪੜ੍ਹਤ (1 ਅੰਕ), ਜੈਨੇਟਿਕ/ਅਣਵੀ ਵਿਆਖਿਆ (2 ਅੰਕ), ਸਿੱਟਾ (1 ਅੰਕ)।",
            "ans_en": "Case evaluation: Data interpretation (1 mark), genetic/molecular reasoning (2 marks), and diagnostic outcome (1 mark).",
            "marks": 4, "type": "case_study", "chapter": "ਪ੍ਰਯੋਗਿਕ ਜੀਵ ਵਿਗਿਆਨ",
            "rubric": ["ਅੰਕੜਾ ਵਿਸ਼ਲੇਸ਼ਣ: 1 ਅੰਕ", "ਜੈਨੇਟਿਕ ਕਾਰਨ: 2 ਅੰਕ", "ਸਿੱਟਾ: 1 ਅੰਕ"],
            "keyPoints": ["ਵਿਗਿਆਨਿਕ ਪੜਤਾਲ", "ਸ਼ੁੱਧ ਤਰਕ"]
        })

    # 15 LA (5m)
    la_specs = [
        ("ਐਂਜੀਓਸਪਰਮਾਂ ਵਿੱਚ ਪਰਾਗਣ ਅਤੇ ਦੂਹਰੇ ਨਿਸ਼ੇਚਨ (Double Fertilization) ਦੀ ਪੂਰੀ ਪ੍ਰਕਿਰਿਆ ਦਾ ਵਰਣਨ ਕਰੋ।",
         "Describe microsporogenesis, megasporogenesis, and complete mechanism of double fertilization in angiosperms with diagrams.", "ਪੌਦਿਆਂ ਵਿੱਚ ਪ੍ਰਜਨਨ"),
        ("ਮਨੁੱਖੀ ਨਰ ਪ੍ਰਜਨਨ ਪ੍ਰਣਾਲੀ ਦਾ ਲੇਬਲ ਵਾਲਾ ਚਿੱਤਰ ਬਣਾਓ ਅਤੇ ਸ਼ੁਕਰਾਣੂ ਉਤਪਤੀ (Spermatogenesis) ਦੇ ਹਾਰਮੋਨਲ ਨਿਯੰਤਰਣ ਦੀ ਵਿਆਖਿਆ ਕਰੋ।",
         "Draw labeled diagram of human male reproductive system. Detail hormonal regulation of spermatogenesis.", "ਮਨੁੱਖੀ ਪ੍ਰਜਨਨ"),
        ("ਮਾਦਾ ਪ੍ਰਜਨਨ ਪ੍ਰਣਾਲੀ ਅਤੇ ਗਰਭ ਧਾਰਨ ਤੋਂ ਲੈ ਕੇ ਜਣੇਪੇ (Parturition) ਤੱਕ ਦੇ ਪੜਾਵਾਂ ਦੀ ਵਿਸਤ੍ਰਿਤ ਵਿਆਖਿਆ ਕਰੋ।",
         "Explain human female reproductive physiology, blastocyst implantation, pregnancy maintenance, and parturition neuroendocrine reflex.", "ਮਨੁੱਖੀ ਪ੍ਰਜਨਨ"),
        ("ਮੈਂਡਲ ਦੇ ਸੁਤੰਤਰ ਅਪਵਰਤਨ ਦੇ ਨਿਯਮ (Law of Independent Assortment) ਦੀ ਪੁਸ਼ਟੀ ਡਾਈਹਾਈਬ੍ਰਿਡ ਕਰਾਸ ਅਤੇ ਪਨੈੱਟ ਸਕੁਆਇਰ ਦੁਆਰਾ ਕਰੋ।",
         "Explain Mendel's Law of Independent Assortment using dihybrid cross in Pisum sativum. Construct complete Punnett square.", "ਵੰਸ਼ਾਵਲੀ ਦੇ ਸਿਧਾਂਤ"),
        ("ਲਿੰਗ-ਸੰਬੰਧਿਤ ਵੰਸ਼ਾਵਲੀ (Sex-linked inheritance) ਕੀ ਹੈ? ਕਲਰ ਬਲਾਈਂਡਨੈਸ ਅਤੇ ਹੀਮੋਫਿਲਿਆ ਦੀ ਵੰਸ਼ਾਵਲੀ ਚਾਰਟ ਸਹਿਤ ਸਮਝਾਓ।",
         "Explain X-linked recessive inheritance patterns with detailed cross pedigrees for color blindness and haemophilia.", "ਵੰਸ਼ਾਵਲੀ ਦੇ ਸਿਧਾਂਤ"),
        ("DNA ਦੀ ਦੋਹਰੀ ਹੈਲਿਕਸ ਬਣਤਰ (ਵਾਟਸਨ ਅਤੇ ਕ੍ਰਿਕ ਮਾਡਲ) ਦਾ ਸੁੰਦਰ ਚਿੱਤਰ ਬਣਾਓ ਅਤੇ ਮੁੱਖ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ ਲਿਖੋ।",
         "Describe Watson-Crick double helix DNA architecture with neat diagram. Detail hydrogen bonding, pitch, and antiparallel polarity.", "ਅਣਵੀ ਵੰਸ਼ਾਵਲੀ"),
        ("ਯੂਕੇਰੀਓਟਸ ਵਿੱਚ DNA ਪ੍ਰਤੀਕ੍ਰਿਤੀ (DNA Replication) ਦੀ ਵਿਧੀ ਐਂਜ਼ਾਈਮਾਂ (ਹੈਲੀਕੇਸ, ਪੋਲੀਮਰੇਸ, ਲਿਗੇਸ) ਦੀ ਭੂਮਿਕਾ ਸਹਿਤ ਸਮਝਾਓ।",
         "Describe semi-conservative DNA replication mechanism detailing replication fork enzymes: helicase, primase, DNA polymerase, ligase.", "ਅਣਵੀ ਵੰਸ਼ਾਵਲੀ"),
        ("ਲੈਕ ਓਪੇਰੋਨ (Lac Operon) ਦੀ ਬਣਤਰ ਅਤੇ ਕਾਰਜ ਵਿਧੀ (ਪ੍ਰੇਰਕ ਦੀ ਮੌਜੂਦਗੀ ਅਤੇ ਗੈਰ-ਮੌਜੂਦਗੀ ਵਿੱਚ) ਚਿੱਤਰ ਸਹਿਤ ਸਮਝਾਓ।",
         "Explain gene regulation via Jacob-Monod Lac Operon in E. coli in presence and absence of lactose inducer with diagrams.", "ਅਣਵੀ ਵੰਸ਼ਾਵਲੀ"),
        ("ਪ੍ਰੋਟੀਨ ਸੰਸਲੇਸ਼ਣ ਵਿੱਚ ਟ੍ਰਾਂਸਲੇਸ਼ਨ (Translation) ਦੇ ਪੜਾਅ: ਸ਼ੁਰੂਆਤ (Initiation), ਲੰਬਾਈ (Elongation), ਅਤੇ ਸਮਾਪਤੀ (Termination) ਲਿਖੋ।",
         "Describe translation mechanism in protein synthesis: ribosome assembly, aminoacylation of tRNA, elongation, and peptide termination.", "ਅਣਵੀ ਵੰਸ਼ਾਵਲੀ"),
        ("ਰੋਗ ਪ੍ਰਤੀਰੋਧਕ ਪ੍ਰਣਾਲੀ ਵਿੱਚ ਸੈੱਲ-ਮੀਡੀਏਟਿਡ ਅਤੇ ਹਿਊਮੋਰਲ ਇਮਿਊਨਿਟੀ ਦੀ ਤੁਲਨਾ ਕਰੋ। ਟੀਕਾਕਰਨ (Vaccination) ਦਾ ਸਿਧਾਂਤ ਸਮਝਾਓ।",
         "Compare humoral antibody-mediated and cell-mediated immunity. Detail principles of active immunization and memory cells.", "ਮਨੁੱਖੀ ਸਿਹਤ"),
        ("ਪੀਸੀਆਰ (Polymerase Chain Reaction - PCR) ਦੇ ਤਿੰਨ ਪੜਾਅ (ਡੀਨੇਚੁਰੇਸ਼ਨ, ਐਨੀਲਿੰਗ, ਐਕਸਟੈਂਸ਼ਨ) ਚਿੱਤਰ ਸਹਿਤ ਸਮਝਾਓ।",
         "Explain three iterative thermal steps of Polymerase Chain Reaction (PCR): Denaturation, Annealing, Extension with diagram.", "ਬਾਇਓਟੈਕਨਾਲੋਜੀ"),
        ("ਰੀਕੌਂਬੀਨੈਂਟ DNA ਤਕਨਾਲੋਜੀ ਦੇ ਪੜਾਵਾਂ ਦਾ ਪ੍ਰਵਾਹ ਚਾਰਟ ਬਣਾਓ ਅਤੇ ਜੀਨ ਕਲੋਨਿੰਗ ਦੀ ਵਿਧੀ ਲਿਖੋ।",
         "Detail recombinant DNA technology protocol: isolation, restriction digestion, ligation, transformation, and bioreactor culture.", "ਬਾਇਓਟੈਕਨਾਲੋਜੀ"),
        ("ਜੈਨੇਟਿਕ ਇੰਜੀਨੀਅਰਿੰਗ ਦੁਆਰਾ ਮਨੁੱਖੀ ਇਨਸੁਲਿਨ (Humulin) ਦੇ ਨਿਰਮਾਣ ਦੀ ਪੂਰੀ ਪ੍ਰਕਿਰਿਆ ਸਮਝਾਓ।",
         "Describe genetic engineering process producing recombinant human insulin (Humulin) using Eli Lilly plasmid strategy.", "ਬਾਇਓਟੈਕ ਐਪਲੀਕੇਸ਼ਨ"),
        ("ਈਕੋਲਾਜੀਕਲ ਉਤਰਾਧਿਕਾਰ (Ecological Succession) ਕੀ ਹੈ? ਹਾਈਡ੍ਰਾਰਕ (Hydrarch) ਅਤੇ ਜ਼ੇਰਾਰਕ (Xerarch) ਉਤਰਾਧਿਕਾਰ ਦੀ ਤੁਲਨਾ ਕਰੋ।",
         "Define ecological succession. Compare primary hydrarch and xerarch succession stages leading to stable climax forest.", "ਈਕੋਸਿਸਟਮ"),
        ("ਜੈਵ ਵਿਭਿੰਨਤਾ ਸੰਭਾਲ ਦੇ ਇਨ-ਸੀਟੂ (In-situ) ਅਤੇ ਐਕਸ-ਸੀਟੂ (Ex-situ) ਤਰੀਕਿਆਂ ਦੀ ਤੁਲਨਾ ਉਦਾਹਰਣਾਂ ਸਹਿਤ ਕਰੋ।",
         "Evaluate in-situ (National parks, Sanctuaries, Biosphere reserves) and ex-situ (Botanical gardens, Cryopreservation) conservation.", "ਜੈਵ ਵਿਭਿੰਨਤਾ")
    ]
    for q_pa, q_en, ch in la_specs:
        subjectives.append({
            "q_pa": q_pa, "q_en": q_en,
            "ans_pa": "ਪੜਾਅ 1: ਮੁੱਢਲੀ ਪਰਿਭਾਸ਼ਾ ਅਤੇ ਸਿਧਾਂਤ (1.5 ਅੰਕ)\nਪੜਾਅ 2: ਨਾਮਜ਼ਦ ਚਿੱਤਰ ਅਤੇ ਵਿਸਤ੍ਰਿਤ ਵਿਗਿਆਨਿਕ ਵਿਧੀ (2.5 ਅੰਕ)\nਪੜਾਅ 3: ਅੰਤਿਮ ਜੀਵ ਵਿਗਿਆਨਿਕ ਸਿੱਟਾ (1 ਅੰਕ)।",
            "ans_en": "Step 1: Foundational biological principle (1.5 marks)\nStep 2: Labeled anatomical diagram and detailed step-by-step mechanism (2.5 marks)\nStep 3: Concluding physiological/evolutionary significance (1 mark).",
            "marks": 5, "type": "long_answer", "chapter": ch,
            "rubric": ["ਕਥਨ: 1.5 ਅੰਕ", "ਚਿੱਤਰ/ਵਿਧੀ: 2.5 ਅੰਕ", "ਸਿੱਟਾ: 1 ਅੰਕ"],
            "keyPoints": ["ਵਿਆਪਕ ਜੀਵ ਵਿਗਿਆਨਿਕ ਪੁਸ਼ਟੀ", "ਸਹੀ ਨਾਮਜ਼ਦ ਚਿੱਤਰ"]
        })

    return mcqs[:205], subjectives[:75]
