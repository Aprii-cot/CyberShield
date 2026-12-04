# CyberShield — Phishing URL Detection System

CyberShield is a rule-based web application built with Python and Flask that analyses website URLs and identifies potentially suspicious indicators.

It calculates a risk score based on URL characteristics and displays a risk level to help users assess potentially unsafe links.

## Application Screenshots

### Main Interface
![CyberShield Main Interface](screenshots/Screenshot_3.png)

### Scan Results
![CyberShield Scan Results](screenshots/Screenshot_4.png)

### Scan History
![CyberShield Scan History](screenshots/Screenshot_5.png)

## Features

- URL input and scanning
- Risk score calculation (0–100)
- Risk classification: Low, Medium, and High
- Detection of suspicious URL indicators
- Display of detected warnings
- Scan history for the latest 10 successful scans
- Option to clear scan history

## Technologies Used

- Python
- Flask
- HTML
- CSS
- `urllib.parse`
- `ipaddress`

## Detection Logic

CyberShield checks URLs for the following indicators:

| Indicator | Risk Points |
|---|---:|
| IP address instead of domain | +20 |
| HTTP instead of HTTPS | +15 |
| `@` symbol in URL | +20 |
| URL length greater than 75 characters | +10 |
| Each suspicious keyword found | +10 |
| More than 3 hostname parts | +15 |

Suspicious keywords checked:

`login`, `verify`, `account`, `password`, `bank`, `secure`

The total score is capped at 100.

### Risk Levels

- **Low:** 0–29
- **Medium:** 30–59
- **High:** 60–100

## Project Structure

```text
CyberShield/
│
├── app.py
├── detector.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── templates/
│   └── index.html
│
└── static/
    └── style.css
```

## How to Run the Project

### 1. Clone the repository

```bash
git clone https://github.com/Aprii-cot/CyberShield.git
```

### 2. Open the project folder

```bash
cd CyberShield
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the application

```bash
python app.py
```

### 5. Open in your browser

Visit:

`http://127.0.0.1:5000`

## Limitations

- Uses rule-based URL analysis rather than machine learning.
- Does not check live website reputation or external threat databases.
- Risk scores are heuristic indicators, not probabilities.
- A low score does not guarantee that a website is safe.

## Future Improvements

- Integration with external threat intelligence APIs.
- More advanced URL and domain analysis.
- Machine learning-based classification.
- Improved detection accuracy.

---

**CyberShield**  
*Check before you click.*