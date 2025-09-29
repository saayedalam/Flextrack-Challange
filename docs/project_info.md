# FlexTrack Challenge 2025 — Project Information

## 🌍 Overview
It’s Monday afternoon in a busy office building. The air conditioning ramps up, lights flick on in meeting rooms, and laptops charge at every desk. Energy use naturally rises and falls throughout the day, but sometimes the grid calls for a change: reduce power for the next hour, or even draw more to stabilise supply. The building adapts as thermostats shift, non-essential equipment pauses, and batteries discharge.

From the outside, nothing looks different, but behind the scenes, energy use has flexed by reducing, shifting, or even increasing load to support the grid. To trade in this flexibility market, energy providers need a reliable way to detect not just when demand response happens but also how much energy was actually flexed.

💡 **Enter FlexTrack Challenge** 💡  
This challenge calls on participants to build machine learning models that can identify demand response events and measure their impact by distinguishing normal energy use from intentional shifts.

---

## 💬 Introduction
- **Demand response (DR):** Strategy to reduce/shift power in response to grid needs.  
- Can mean:  
  - Decreasing consumption to reduce peak demand.  
  - Increasing consumption to stabilise grid.  
- Example flexibility assets: HVAC systems, solar inverters, batteries.  
- Buildings can sell flexibility if buyers/sellers can **detect events** and **measure shifted/shed load**.

---

## 💻 What is FlexTrack?
Grid operators and aggregators must determine:  
1. If a demand response event was activated.  
2. How much demand response capacity was dispatched.  

- **DR Flags:**  
  - `-1` → decrease in power  
  - `+1` → increase in power  
  - `0` → baseline (no event)  

- Participants must:  
  - Detect **when** DR events occur and for how long.  
  - Measure **how much** load was shifted/shed relative to baseline.  

---

## 📅 Timeline
- **Website & Registration Launch:** 19 Aug 2025  
- **Data Release:** 19 Aug 2025  
- **Warm-Up Phase Start:** 19 Sep 2025, 23:59 UTC  
- **Competition Phase Start:** 15 Sep 2025, 23:59 UTC  
- **Solution Documentation Deadline:** 19 Oct 2025, 23:59 UTC  
- **Challenge Completion:** 19 Oct 2025, 23:59 UTC  
- **Winner Announcement:** 15 Nov 2025  

---

## 🏆 Prizes
**Total prize pool: $20,000 AUD**  

- **Leaderboard Prize:**  
  - 1st: $5,000 AUD  
  - 2nd: $3,000 AUD  
  - 3rd: 2 × $1,000 AUD  

- **Travel Grant (for IEEE conference):**  
  - 1st: $5,000 AUD  
  - 2nd: $3,000 AUD  
  - 3rd: 2 × $1,000 AUD  

---

## 🧠 Tasks
Two tasks build on the same dataset:  

### **Task 1: Classification (Warm-Up Phase)**
- Predict **Demand Response Flag** (`-1`, `0`, `+1`).  
- Time-series classification.  
- Metric: **Geometric Mean Score** (TPR × TNR).  
- Secondary metric: **F1-score**.  

### **Task 2: Regression (Competition Phase)**
- Predict **Demand Response Capacity (kW)**.  
- Time-series regression.  
- Metric: **Normalised Mean Absolute Error (NMAE)**.  
- Secondary metric: **Normalised RMSE (NRMSE)**.  

---

## 📊 Dataset Description
- Synthetic time-series data from **digital twins** of office buildings.  
- Resolution: **15 minutes**.  
- Features:  
  - Dry bulb temperature (°C)  
  - Global horizontal radiation (W/m²)  
  - Building power (kW)  
  - Demand Response Flag (unitless)  
  - Demand Response Capacity (kW)  

- Sites:  
  - A–C: Warm-Up & Competition  
  - D: Warm-Up only (no capacity in warm-up)  
  - E–F: Competition only  

---

## 💯 Evaluation Criteria

### Warm-Up Phase (Classification)
- **Ground truth:** (Site, Timestamp, Demand_Response_Flag)  
- **Submission format:** CSV with (Site, Timestamp, Predicted_Flag)  
- **Metric:** Geometric Mean Score (TPR × TNR)  

### Competition Phase (Regression)
- **Ground truth:** (Site, Timestamp, Demand_Response_Capacity)  
- **Submission format:** CSV with (Site, Timestamp, Flag, Predicted_Capacity)  
- **Metric:** Normalised Mean Absolute Error (NMAE)  
- **Secondary Metric:** Normalised RMSE  

---

## 📘 Rules
- Max **10 submissions/day**.  
- Must use **only provided dataset** (no external data).  
- Winners must provide **reproducible code + solution report**.  
- Code validated by organisers via private repo.  

---

## 🏛 Conference
- **IEEE International Conference on Energy Technologies for Future Grids**  
- **Date:** 7–11 Dec 2025  
- **Location:** University of Wollongong, Australia  
- Winners present in person (covered by travel grants).  

---

## 🔑 Starter Kit
Organisers provide a starter kit for first submissions.  

---

## 🤝 Sponsors & Acknowledgements
- NSW Government (Net Zero Plan Stage 1: 2020–2030).  
- CSIRO.  
- RACE for 2030 Cooperative Research Centre.  
