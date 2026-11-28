# Kinesis: Feature Classification by Information Source

**Purpose:** This table classifies every feature by its information source to ensure baseline independence and prevent contamination of the strictly on-chain (B3) and strictly sensor-based (B2) baselines.

---

## SENSOR-ONLY FEATURES (Baseline B2)

**Source:** Mobile application sensor data only  
**Table reference:** Table 8.3 (tab:sensor-features)  
**Used by:** B2 (sensor-only ML), B4 (fusion model)

| Feature Group | Examples | Information Source |
|---|---|---|
| Motion magnitude | Mean, SD, RMS, energy of acceleration and gyroscope magnitudes | Accelerometer + Gyroscope |
| Periodicity and cadence | Dominant frequency, spectral energy, spectral entropy, peak count, estimated steps/second | Accelerometer + Gyroscope |
| Location consistency | Speed and displacement from GPS, location accuracy, mock-provider flag | GPS/GNSS receiver |
| Speed against cadence | Speed implied by cadence vs speed from GPS | Accelerometer + GPS |
| Step consistency | OS step counter increments vs motion-estimated steps vs GPS distance | OS step counter + Accelerometer + GPS |

**Verification:** None of these features require blockchain or wallet data.

---

## ON-CHAIN-ONLY FEATURES (Baseline B3)

**Source:** Polygon Amoy smart-contract events and public blockchain data only  
**Table reference:** Table 8.1 (tab:onchain-features), **corrected version**  
**Used by:** B3 (on-chain-only ML), B4 (fusion model)

| Feature | Definition | Information Source |
|---|---|---|
| Reward claim interval | Mean and variance of time between successive claims | Smart-contract `RewardClaimed` events |
| Claim velocity | Claims per hour | Smart-contract `RewardClaimed` events |
| Wallet age and activity | Age of wallet, balance, prior activity | Blockchain transaction history |
| Transaction size, frequency and velocity | Value and rate of transfers | Blockchain transaction history |

**Verification:** 
- ✅ All features obtainable from public blockchain data
- ✅ No sensor data required
- ✅ No off-chain device identifiers required

**Removed from B3:**
- ❌ "Claim velocity compared with sensor-derived plausible steps" → moved to cross-modal features
- ❌ "Device install identifier for multi-wallet detection" → moved to cross-modal features

---

## CROSS-MODAL FEATURES (Fusion Model B4 Only)

**Source:** Requires both on-chain and off-chain information  
**Table reference:** Table 8.2 (tab:crossmodal-features), **NEW TABLE**  
**Used by:** B4 (fusion model) only

| Feature | Definition | Information Sources Required |
|---|---|---|
| Claim velocity against sensor evidence | Claims per hour compared with the number of steps per hour that the sensor evidence makes plausible | Smart-contract events (claims/hour) + Sensor data (plausible steps/hour) |
| Multi-wallet device association | Number of wallet addresses associated with the same device, identified by an off-chain install identifier | Mobile app install identifier (off-chain) + Multiple wallet addresses (on-chain) |

**Rationale for classification:**
- These features explicitly require both on-chain and off-chain signals
- They represent the **core fusion signals** that B2 and B3 cannot compute independently
- The comparison of claim velocity against sensor-derived plausible steps is the central cross-modal interaction hypothesis

---

## BASELINE INDEPENDENCE VERIFICATION

### B0: Operating-System Step Counter
**Features:** OS-reported step count only  
**Independence:** ✅ Verified (uses only Android `TYPE_STEP_COUNTER`)

### B1: GPS Rules
**Features:** Rule-based checks (mock-location flag, speed vs cadence, satellite consistency)  
**Independence:** ✅ Verified (uses only GPS/GNSS data with hand-coded rules; no learning)

### B2: Sensor-Only Machine Learning
**Features:** Table 8.3 (sensor features)  
**Independence:** ✅ Verified (no blockchain or wallet data)  
**Information leakage:** None - cannot see claim rates, wallet age, or transaction patterns

### B3: On-Chain Only Machine Learning
**Features:** Table 8.1 (on-chain features) **after correction**  
**Independence:** ✅ Verified (no sensor or device-identifier data)  
**Information leakage:** None - cannot see motion magnitude, periodicity, GPS plausibility, or device associations

### B4: Fusion Model (Proposed Approach)
**Features:** Table 8.3 (sensor) + Table 8.1 (on-chain) + Table 8.2 (cross-modal)  
**Research hypothesis:** Cross-modal features and learned interactions between sensor and wallet evidence improve detection over either source alone

---

## CONTAMINATION ELIMINATED

### Issue 1: "Claim velocity" in original Table 8.1
**Original definition:** "Claims per hour, compared with the number of steps per hour that the sensors make plausible"

**Problem:** The comparison with sensor-derived plausible steps makes this a cross-modal feature, not a purely on-chain feature. B3 would have been able to see sensor evidence, violating the independence of baselines.

**Correction:** 
- B3 now uses: "Claims per hour" (on-chain only)
- Cross-modal table now contains: "Claims per hour compared with sensor-derived plausible steps"

### Issue 2: "Multi-account fingerprint" using device install identifier
**Original definition:** "Number of wallet addresses seen with the same device install identifier"

**Problem:** The device install identifier originates from the mobile application (off-chain), not from the public blockchain. B3 would have been using an off-chain signal.

**Correction:**
- Removed from B3 (Table 8.1)
- Added to cross-modal features (Table 8.2) as "Multi-wallet device association"
- Explicitly labeled as requiring off-chain install identifier + on-chain wallet addresses

---

## RESEARCH VALIDITY PRESERVED

**Central research question (Section 4.2):**
> "Does fusing on-chain wallet-behaviour analysis with off-chain phone-sensor plausibility checks improve fraud-detection accuracy over either signal alone?"

**Baseline comparison preserved:**
- B2 evaluates sensor-only detection (Table 8.3 features)
- B3 evaluates on-chain-only detection (Table 8.1 features, corrected)
- B4 evaluates fusion (B2 + B3 + cross-modal Table 8.2)

**Evaluation validity:**
- B2 and B3 can now be independently trained and evaluated
- No feature leakage between baselines
- Cross-modal interactions are tested only in B4
- Ablation study (Equation 8.2) remains valid: decision-level fusion vs feature-level fusion

**Expected baseline weaknesses (Table 9.3, tab:scenarios) still hold:**
- Genuine walking + bot-like wallet: Expected to be missed by B2 (sensor-only)
- Fraud sensor + human-like wallet: Expected to be missed by B3 (on-chain-only)
- Off-diagonal scenarios: Where fusion is expected to provide value

---

## SUMMARY

| Baseline | Features | Information Source | Independence |
|---|---|---|---|
| B0 | OS step count | Android step counter | ✅ Verified |
| B1 | GPS rules | GPS/GNSS only, hand-coded | ✅ Verified |
| B2 | Table 8.3 | Sensor data only | ✅ Verified |
| B3 | Table 8.1 (corrected) | On-chain blockchain data only | ✅ Verified (contamination eliminated) |
| B4 | Tables 8.1 + 8.2 + 8.3 | On-chain + off-chain + cross-modal | ✅ Research contribution preserved |

**Correction status:** ✅ B3 contamination eliminated; research validity preserved.

---

**Classification completed:** 28 November 2026  
**Verified by:** Cross-reference with fusion_engine_spec.md, Chapter 8, Chapter 9, and approved project presentations
