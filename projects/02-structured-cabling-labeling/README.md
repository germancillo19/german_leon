# 02 · Structured Cabling Labeling System (TIA-606-B)

[← Back to main](../../README.md)

## 🎯 The problem

In a hospital with hundreds of data outlets, an unlabeled or inconsistently labeled cable costs a technician hours. That's bad in any building and worse in a hospital, where downtime affects patient care. Each of the five hospitals needed a labeling system that is **identical in logic**, **readable by any technician** and **compliant with TIA-606-B**.

## 🏷️ The label format

```
[SEDE]-[GDS-ID]-[SW##]-[##PS]-[J##]
```

| Field | Meaning | Example |
|---|---|---|
| `SEDE` | Hospital code | `HRI` |
| `GDS-ID` | Telecom room / distribution point | `GDS01` |
| `SW##` | Switch number | `SW02` |
| `##PS` | Patch panel port | `24PS` |
| `J##` | Outlet / jack number | `J07` |

**Example:** `HRI-GDS01-SW02-24PS-J07` means Hospital Regional de Ica, telecom room 01, switch 02, port 24, jack 07.

## 🔧 What I delivered

- One labeling **workbook per hospital** (HRI, HSMS, HSJD, HSJC, HRCR), all following the same structure.
- Labels for both ends of every link: the patch panel and the outlet.
- Compliance with **TIA-606-B** (administration), **ANSI/TIA-568-C.2** (CAT6A performance), **NTP 339.100-2016** and **RM 076-2014-MINSA** (health facility rules).

## 🛠️ Automation

I wrote a Python tool that generates and validates these labels in bulk from a CSV file:
➡️ [tools/cable-label-generator](../../tools/cable-label-generator/)

## 🧠 Skills demonstrated

`TIA-606-B` `CAT6A` `Documentation` `Standardization` `Python automation`

---

<sub>👤 **Germán León Galdos** · [✉️ german.leon@tecsup.edu.pe](mailto:german.leon@tecsup.edu.pe) · [💼 LinkedIn](https://www.linkedin.com/in/german-leon-7b19a3a8) · [🏅 Credly](https://www.credly.com/users/german-leon.ca4ab2c4/badges/credly) · [🌐 Website](https://germancillo19.github.io/german_leon/)</sub>
