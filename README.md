# 🤖 AI Data Analysis Agent

> Chat with your dataset using AI

![Python](https://img.shields.io/badge/Python-3.10+-blue?style=for-the-badge\&logo=python\&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-App-FF4B4B?style=for-the-badge\&logo=streamlit\&logoColor=white)
![OpenAI](https://img.shields.io/badge/OpenAI-API-412991?style=for-the-badge\&logo=openai\&logoColor=white)
![Status](https://img.shields.io/badge/Project-Active-success?style=for-the-badge)

---

# 🚀 Overview

**AI Data Analysis Agent** is an interactive web application that allows users to upload a dataset and ask natural language questions about it.

Instead of writing complex Python analysis scripts, users can simply ask questions like chatting with an AI assistant.

The system uses an AI model to interpret the user's query and generate insights from the dataset automatically.

---

# ✨ Key Features

* 📂 Upload CSV datasets
* 💬 Chat interface for natural language queries
* 📊 Automatic data exploration
* 🧠 AI‑generated insights
* ⚡ Fast UI powered by Streamlit

---

# 🧠 Example Questions

Users can ask questions like:

```
What is the average sales value?

Show top 5 products by revenue

Which region generated the highest profit?

Give a summary of this dataset
```

---

# 🏗️ Architecture Diagram

```
           +-------------------+
           |     User (UI)     |
           |   Streamlit App   |
           +---------+---------+
                     |
                     v
          +---------------------+
          |  AI Query Processor |
          |  (OpenAI API)       |
          +----------+----------+
                     |
                     v
           +-------------------+
           |   Data Analyzer   |
           |     (Pandas)      |
           +----------+--------+
                     |
                     v
            +------------------+
            | Dataset (CSV)    |
            +------------------+
```

---

# 📊 Dataset Explanation

The application works with **CSV datasets** uploaded by the user.

Typical datasets may include:

Example structure:

| Column  | Description             |
| ------- | ----------------------- |
| Sales   | Total sales value       |
| Region  | Geographic sales region |
| Product | Product category        |
| Profit  | Profit generated        |

The AI agent reads the dataset using **Pandas** and dynamically generates insights based on user queries.

---

# 🖥️ Demo

Add a demo GIF here showing:

1. Upload dataset
2. Ask question
3. AI generating answer

Example placeholder:

```
/demo/demo.gif
```

You can create a GIF using:

* ScreenToGif
* OBS + GIF converter
* LICEcap

---

# ⚙️ Installation

## 1️⃣ Clone the repository

```
git clone https://github.com/yourusername/AI_DATA_ANALYSIS_AGENT.git
cd AI_DATA_ANALYSIS_AGENT
```

## 2️⃣ Create virtual environment

```
python -m venv venv
```

Activate environment

Windows

```
venv\\Scripts\\activate
```

Mac / Linux

```
source venv/bin/activate
```

---

## 3️⃣ Install dependencies

```
pip install -r requirements.txt
```

---

## 4️⃣ Add OpenAI API Key

Create a `.env` file

```
OPENAI_API_KEY=your_api_key_here
```

---

# ▶️ Run the Application

```
streamlit run app.py
```

Open in browser:

```
http://localhost:8501
```

---

# ⚙️ System Design

The system follows a **simple AI‑powered data analysis pipeline**:

1️⃣ User uploads dataset

2️⃣ Dataset loaded with Pandas

3️⃣ User asks question

4️⃣ Question sent to OpenAI model

5️⃣ AI interprets the query

6️⃣ Python code generated for analysis

7️⃣ Result displayed in Streamlit UI

Flow:

```
User → Streamlit UI → OpenAI Model → Pandas Analysis → Results
```

---

# 📂 Project Structure

```
AI_DATA_ANALYSIS_AGENT
│
├── app.py
├── requirements.txt
├── dataset/
├── demo/
│   └── demo.gif
├── README.md
├── .gitignore
└── .env (not uploaded)
```

---

# 🧰 Tech Stack

* Python
* Streamlit
* OpenAI API
* Pandas
* dotenv

---

# 🚀 Future Improvements

* 📊 Automatic charts & visualizations
* 🧠 Advanced AI data agents
* 📂 Excel & SQL dataset support
* 🔎 Smart dataset summarization

---

# 👩‍💻 Author

**Swati Keshri**

AI • Machine Learning • Data Science

---

⭐ If you like this project, consider giving it a **star on GitHub**!
