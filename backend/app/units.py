"""Extra unit spellings for cell counts.

Labs write the same count in many ways: 2.1 lakh/uL, 2.1 Lakhs/cu.mm,
13.6 x10^3/uL, 13.6 K/uL and 13600 cells/uL all mean one thing. Each factor
below converts the reported number into the catalogue unit for that test.
"""

COUNT_CONVERSIONS = {
    "wbc": {
        "10^3/ul": 1000.0,
        "x10^3/ul": 1000.0,
        "k/ul": 1000.0,
        "1000/ul": 1000.0,
        "10^3/cumm": 1000.0,
        "x10^3/cumm": 1000.0,
        "lakh/ul": 100000.0,
        "lakhs/ul": 100000.0,
        "lac/ul": 100000.0,
        # Counts printed per cubic millimetre are already cells per microlitre.
        "cumm": 1.0,
        "/cumm": 1.0,
        "cu.mm": 1.0,
        "/cu.mm": 1.0,
        "mm3": 1.0,
        "/mm3": 1.0,
    },
    "platelets": {
        "10^3/ul": 1000.0,
        "x10^3/ul": 1000.0,
        "k/ul": 1000.0,
        "10^3/cumm": 1000.0,
        "x10^3/cumm": 1000.0,
        "lakh/ul": 100000.0,
        "lakhs/ul": 100000.0,
        "lakh/cumm": 100000.0,
        "lakhs/cumm": 100000.0,
        "lakh/cu.mm": 100000.0,
        "lakhs/cu.mm": 100000.0,
        "lac/ul": 100000.0,
        "lacs/ul": 100000.0,
        "million/ul": 1000000.0,
        "million/cumm": 1000000.0,
        "cumm": 1.0,
        "/cumm": 1.0,
        "cu.mm": 1.0,
        "/cu.mm": 1.0,
        "mm3": 1.0,
        "/mm3": 1.0,
    },
    "rbc": {
        "10^6/ul": 1.0,
        "x10^6/ul": 1.0,
        "millions/ul": 1.0,
        "million/cumm": 1.0,
        "millions/cumm": 1.0,
        "million/cu.mm": 1.0,
    },
}
