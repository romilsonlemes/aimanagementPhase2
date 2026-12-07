# Dataset card and data dictionary

**Project:** NASA C-MAPSS FD001 predictive maintenance — Group 07  
**Owner:** Angel  
**Review:** Each data change  
**Status:** Phase 3 documentation draft; team review required. Candidate v0.1.0 remains release withheld.

## Dataset specification

| Item | Description |
| --- | --- |
| Name and source | NASA C-MAPSS FD001, turbofan engine degradation simulation (Saxena and Goebel, 2008). Files used were a public copy from Kaggle. |
| Content | Training: 20,631 rows, 100 engines, 128 to 362 cycles each (average 206). Test: 13,096 rows, 100 engines, 31 to 303 cycles. Official RUL file for test engines. 21 sensors and 3 operating settings per row. |
| Quality checks | No missing values, no duplicate rows and no gaps in cycle numbers. Counts match the published description. |
| Preparation | Seven sensors removed (s1, s5, s6, s10, s16, s18, s19). RUL target with cap 125. Rolling features from past cycles only. |
| Personal data | None. |
| Limitations | Simulated. One operating condition and one fault mode. Not representative of real fleets. Provenance to be confirmed by checksum. |
| To add | SHA-256 of each file and the date of download. |

## Data dictionary
| Field | Meaning |
| --- | --- |
| unit | Engine identifier; grouping only |
| cycle | Sequential operating cycle |
| setting1–setting3 | Simulated operating settings (verify exact code names) |
| s1–s21 | Simulated sensor channels; raw units not asserted |
| RUL | Remaining useful life in cycles; official test labels separate |

## Integrity evidence
Record source URL, download date and SHA-256 for train_FD001.txt, test_FD001.txt and RUL_FD001.txt. Figures 4–5 show reported checksum activity; independently verify against trusted source before closing V2. Never regenerate a reference manifest merely to bypass a mismatch.
