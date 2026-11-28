# Kinesis

**A Fraud-Resistant, Self-Sustaining Move-to-Earn Platform**

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Project Status: Capstone-I Complete](https://img.shields.io/badge/Status-Capstone--I%20Complete-green)](docs/final_report/build/main.pdf)

---

## 📋 Project Overview

Kinesis is a blockchain-based move-to-earn (M2E) platform designed to address the two critical failures of earlier play-to-earn and move-to-earn systems:

1. **Unsustainable token economics** that lead to inflation-driven collapse
2. **Undetected reward fraud** from GPS spoofing, sensor manipulation, and bot farms

The platform fuses **on-chain wallet behavior analysis** with **off-chain phone sensor plausibility checks** in a multi-layer AI fraud detection engine, while implementing a **dual-token economy** with controlled issuance and multiple token sinks to prevent inflationary death spirals.

### Key Innovation

**Cross-modal fraud detection**: The first system to combine blockchain transaction patterns with smartphone motion sensor data to detect reward fraud that neither source can catch alone.

---

## 🎯 Project Status

**Phase**: Capstone-I (Design Phase) — ✅ **Submitted**  
**Next Phase**: Capstone-II (Implementation & Evaluation)  
**Timeline**: Jan 2026 – May 2027

### What's Complete

- ✅ Literature survey and research gap analysis
- ✅ Four-layer system architecture with 11 smart contracts
- ✅ Dual-token economic model (KGT governance + KUT utility)
- ✅ AI fraud detection engine design (fusion model B4)
- ✅ Data collection protocol and evaluation methodology
- ✅ Technology stack selection and justification
- ✅ Threat model and security analysis
- ✅ **[Final Report (88 pages)](docs/final_report/build/main.pdf)**

### What's Next (Capstone-II)

- [ ] Data collection (12 volunteers, ~55 hours of labeled sensor data)
- [ ] Baseline fraud detection models (B0–B3)
- [ ] Cross-modal fusion model training (B4) with LOSO/LODO/LOAO evaluation
- [ ] Smart contract deployment on Polygon Amoy testnet
- [ ] Hyperledger Fabric permissioned audit ledger
- [ ] Web dApp and Android mobile application
- [ ] Token economy simulation and parameter calibration
- [ ] End-to-end demonstration with live attack detection

---

## 🏗️ Architecture

Kinesis is a **four-layer system**:

### 1. User Layer
- **Web dApp**: Dashboard, DAO governance, voucher redemption
- **Android App**: Activity tracking using built-in phone sensors (accelerometer, gyroscope, GPS)

### 2. Verification Layer
- **Flask Backend**: Coordinates verification and reward issuance
- **AI Fraud Detection Engine**: Fuses on-chain wallet behavior with sensor plausibility
  - On-chain features: transaction frequency, volume, clustering, gas patterns
  - Off-chain features: accelerometer/gyroscope windows, GPS plausibility, step counter audit

### 3. Blockchain Layer
- **Polygon Amoy Testnet**: 11 Solidity smart contracts (ERC-20 tokens, rewards, treasury, games, DAO)
- **Chainlink VRF**: Provably fair randomness for game outcomes
- **ERC-4337 Paymaster**: Gasless onboarding for new users
- **Hyperledger Fabric**: Permissioned audit ledger (3 organizations, endorsement policy)

### 4. Output Layer
- Live dashboard with transaction history and fraud alerts
- DAO voting on treasury spending and emission parameters
- Voucher redemption (token sink)
- Throttling feedback loop: Flagged users receive reduced rewards

---

## 💰 Token Economics

### Dual-Token Model

| Token | Type | Supply | Purpose |
|-------|------|--------|---------|
| **KGT** (Kinesis Governance Token) | ERC-20 | Fixed supply | DAO voting power, staking |
| **KUT** (Kinesis Utility Token) | ERC-20 | Elastic supply | Rewards, games, NFTs, vouchers |

### KUT Issuance Rule
```
New KUT minted ONLY when:
  1. User submits a claim (sensor data + signature)
  2. Fraud engine returns ACCEPT verdict
  3. Backend signs attestation
  4. RewardManager contract verifies signature and mints tokens
```

### Token Sinks (Deflationary Mechanisms)
1. **Higher-stake games**: Users bet KUT, house takes fee
2. **Cosmetic NFTs**: Users buy profile NFTs with KUT
3. **Voucher redemption**: Users burn KUT for real-world vouchers

### Treasury Model
- Funded by: game fees, NFT sales, sponsor payments, voucher fees
- Controlled by: DAO governance via KGT voting
- Spends on: Paymaster deposits, staking rewards, operating costs

---

## 🛡️ Fraud Detection

### Five Baselines + Fusion Model

| Model | Description | Data Source |
|-------|-------------|-------------|
| **B0** | No detection (accept all) | — |
| **B1** | GPS-only (current M2E standard) | GPS coordinates |
| **B2** | Sensor-only (academic baseline) | Accelerometer + gyroscope |
| **B3** | On-chain only | Wallet transaction patterns |
| **B4** | **Cross-modal fusion** (proposed) | **B2 + B3 combined** |

### Decision Rule
```
ACCEPT  → Reward issued in full
HOLD    → Reward reduced by 50%, manual review queue
FLAG    → Reward withheld, wallet marked as suspicious
```

### Evaluation Metrics
- **Primary**: False blocks per device-hour (FB_h) on genuine activity
- **Co-primary**: Detection rate per attack type (DR_a) on fraud
- **Splits**: Leave-one-subject-out (LOSO), leave-one-device-out (LODO), leave-one-attack-type-out (LOAO)

---

## 🔬 Research Question

> **Does fusing on-chain wallet behavior with off-chain sensor plausibility reduce false blocks and improve fraud detection compared to either signal alone, under leave-one-subject-out, leave-one-device-out, and leave-one-attack-type-out evaluation?**

This will be answered in Capstone-II through controlled evaluation on 12 volunteers (55 hours genuine activity + scripted attacks).

---

## 🛠️ Technology Stack

### Blockchain & Smart Contracts
- **Solidity 0.8.x** – Smart contract language
- **Polygon Amoy Testnet** – EVM-compatible test network
- **Hardhat / Foundry** – Contract development and testing
- **Chainlink VRF** – Verifiable randomness for games
- **ERC-4337 (Account Abstraction)** – Paymaster for gasless transactions

### Permissioned Ledger
- **Hyperledger Fabric 2.5+** – Audit trail for fraud decisions
- **3 Organizations**: Backend, Auditor, DAO
- **Endorsement Policy**: 2-of-3 for HOLD/FLAG decisions

### Backend & ML
- **Flask (Python)** – Backend API
- **TensorFlow / PyTorch** – Fraud detection models
- **scikit-learn** – Feature engineering and baselines
- **pandas + NumPy** – Data preprocessing

### Mobile & Web
- **Kotlin + Jetpack Compose** – Android app (modular architecture)
- **React.js / Next.js** – Web dApp
- **web3.js / ethers.js** – Blockchain interaction
- **WalletConnect** – Wallet integration

### Data Collection
- **Android Sensor APIs**: Accelerometer (100 Hz), Gyroscope (100 Hz), GPS (1 Hz)
- **Custom Logger App**: Task-card-driven labeling, pseudonymous IDs
- **12 volunteers, 6 phone models, 55 hours** of labeled data planned

---

## 📂 Repository Structure

```
kinesis/
├── android/                    # Android data collection app + modules
│   ├── SensorFusionApp/        # Main logger app
│   ├── GpsOnlyApp/             # GPS-only baseline app
│   ├── core-model/             # Data models (Session, Bout, Label)
│   ├── core-runtime/           # Sensor runtime and storage
│   ├── engine-gps/             # GPS plausibility detector
│   ├── engine-physical/        # Accelerometer/gyro classifier
│   └── ui-shared/              # Shared UI components
├── ml/                         # Machine learning pipelines
│   ├── activity_classifier/    # HAR models (baseline B2)
│   ├── fusion_engine/          # Cross-modal fusion model (B4)
│   ├── gps_step_estimator/     # GPS-based step counter
│   ├── feature_extraction/     # Sensor and on-chain feature engineering
│   ├── preprocessing/          # Data cleaning and segmentation
│   ├── evaluation/             # LOSO/LODO/LOAO evaluation scripts
│   └── models/                 # Model architectures (checkpoints ignored)
├── datasets/                   # Public datasets (raw data ignored)
│   ├── uci_har/                # UCI Human Activity Recognition
│   ├── motionsense/            # MotionSense dataset (iOS)
│   ├── dryad/                  # Public GPS faker datasets
│   └── live_recordings/        # Volunteer data (private, local only)
├── results/                    # Experiment results and metrics
│   ├── metrics/                # Evaluation metrics (FB_h, DR_a)
│   ├── plots/                  # Confusion matrices, ROC curves
│   └── confusion_matrices/     # Per-model performance
├── docs/                       # Documentation and final report
│   ├── final_report/           # LaTeX source + submitted PDF
│   ├── PROJECT_BIBLE.md        # Single source of truth
│   ├── android_architecture.md # Android app design
│   ├── Kinesis Data Collection Protocol... # Data collection spec
│   ├── Major Project Docs/     # Reference presentations and abstracts
│   └── report_references/      # Peer reports (style reference)
├── .gitignore                  # Comprehensive ignore rules
└── README.md                   # This file
```

---

## 👥 Team

**Kinesis Development Team** — Capstone Project (2025–2027)  
**Mahatma Gandhi Institute of Technology, Hyderabad**

| Name | Roll Number | Role |
|------|-------------|------|
| **M. Jashwanth** | 2451-23-749-050 | Architecture, Smart Contracts, ML |
| **P. Samuel Vijay** | 2451-23-749-051 | Backend, Fraud Detection, Android |
| **A. Sriharsh** | 2451-23-749-060 | Web dApp, Token Economics, Data Collection |

**Guide**: [Guide Name]  
**Head of Department**: [HOD Name]

---

## 📄 License

This project is licensed under the **MIT License** – see the [LICENSE](LICENSE) file for details.

---

## 📚 Documentation

- **[Final Report (PDF)](docs/final_report/build/main.pdf)** – 88-page design document (Capstone-I submission)
- **[Project Bible](docs/PROJECT_BIBLE.md)** – Canonical design decisions and architecture
- **[Android Architecture](docs/android_architecture.md)** – Modular app design
- **[Data Collection Protocol](docs/Kinesis%20Data%20Collection%20Protocol%20and%20Logger%20Spec%20(v0.1).md)** – Volunteer session procedure

---

## 🚀 Getting Started (For Reviewers)

### View the Final Report
```bash
# Clone the repository
git clone https://github.com/psamuelvijay/Kinesis.git
cd Kinesis

# View the final report PDF
open docs/final_report/build/main.pdf  # macOS
xdg-open docs/final_report/build/main.pdf  # Linux
start docs/final_report/build/main.pdf  # Windows
```

### Build the LaTeX Report (Optional)
```bash
cd docs/final_report
latexmk -xelatex -interaction=nonstopmode -halt-on-error -outdir=build main.tex
```

### Explore the ML Code
```bash
# Create virtual environment
python -m venv .venv
source .venv/bin/activate  # Linux/macOS
.venv\Scripts\activate  # Windows

# Install dependencies (requirements.txt to be added in Capstone-II)
pip install tensorflow scikit-learn pandas numpy matplotlib
```

### Build the Android App
```bash
cd android
./gradlew :SensorFusionApp:assembleDebug
```

---

## 🔗 Related Repositories

- **[Kinesis-Data](https://github.com/[teammate-username]/Kinesis-data)** – Private data repository (managed by A. Sriharsh)

---

## 📞 Contact

For questions or collaboration inquiries:

- **Email**: [your-email@example.com]
- **GitHub Issues**: [https://github.com/psamuelvijay/Kinesis/issues](https://github.com/psamuelvijay/Kinesis/issues)

---

## 🙏 Acknowledgments

- **Literature Survey**: Built on the work of Yu et al. (2022), Lee et al. (2025), Anil et al. (2026), Direr et al. (2022), Kim et al. (2025)
- **Public Datasets**: UCI HAR, MotionSense, Dryad GPS faker datasets
- **Institutions**: Mahatma Gandhi Institute of Technology, Hyderabad

---

**Kinesis** – Moving toward a fraud-resistant, sustainable Web3 fitness economy.
