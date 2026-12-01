# 🛠️ Cable Label Generator (Python)

[← Back to main](../../README.md)

I built this because labeling hundreds of outlets by hand in Excel invites typos, and in a hospital one wrong label can turn a 5-minute fix into an hour of tracing cables.

It generates labels in the format I used across five hospitals in Ica:

```
[SEDE]-[GDS-ID]-[SW##]-[##PS]-[J##]   →   HRI-GDS01-SW02-24PS-J07
```

## ✅ What it does

- Builds labels in bulk from a CSV file
- Checks every field (site code, ranges, zero-padding)
- Warns you about **duplicate labels** before they reach the field
- Validates a single label from the command line

## ▶️ How to use it

No external libraries needed (Python 3.9+).

```bash
# Print labels on screen
python label_generator.py sample_input.csv

# Save them to a CSV for the label printer
python label_generator.py sample_input.csv -o labels.csv

# Check one label
python label_generator.py --check HRI-GDS01-SW02-24PS-J07
```

### Example output

```
HRI-GDS01-SW01-01PS-J01      Emergencias - Triaje
HRI-GDS01-SW01-02PS-J02      Emergencias - Triaje
HRI-GDS01-SW02-24PS-J07      Admision
HSMS-GDS01-SW01-05PS-J05     Farmacia
HSJC-GDS02-SW01-12PS-J12     Laboratorio
HRCR-GDS01-SW01-03PS-J03     Consultorio externo 3
```

## 📥 Input format

| Column | Example | Notes |
|---|---|---|
| `sede` | `HRI` | 2–6 letters |
| `gds` | `1` | telecom room number |
| `switch` | `2` | switch number |
| `port` | `24` | patch panel port (1–48) |
| `jack` | `7` | outlet number |
| `location` | `Admision` | optional, for your records |

---

<sub>👤 **Germán León Galdos** · [✉️ german.leon@tecsup.edu.pe](mailto:german.leon@tecsup.edu.pe) · [💼 LinkedIn](https://www.linkedin.com/in/german-leon-7b19a3a8) · [🏅 Credly](https://www.credly.com/users/german-leon.ca4ab2c4/badges/credly) · [🌐 Website](https://germancillo19.github.io/german_leon/)</sub>
