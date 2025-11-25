# 📘 Schedule.ai – Frontend Documentation

A lightweight, production-ready Vue.js application for generating AI-powered scheduling predictions. This frontend interacts with backend AI services, collects user inputs, displays prediction results in clean tables, and provides error notifications using a global modal system.

---

<br/>
<br/>
<br/>

# 🚀 Overview

<br/>

Schedule.ai enables users to:

* Input structured scheduling or planning data.
* Send this data to an AI/backend prediction engine.
* Receive generated predictions or AI messages.
* Display results beautifully in tables.
* Maintain state persistently using Vuex.

This document explains project architecture, folder structure, component interactions, state flow, and how to run the project locally.

---

<br/>
<br/>
<br/>

# 🔧 Features

<br/>

* **Dynamic Input Collection** – Forms in `HomeView.vue` push structured data to Vuex.
* **Centralised State Management** – All data (inputs, predictions, comments) stored in Vuex module `homeviewstore`.
* **Prediction Engine Pipeline** – Input → Vuex → API Request → Response → Table Output.
* **Persistent View States** – UI persists even when route changes.
* **Bootstrap Modal Notification System** – Error, warning, and success messages.
* **Vue 3 + Vue Router + Vuex Architecture** – Clean modular structure.

---

<br/>
<br/>
<br/>

# 📂 Project Structure (Detailed)

```
📁 schedule-ai/
│
├─ 📁 public/                  # Public assets like favicon, index.html
│   └─ 🌐 index.html
│
├─ 📁 src/                     # Source code
│   ├─ 📁 assets/              # Images, icons, placeholder gifs
│   │   ├─ 🖼 placeholder_loading_image.gif
│   │   └─ 🖼 ...other images
│   │
│   ├─ 📁 components/          # Vue components
│   │   ├─ 🧩 Base-Footer.vue
│   │   ├─ 🧩 Base-Navbar.vue
│   │   ├─ 🧩 Base-Notification-Modal.vue
│   │   ├─ 🧩 GetInputData.vue
│   │   └─ 🧩 History.vue
│   │
│   ├─ 📁 views/               # Vue pages
│   │   ├─ 🖥 HomeView.vue
│   │   ├─ 🖥 PredictionView.vue
│   │   └─ 🖥 404.vue
│   │
│   ├─ 📁 router/              # Vue Router
│   │   └─ 🛣 index.js
│   │
│   ├─ 📁 services/            # API and utility services
│   │   ├─ ⚙ EventService.js
│   │   └─ ⚙ FetchUtils.js
│   │
│   ├─ 📁 store/               # Vuex Store
│   │   ├─ 🏪 modules/
│   │   │   ├─ 🗄 HomeViewStore.js
│   │   │   ├─ 🗄 HistoryStore.js
│   │   │   └─ 🗄 notificationStore.js
│   │   └─ 🏪 index.js
│   │
│   ├─ ⚡ utils.js             # Utility functions
│   └─ 🏠 App.vue              # Root Vue component
│
├─ 📄 package.json
├─ 📄 package-lock.json
├─ 📄 vite.config.js
└─ 📄 README.md
```

---

<br/>
<br/>
<br/>

# ⚙️ How the Application Works

<br/>
<br/>

## 1️⃣ User Input → Vuex

<br/>

Users provide input in **HomeView.vue**.
The component dispatches:

```
store.dispatch('homeviewstore/updateInputData', inputObject)
```

This updates the Vuex store.

---

<br/>
<br/>

## 2️⃣ Sending Input to Backend (AI Message Generation)

<br/>

HomeView sends input via:

```
EventService.generatePrediction(input_data)
```

Backend responds with either:

* **AI-generated prediction object**, or
* **Error message**

---

<br/>
<br/>

## 3️⃣ Prediction Handling

<br/>

On success:

```
store.dispatch('homeviewstore/updatePrediction', response.prediction)
store.dispatch('homeviewstore/updateIsAvailablePrediction', true)
```

Then router pushes to:

```
/ prediction
```

---

<br/>
<br/>

## 4️⃣ Displaying the Prediction

<br/>

PredictionView receives:

* prediction object
* additional comments
  And renders it in a table.

---

<br/>
<br/>

## 5️⃣ Error Handling (Notification Modal)

<br/>

If backend or UI fails:

```
store.dispatch('notificationStore/showNotification', {title, message})
```

`BaseNotificationModal.vue` automatically opens using Bootstrap.

---

<br/>
<br/>
<br/>

# 🛠️ Vuex Store – `homeviewstore` (Detailed)

<br/>

### **State**

* `input_data` – User input
* `comment` – Optional AI commentary
* `prediction` – AI response
* `isAvailable_Prediction` – Boolean
* `isHistoryUpdated` – Tracks if state sourced from history

<br/>
<br/>

### **Mutations & Actions**

Fully manages:

* Updating entire store
* Updating input
* Resetting/setting predictions
* Resetting comment
* Tracking history status

---

<br/>
<br/>
<br/>

# 🌍 Routing

<br/>

Located in **router/index.js**.

### Routes:

| Path          | Name       | Purpose              |
| ------------- | ---------- | -------------------- |
| `/`           | Home       | Input screen         |
| `/prediction` | Prediction | Shows AI results     |
| `/404`        | 404 Page   | For unmatched routes |

Additionally includes meta fields for future authentication support.

---

<br/>
<br/>
<br/>

# 🔧 Installing & Running Locally

<br/>

### **1. Clone the repository**

```
 git clone <repo-url>
 cd schedule-ai-frontend
```

### **2. Install dependencies**

```
 npm install
```

<br/>
<br/>
<br/>

### **3. Run development server**

<br/>

```
 npm run serve
```

<br/>
<br/>
<br/>

### **4. Build for production**

<br/>

```
 npm run build
```

---

<br/>
<br/>
<br/>
<br/>


# 🧪 API Integration – EventService

<br/>

All backend interactions pass through `services/EventService.js`.

Typical example:

```
export default {
  generatePrediction(payload) {
    return apiClient.post('/predict', payload)
  }
}
```

---

<br/>
<br/>
<br/>
<br/>

# 📊 Prediction Table Rendering

<br/>

PredictionView converts AI prediction JSON → Dynamic table.

Example:

```
<tr v-for="row in prediction.rows" :key="row.id">
   <td>{{ row.name }}</td>
   <td>{{ row.value }}</td>
</tr>
```

---


<br/>
<br/>
<br/>
<br/>

# 🔔 Notification System

<br/>

Uses Bootstrap modal triggered by Vuex state changes.

Notification store provides:

```
notification: { title, message, catagory }
```

Shown through **BaseNotificationModal.vue**.

---

<br/>
<br/>
<br/>
<br/>

# 🏁 Summary

<br/>

Schedule.ai frontend is structured, scalable, and simple.
It handles everything from user input → backend AI → UI table output, wrapped in Vue 3, Vue Router, and Vuex.

If you'd like, I can also:
✅ Generate diagrams
✅ Add API documentation
✅ Create developer onboarding section

<br/>
<br/>
<br/>

---