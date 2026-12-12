# Hi, I'm Yojit Goyal 👋

**IIT Roorkee** · data science, machine learning and LLM systems · numbers first, then models

I like problems where a wrong number is expensive: finance, risk and health data. I build things that show their
working, so you can check the answer yourself.

---

## 🔦 Featured: Grounded Financial RAG

[**grounded-financial-rag**](https://github.com/yogo8347/grounded-financial-rag): question answering over SEC-style
filings where **the model never types a number**.

```
question ─► symbolic table engine ─┐
                                   ├─► answer + a box drawn around every number used
question ─► LLM picks table cells ─┘     (Python does the arithmetic)
```

- Every answer carries its **evidence**: filing, page and a bounding box around each figure
- Handles **amended filings** (the latest wins, the original stays available)
- Strips **prompt injections** hidden in documents and questions
- Says `INSUFFICIENT_EVIDENCE` instead of guessing
- 28 tests, CI on every push, runs on CPU only

---

## 🧪 Other projects

| Project | What it does |
|---|---|
| [Stochastic Interest Rate Modelling](https://github.com/yogo8347/Stochastic-Interest-Rate-Modelling-and-Prediction) | Calibrates the Cox-Ingersoll-Ross model and rebuilds full yield curves from one 3-month input (R² > 0.85 out of sample) |
| [NIFTY-50 Investment Intelligence](https://github.com/yogo8347/NIFTY-50-Investment-Intelligence) | XGBoost stock prediction with SHAP explanations, Markowitz portfolio optimisation and risk analytics |
| [Automated Metadata Generation (MARS)](https://github.com/yogo8347/automated-metadata-generation-system) | Multi-stage LLM pipeline that extracts structured metadata from PDF, DOCX and TXT files |
| [Credit Card Default Prediction](https://github.com/yogo8347/Credit-Card-Default-Prediction-using-Machine-Learning) | EDA, SMOTE and feature engineering with Random Forest and XGBoost |
| [Flight Delay Prediction](https://github.com/yogo8347/Flight-Delay-Prediction-ML) | Delay classification and regression with SHAP interpretability |
| [Cancer EDA and ML](https://github.com/yogo8347/cancer-eda-ml) | Severity prediction on 50,000 patient records |

---

## 🧰 Toolbox

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![Jupyter](https://img.shields.io/badge/Jupyter-F37626?logo=jupyter&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-F7931E?logo=scikitlearn&logoColor=white)
![XGBoost](https://img.shields.io/badge/XGBoost-337AB7)
![SHAP](https://img.shields.io/badge/SHAP-explainability-6f42c1)
![Gemini](https://img.shields.io/badge/Gemini-LLM-4285F4?logo=googlegemini&logoColor=white)
![GitHub Actions](https://img.shields.io/badge/GitHub_Actions-2088FF?logo=githubactions&logoColor=white)

---

## 📫 Reach me

[yojit_ag@ph.iitr.ac.in](mailto:yojit_ag@ph.iitr.ac.in)

*If a model gives you a number, it should also give you the receipt.*
