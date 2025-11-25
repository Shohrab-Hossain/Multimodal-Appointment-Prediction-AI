# 🦷 Appointment Prediction ML Server

A **Flask-based ML microservice** for **dental clinics**, providing:

* Predicting **appointment likelihood** based on patient data
* Generating **realistic patient-style dental comments**
* **Hot-loading** ML models and preprocessing artifacts
* Modular design suitable for **local, Docker, or cloud deployment**

<br>

---

<br>
<br>
<br>
<br>

## ✨ Key Features

<br>

### 🔮 Appointment Likelihood Prediction

<br>

Predicts a patient’s probability of attending a dental appointment using:

* Age, slot time (Morning / Afternoon / Evening), concern type (Pain / Checkup / Cleaning / etc.)
* Patient-submitted comment (natural language)

**Highlights:**

✔ Outputs JSON with `prediction`, `label`, and `recommendation`
✔ Can handle free-text descriptions and structured fields
✔ Provides recommendations to clinic staff on patient follow-up
✔ Useful for scheduling and optimizing clinic resources

---

<br>
<br>
<br>
<br>

### 🧠 AI-Generated Dental Comments

<br>

Generates **realistic, patient-style comments** for dental appointment requests:

* Includes **hints** provided by patients
* Focused on dental symptoms: teeth, gums, cavities, bleeding, swelling, sensitivity
* Returns JSON with `"generated-comment"`

**Use case:** Helps simulate patient messages for testing workflows or creating AI-assisted input suggestions.

---

<br>
<br>
<br>
<br>


### ⚙️ ModelManager — Unified Loader

<br>

**ModelManager** is responsible for:

* Loading ML models from **local disk** or **AWS S3**
* Managing preprocessing artifacts such as scalers, tokenizers, and configs
* Hot-loading without restarting the server
* Switching between different **artifact versions** seamlessly

<br>

**Artifacts supported include:**

* **Scaler / Features** — `scaler_features.joblib`
* **Tokenizer** — directory with serialized tokenization
* **Model** — `Transformer_FNN_model.pt`
* **Config files** — JSON or YAML

<br>

**Supports multiple use cases:**

* Local development
* Docker deployment
* Cloud hosting or AWS Lambda

<br>

**Hot-loading** ensures minimal downtime and easy testing of new models or updated preprocessing pipelines.

---

<br>
<br>
<br>
<br>

### 🔌 REST API Design

<br>

* Flask + Blueprints + CORS
* Modular route handling with separate files for prediction, comment generation, and catch-all routes
* **Consistent error handling** for JSON validation, missing keys, and runtime issues
* Garbage collection after each request to reduce memory leaks

<br>

**Key points:**

* `/api/predict` — predicts likelihood
* `/api/generate-comment` — generates patient-style comment
* `/api/load-model` — hot-loads model & artifacts

---

<br>
<br>
<br>
<br>

### ⚡ Server Workflow

<br>

1. **Request received** via `/api/predict` or `/api/generate-comment`
2. **ModelManager** loads the ML model and preprocessing artifacts if not already loaded
3. Input data is **validated and preprocessed**
4. Model performs **prediction or comment generation**
5. Response is **validated** and returned as **strict JSON**
6. Optional **hot-load** can update the model or artifacts on-the-fly without restarting the server

This workflow ensures **fast response**, **safe memory usage**, and **consistent JSON output** for all APIs.

---

<br>
<br>
<br>
<br>

# 📁 Project Structure

<br>

```
📦 root
├── 📁 assets
│   └── 📁 ml_memory
│       ├── 📁 artifacts
│       │   ├── 📄 config
│       │   ├── 📄 scaler_features.joblib
│       │   └── 📁 tokenizer
│       ├── 📁 model
│       │   └── 📄 Transformer_FNN_model.pt
│       └── 📁 version_of_dependencies
├── 📁 documentation
│   └── 📄 folderstructure.txt
├── 📁 src
│   ├── 📄 app.py
│   ├── 📁 custom_packages
│   │   ├── 🧠 Appointment_Prediction
│   │   │   ├── 📄 Model_Manager.py
│   │   │   ├── 📄 Model_Prediction.py
│   │   │   └── 📁 artifacts (optional local artifacts)
│   │   └── 🤖 Openai_Handler
│   │       ├── 📄 openai_api_handler.py
│   │       └── 📄 validator.py
│   └── 📁 routes
│       ├── 📄 appointment_prediction_routes.py
│       ├── 📄 comment_generation_routes.py
│       └── 📄 catch_all_routes.py
├── 📄 .env
├── 📄 requirements.txt
├── 📄 README.md
├── 📄 .gitignore
├── 📄 Dockerfile
└── 📄 supervisord.conf
```

---

<br>
<br>
<br>
<br>

# 🔥 API Endpoints

<br>

### 1️⃣ POST /api/predict

Predicts the likelihood of a patient attending their appointment.

<br>

**Request Body:**

```json
{
  "input_data": {
    "age": 75,
    "slot_time": "Evening",
    "concern": "Pain",
    "submitted_comment": "I need to book an appointment because I've been having a sharp pain in my lower left molar..."
  }
}
```

<br>

**Response:**

```json
{
  "prediction": 43.43,
  "label": "Low Likelihood",
  "recommendation": "The predicted likelihood is relatively low. It may be beneficial to proactively contact the patient..."
}
```

---

<br>
<br>
<br>

### 2️⃣ POST /api/generate-comment

Generates realistic patient-style dental comments.

<br>

**Request Body:**

```json
{
  "input_data": {
    "hints": "severe pain in front tooth and bleeding gum"
  }
}
```

<br>

**Response:**

```json
{
  "generated-comment": "I need to book an appointment because I am experiencing severe pain in my front tooth..."
}
```

---

<br>
<br>
<br>

### 3️⃣ POST /api/load-model

<br>

Hot-loads ML model & preprocessing artifacts.

<br>

**Response:**

```json
{
  "message": "Model loaded successfully."
}
```

---

<br>
<br>
<br>
<br>

# 🚀 Running the Server Locally

<br>

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

<br>
<br>

### 2. Create `.env`

```text
OPENAI_API_KEY=your_key_here
S3_BUCKET_NAME=optional
```

<br>
<br>

### 3. Start the server

```bash
python src/app.py
```

Server runs at: **[http://localhost:8080](http://localhost:8080)**

---

<br>
<br>
<br>
<br>

# 🧪 Testing Locally

<br>

### Using `curl`

<br>

#### Predict

```bash
curl -X POST http://localhost:8080/api/predict \
     -H "Content-Type: application/json" \
     -d '{"input_data":{"age":75,"slot_time":"Evening","concern":"Pain","submitted_comment":"..."}}'
```

<br>

#### Generate Comment

```bash
curl -X POST http://localhost:8080/api/generate-comment \
     -H "Content-Type: application/json" \
     -d '{"input_data":{"hints":"gum swelling and sensitivity"}}'
```

---

<br>
<br>
<br>

# 🧼 JSON Validation

* Returns `"comment"` if available
* Returns string directly if JSON itself is a string
* Raises error if no valid string exists

Ensures **consistent API output** for frontend integration or downstream ML pipelines.

---

<br>
<br>
<br>
<br>

# 🏁 Summary

This server provides a **production-ready API** for dental clinics:

✔ ML-based appointment likelihood prediction
✔ AI-generated patient-style comments
✔ Hot-loadable model & artifacts from **local or S3**
✔ Modular Flask app with Blueprints & CORS
✔ JSON validation for OpenAI responses
✔ Ready for **AWS Lambda** via `awsgi`


<br>
<br>
<br>
---