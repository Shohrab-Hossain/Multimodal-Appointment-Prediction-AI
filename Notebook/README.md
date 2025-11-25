# 🦷 Dental Appointment Prediction - Multimodal AI

A comprehensive **Transformer + FNN based multimodal regression model** for predicting patient appointment outcomes based on numeric, categorical, and textual features.

---

## 🚀 Project Overview

This project provides a multimodal regression model to predict dental appointment likelihood and generate patient-style comments based on patient inputs. It combines text, numeric, and categorical features using a Transformer + Feed-Forward Neural Network (FNN) architecture.

- Transformer model: Pretrained Hugging Face model for text embedding.

- Numeric features: Patient demographics, age, etc.

- Categorical features: Slot time, concern type, etc.

- Output: Appointment likelihood score.

The project includes comprehensive training, evaluation, and visualization pipelines with artifacts for inference.

---

## 📁 Root Directory Structure

```
Root/
│
├── 📂 CodeBase
│   └── 📂 Training
│       └── 📂 Transformer & FNN
│           ├── 📄 Training - Transformer & FNN.ipynb
│           └── 📄 config.json
│
├── 📂 Dataset
│   └── 📄 fake_consultation.csv
│
└── 📂 Generated_artifacts
    └── 📂 Model Training
        └── 📂 Transformer & FNN
            └── 📂 run-[timestamp]
                ├── 📂 Artifacts
                │   ├── 📂 tokenizer
                │   ├── 📄 config.json
                │   └── 📄 scaler_features.joblib
                │
                ├── 📂 Models
                │   └── 📄 Transformer_FNN_model.pt
                │
                └── 📂 Model Validation
                    ├── 📂 Error Metrics
                    │   └── 📄 Error_Metrics.csv
                    └── 📂 Figures
                        ├── 📄 Loss Curve.jpg
                        ├── 📄 Prediction Plot.jpg
                        ├── 📄 Residual Plot.jpg
                        └── 📄 Residual Distribution Plot.jpg
```

---

## ✨ Key Features

* **Multimodal Inputs**: Combines text, numeric, and categorical features.
* **Transformer Backbone**: Leverages Hugging Face transformers for textual feature extraction.
* **FNN Head**: Feed-forward network combines embeddings and numeric inputs for regression.
* **Training Metrics**: Logs MSE, MAE, R², and explained variance.
* **Visualization**: Loss curves, prediction plots, residuals, and residual distributions.
* **Artifact Management**: Auto-saving of tokenizer, scaler, trained model, metrics, and plots.

---

## 🛠️ Setup & Usage

### 1. Environment Setup

Install required dependencies:

```bash
pip install torch torchvision torchaudio
pip install pytorch-lightning
pip install transformers
pip install scikit-learn
pip install pandas numpy matplotlib seaborn joblib
```

### 2. Prepare Dataset

Place `fake_consultation.csv` inside the `Dataset` folder.

### 3. Retraining Notebook

1. Open **Colab**.
2. Mount your Google Drive if needed:

```python
from google.colab import drive
drive.mount('/content/drive')
```

3. Upload the folder `CodeBase/Training/Transformer & FNN`.
4. Open **`Training - Transformer & FNN.ipynb`**.
5. Update `config.json` paths if necessary.
6. Run all cells sequentially to train the model, generate artifacts, and save plots & metrics.

### 4. Inference

After training, you can load the trained model, tokenizer, and scaler:

```python
from model_utils import load_model_for_inference, predict_single

model, tokenizer, scaler = load_model_for_inference(config, device='cpu')

sample = {
    'age': 22,
    'slot_time': 'evening',
    'concern': 'Pain',
    'submitted_comment': 'Severe tooth pain since yesterday'
}

prediction = predict_single(model, tokenizer, scaler, sample, config, device='cpu')
print('Predicted outcome:', prediction)
```

### 5. Model Evaluation & Visualization

Use the notebook functions to:

* Plot loss curves.
* Plot prediction scatter.
* Plot residuals and distribution.
* Compute MAE, MSE, RMSE, R², and explained variance.

All generated figures and metrics are saved in:

```
Generated_artifacts/Model Training/Transformer & FNN/run-[timestamp]/Model Validation/
```

---

## 📌 Notes

* Each training session creates a new `run-[timestamp]` folder.
* All artifacts are organized to allow reproducibility.
* Recommended batch size: 2 (adjustable).
* Recommended epochs: 20 (adjustable).
* Device: GPU if available for faster training.

---

## 🧑‍💻 Authors

* Shohrab Hossain

---
