# Correlation-Aware Local Differential Privacy with Inherent Uncertainty Recalibration

---

This repository is the official implementation of the paper **“Correlation-Aware Local Differential Privacy with Inherent Uncertainty Recalibration”**.

---

## 📖 Abstract

Local differential privacy (LDP) is a standard for privacy preservation in the local setting. Classical LDP mechanisms protect directly sensitive attributes by injecting uncertainty between users’ true values and reported data. In many deployments, however, curators apply LDP to an attribute 𝐴 that is not inherently sensitive but is statistically correlated with an uncollected sensitive attribute 𝑆, using LDP as a system-level choice to limit attribute-inference risks about 𝑆. A straightforward mitigation is to treat 𝐴 as fully sensitive and perturb it with a standard 𝜀-LDP protocol; while this can meet the desired privacy requirement on the latent sensitive attribute, it is often over-conservative because it ignores the uncertainty already induced by the correlation between 𝐴 and 𝑆, causing unnecessary utility loss.

We address this challenge via inherent uncertainty, a likelihood-based metric that quantifies correlation-induced uncertainty between released correlated attributes and latent sensitive attributes.Building on this metric, we develop a correlation-aware LDP framework that recalibrates the perturbation parameters of standard LDP protocols by enforcing likelihood-ratio constraints derived from the relevant conditional distribution (e.g., Pr(𝐴 | 𝑆)). As a result, the publishing process provides the same 𝜀-LDP guarantee for the latent sensitive attribute(s) as a treat-as-sensitive baseline, while injecting significantly less noise. We instantiate the framework with concrete mechanisms (e.g., GRR and unary-encoding protocols) and derive closed-form utility-optimal parameters under inherent-uncertainty constraints. Starting from the fundamental setting (Scenario 1), we extend the framework to richer deployments (Scenarios 2–4) with multiple sensitive attributes and/or multiple released correlated attributes. Furthermore, we study a hybrid setting in which different values of a released attribute induce heterogeneous inference risks, and propose a dual-phase perturbation scheme that offers differentiated protection under a fixed privacy requirement while maximizing utility. Theoretical analysis and experiments on real datasets demonstrate substantial accuracy improvements under the same privacy guarantees.

---

## 📂 Project Structure

```
.
│
├── core/ # Scenario‑independent core components
│ ├── perturbation.py # Encoding and perturbation
│ ├── aggregation.py # Aggregation and estimation
│ └── uncertainty_para.py # Uncertainty parameter calculation
│
├── utils/ # Utility functions
│ ├── statistics.py # Statistical computations (frequency, conditional probability, etc.)
│ └── mse.py # Estimation error calculation
│
├── scenarios/ # Protocol implementations for different scenarios
│ ├── scenario1/ # Optimized LDP protocols for Scenario 1
│ ├── scenario2/ # Optimized LDP protocols for Scenario 2
│ ├── scenario3/ # Optimized LDP protocols for Scenario 3
│ ├── scenario4/ # Optimized LDP protocols for Scenario 4
│ └── missing_data_collection/ # Optimized protocols for missing data collection
│
├── preprocessing/ # Data preprocessing (for missing data collection scenario)
│ ├── missing_generator.py # Generate missing patterns (MCAR / MNAR)
│ ├── scaler.py # Data scaling
│
├── data/
│ ├── processed # Preprocessed datasets
│
├── SP_test/ # Time and space overhead tests
├── visualization/ # Plotting scripts
└── results/ # Experimental results (MSE, time/space overhead for each scenario)
```

---

## Quick Start

### Install Dependencies

`pip install -r requirements.txt`

---

## Data Preprocessing

This repository provides preprocessed datasets (located in `data/processed/`) that can be directly used to reproduce the experimental results.

- For **Scenario 1–4**:  
  Only data encoding is required; no additional preprocessing is needed. The datasets required by each scenario are placed in the corresponding scenario folder.

- For the **missing data collection scenario**:  
  The following preprocessing steps are required:
  
  - Generate MCAR / MNAR missing patterns  
  - Standardize or normalize the data  

Related scripts:

```
preprocessing/missing_generator.py
preprocessing/scaler.py
```

The datasets required for this scenario are placed in `data/processed/`.

Example data:

```
data/processed/
adult_salary_1.csv
adult_salary_1_miss_MCAR.csv
adult_salary_1_miss_MNAR.csv
```


⚠️ Note:  
All preprocessed data are already provided in the repository. Usually you do not need to regenerate them. Only run the scripts when using custom data or changing the missing rate.

---

## Experimental Scenarios

The scenarios in this project strictly correspond to the paper structure:

| Scenario                   |Paper Section|Optimized Protocols| baseline   |
|----------------------------|-------------|-------------------|------------|
| Scenario 1                 | Section 4   |   ARR,AGRR,AOUE   | RR,GRR,OUE |
| Scenario 2                 | Section 5.1 |     AGRR,AOUE     |  GRR,OUE   |
| Scenario 3                 | Section 5.2 |     AGRR,AOUE     |  GRR,OUE   |
| Scenario 4                 | Section 5.3 |     AGRR,AOUE     |  GRR,OUE   |
| Missing Data Collection    | Section 6   |        TSP        | UP,Bisample|

---

## Method Description

### General Framework

To address the low data utility problem of existing data collection schemes in Scenario 1, this paper proposes an inherent uncertainty measurement framework. The main components of the framework are:

	1. Uncertainty measurement
	2. Perturbation parameter calibration

Applying this framework to the RR, GRR, and OUE protocols yields the ARR, AGRR, and AOUE protocols.

Furthermore, the paper extends the proposed "inherent uncertainty measurement framework" to Scenarios 2, 3, and 4, and proposes corresponding AGRR and AOUE protocols for each scenario.

We study a hybrid setting in which different values of a released attribute induce heterogeneous inference risks, and propose a dual‑phase perturbation scheme that offers differentiated protection under a fixed privacy requirement while maximizing utility, named TSP.

---

### Baseline Methods

#### ✔ Scenarios 1–4

Baseline methods (GRR / OUE) are **not implemented separately**; they are obtained by modifying the perturbation parameters (p, q) of AGRR / AOUE.

#### ✔ Missing Data Scenario

The missing data scenario includes independently implemented comparison methods:

- **UP**
- **Bisample**

The corresponding code is located at:

`scenarios/missing_data_collection/`

---

## Running Instructions

Run data collection protocols for Scenario 1:

`python scenarios/scenario1/ARR.py`

`python scenarios/scenario1/AGRR.py`

`python scenarios/scenario1/AOUE.py`

The same steps apply to Scenarios 2‑4.

Specifically for Scenario 3:  
`AGRR1.py` / `AOUE1.py` correspond to the optimized LDP protocols that collect the indirect sensitive attribute B. They use the datasets `Adults1.csv` and `diabetes1.csv`.  
`AGRR2.py` / `AOUE2.py` correspond to the optimized LDP protocols that collect the pair of attributes (A, B). They use the datasets `Adults2.csv` and `diabetes2.csv`.

For Scenario 4:  
`AGRR_joint.py` / `AOUE_joint.py` correspond to the optimized LDP protocols that collect the joint distribution of attribute pair (A, B). They use the datasets `Adults_joint.csv` and `diabetes_joint.csv`.  
`AGRR_marginal.py` / `AOUE_marginal.py` correspond to the optimized LDP protocols that collect the marginal distributions of attributes A and B. They use the datasets `Adults_marginal_A.csv`, `Adults_marginal_B.csv`, `diabetes_marginal_A.csv`, and `diabetes_marginal_B.csv`.

Run the missing data collection protocol:

`python scenarios/missing_data_collection/TSP.py`

Note: When running, ensure that parameters such as the domain size match the chosen dataset.

---

## Performance Evaluation

For data collection accuracy testing:

Running each protocol will automatically output the MSE of the protocol for epsilon = [0.1, 0.2, 0.4, 0.8, 1, 1.2, 1.5] or for a specific epsilon value.

For time and space complexity testing:

The code is located in `SP_test/`.

Run the following performance evaluation scripts to determine time and space overhead:

Test client‑side overhead of AGRR in Scenario 1:

`python ./eval/metrics/test_AGRR_client.py`

Test server‑side overhead of AGRR in Scenario 1:

`python ./eval/metrics/test_AGRR_server.py`

Test client‑side overhead of AOUE in Scenario 1:

`python ./eval/metrics/test_AOUE_client.py`

Test server‑side overhead of AOUE in Scenario 1:

`python ./eval/metrics/test_AOUE_server.py`

Test server‑side overhead of TSP in Scenario 1:

`python ./eval/metrics/text_TSP_server.py`

Test client‑side overhead of TSP in Scenario 1:

`python ./eval/metrics/text_TSP_client.py`

Test server‑side overhead of ARR in Scenario 1:

`python ./eval/metrics/text_ARR_server.py`

Test server‑side overhead of the most expensive protocol among all scenarios (AOUE in Scenario 2):

`python ./eval/metrics/test_slow_time.py`

---

## Results

All final experimental results are saved in `results/`.

They include:

- MSE of optimized and baseline protocols for each scenario
- Time overhead
- Space overhead

Visualization scripts are located at:

`.eval/visualization/`

---

## Reproducibility

- All experimental data are provided
- All parameter settings are consistent with the paper
- Each scenario corresponds exactly to the paper sections