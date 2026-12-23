<div align="center">

<a id="readme-top"></a>

# 👗 StyleMe AI — Clothing Recommendation System

**Personalized Outfit & Styling Recommendations powered by Google Gemini 2.5 Flash and Gradio**

[![Python](https://img.shields.io/badge/Python-3.11.7-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Gradio](https://img.shields.io/badge/Gradio-4.44%2B-FF7C00?style=for-the-badge&logo=gradio&logoColor=white)](https://www.gradio.app/)
[![Google Gemini](https://img.shields.io/badge/Google%20Gemini-2.5%20Flash-4285F4?style=for-the-badge&logo=googlegemini&logoColor=white)](https://ai.google.dev/)
[![Hugging Face](https://img.shields.io/badge/Hugging%20Face-Spaces%20Ready-FFD21E?style=for-the-badge&logo=huggingface&logoColor=black)](https://huggingface.co/spaces)

<p>
  <a href="#overview">Overview</a> •
  <a href="#key-features">Features</a> •
  <a href="#architecture">Architecture</a> •
  <a href="#supported-inputs">Inputs</a> •
  <a href="#getting-started">Getting Started</a> •
  <a href="#deployment">Deployment</a> •
  <a href="#roadmap">Roadmap</a>
</p>

</div>

---

<a id="overview"></a>
## 📌 Overview

Finding outfits that flatter your body proportions, height, and personal fit preferences can be time-consuming. **StyleMe AI (AI-Based Clothing Recommendation System)** is an interactive web application built with **Gradio** and **Google's Gemini 2.5 Flash** model that acts as an instant virtual stylist.

Users simply select their **Gender**, **Body Shape**, **Height**, and **Clothing Size**, and the app generates tailored recommendations covering **clothing types**, **ideal fits**, and **color & styling tips** — complete with built-in fallback recommendations when regional API restrictions apply.

---

<a id="key-features"></a>
## ✨ Key Features

| Feature | Description |
| :--- | :--- |
| 🤖 **Gemini 2.5 Flash Styling Engine** | Uses `google-generativeai` (`gemini-2.5-flash`) to generate rich, personalized outfit recommendations on demand. |
| 🎨 **Interactive Gradio Interface** | Clean, responsive `gr.Blocks` layout with intuitive dropdowns, text input, and a multi-line recommendation panel. |
| 📏 **4-Dimensional Personalization** | Tailors suggestions across **Gender**, **Body Shape** (7 silhouettes), **Height** (cm or feet), and **Clothing Size** (`XS`–`XXL`). |
| 🌍 **Graceful Geo-Restriction Fallback** | Detects Gemini API geographic restriction errors (`User location is not supported` / `400`) and automatically serves curated demo styling recommendations. |
| 🔐 **Environment-Based API Security** | Loads `GEMINI_API_KEY` securely from environment variables (with `.env` excluded via `.gitignore`) and validates presence on startup. |
| ☁️ **Cloud & Spaces Ready** | Listens on `0.0.0.0` with dynamic `PORT` binding (default `7860`) and includes `runtime.txt` (`python-3.11.7`) for smooth deployment on Hugging Face Spaces, Render, or Railway. |

---

<a id="architecture"></a>
## 🏗️ Architecture & Workflow

```mermaid
flowchart TD
    A["👤 User Enters Profile in Gradio UI<br/>(Gender, Body Shape, Height, Size)"] --> B["🖱️ Click 'Recommend Clothes'<br/>(recommend_clothes)"]
    B --> C["📝 Construct Tailored Styling Prompt<br/>(Clothing types, ideal fits, color/style tips)"]
    C --> D["⚡ Call Google Gemini API<br/>(gemini-2.5-flash)"]
    D --> E{"API Response<br/>Successful?"}
    E -- "Yes" --> F["✨ Display AI-Generated<br/>Outfit Recommendations"]
    E -- "Geo-Restriction / 400" --> G["🌍 Lookup (Body Shape, Gender)<br/>in DEMO_RECOMMENDATIONS"]
    G --> H["⚠️ Display Curated Fallback<br/>Recommendation"]
    E -- "Other Error" --> I["❌ Return Formatted Error Message"]
```

---

<a id="supported-inputs"></a>
## 📋 Supported Input Options

| Input Field | UI Control | Supported Values |
| :--- | :--- | :--- |
| **Gender** | Dropdown | `Male`, `Female`, `Non-binary` |
| **Body Shape** | Dropdown | `Hourglass`, `Pear`, `Rectangle`, `Apple`, `Inverted Triangle`, `Athletic`, `Round` |
| **Height** | Textbox | Free-form (e.g., `165 cm`, `5'6"`, `5 ft 9 in`) |
| **Clothing Size** | Dropdown | `XS`, `S`, `M`, `L`, `XL`, `XXL` |

### Built-In Fallback Coverage
When the Gemini API is unavailable in a restricted region, `DEMO_RECOMMENDATIONS` provides curated offline styling guidance for:
- **Female**: `Hourglass`, `Pear`, `Rectangle`, `Apple`, `Inverted Triangle`, `Athletic`, `Round`
- **Male**: `Hourglass`, `Rectangle`

---

## 🛠️ Tech Stack

| Layer | Technology | Version / Notes |
| :--- | :--- | :--- |
| **Language** | Python | `3.11.7` (pinned in [`runtime.txt`](./runtime.txt)) |
| **LLM / AI Engine** | Google Gemini API (`google-generativeai`) | `>=0.3.2` — Model: `gemini-2.5-flash` |
| **Web UI Framework** | Gradio | `>=4.44.0` (`gr.Blocks`) |
| **Deployment Ecosystem** | Hugging Face Hub | `>=0.20.0` |

---

## 📂 Project Structure

```text
AI-Based-Clothing-Recommendation-System/
├── Clothing_Gradio.py    # Main Gradio app, Gemini 2.5 Flash integration & fallback recommendation logic
├── requirements.txt      # Python dependencies (gradio, google-generativeai, huggingface-hub)
├── runtime.txt           # Python runtime specification (python-3.11.7)
├── .gitignore            # Ignores .env, caches, virtual environments, and Gradio artifacts
└── README.md             # Project documentation
```

---

<a id="getting-started"></a>
## 🚀 Getting Started

### Prerequisites

- **Python 3.11** (recommended: `3.11.7` per [`runtime.txt`](./runtime.txt))
- **pip** (Python package manager)
- A valid **Google Gemini API Key** — get one free from [Google AI Studio](https://aistudio.google.com/apikey)

### 1. Clone the Repository

```bash
git clone https://github.com/prashansha-31/AI-Based-Clothing-Recommendation-System.git
cd AI-Based-Clothing-Recommendation-System
```

### 2. Create & Activate a Virtual Environment

<details open>
<summary><b>Windows (PowerShell)</b></summary>

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

</details>

<details>
<summary><b>macOS / Linux</b></summary>

```bash
python3 -m venv .venv
source .venv/bin/activate
```

</details>

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Set Your `GEMINI_API_KEY` Environment Variable

<details open>
<summary><b>Windows (PowerShell)</b></summary>

```powershell
$env:GEMINI_API_KEY="your_gemini_api_key_here"
```

</details>

<details>
<summary><b>macOS / Linux</b></summary>

```bash
export GEMINI_API_KEY="your_gemini_api_key_here"
```

</details>

### 5. Launch the App

```bash
python Clothing_Gradio.py
```

Open your browser and navigate to:

```text
http://127.0.0.1:7860
```

> You can customize the port by setting the `PORT` environment variable (defaults to `7860`).

---

## 💡 Usage Example

1. Select **Gender**: `Female`
2. Select **Body Shape**: `Hourglass`
3. Enter **Height**: `165 cm`
4. Select **Clothing Size**: `M`
5. Click **Recommend Clothes**

**Sample Output:**
- **Clothing Types**: Wrap dresses, belted trench coats, high-waisted tailored trousers, fitted knit tops.
- **Ideal Fits**: Silhouettes that accentuate the natural waist without adding bulk at the shoulders or hips.
- **Color & Style Tips**: Jewel tones, tonal layering, and structured V-necklines to maintain clean visual balance.

---

<a id="deployment"></a>
## ☁️ Deployment

The application binds to `0.0.0.0` and reads `PORT` automatically (`int(os.getenv("PORT", 7860))`), making it ready for cloud hosting out of the box:

### Render / Railway
1. Connect the repository (`prashansha-31/AI-Based-Clothing-Recommendation-System`).
2. Set **Build Command**: `pip install -r requirements.txt`
3. Set **Start Command**: `python Clothing_Gradio.py`
4. Add environment variable **`GEMINI_API_KEY`** in your platform's secret manager.

### Hugging Face Spaces
1. Create a new **Gradio** Space and link/upload the repository files (rename or point `app_file` to `Clothing_Gradio.py` in Space metadata).
2. Add **`GEMINI_API_KEY`** under **Settings → Variables and secrets**.

---

<a id="roadmap"></a>
## 🗺️ Roadmap

Planned enhancements for future releases:

- [ ] **Occasion & Weather Filters** — Tailor outfits for formal, casual, festive, summer, or winter wear.
- [ ] **Skin Undertone & Color Palette Analysis** — Recommend complementary seasonal color palettes.
- [ ] **Visual Outfit Inspiration** — Generate or surface visual lookbook previews alongside text advice.
- [ ] **Expanded Fallback Coverage** — Add offline demo recommendations for all `(Body Shape, Gender)` combinations including `Non-binary`.
- [ ] **SDK Modernization** — Migrate seamlessly to the latest `google-genai` client SDK when ready.

---

## 🤝 Contributing

Contributions and suggestions are always welcome!

1. **Fork** the repository.
2. Create a feature branch (`git checkout -b feature/amazing-styling-feature`).
3. Commit your changes (`git commit -m "Add amazing styling feature"`).
4. Push to your branch (`git push origin feature/amazing-styling-feature`).
5. Open a **Pull Request**.

---

## 👩‍💻 Author

<div align="center">

**Prashansha Maheshwari**

[![GitHub](https://img.shields.io/badge/GitHub-@prashansha--31-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/prashansha-31)

*If you enjoyed StyleMe AI, feel free to leave a ⭐ on GitHub!*

<br/>

[⬆️ Back to Top](#readme-top)

</div>
