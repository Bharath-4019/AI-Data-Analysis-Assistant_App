# 📊 AI Data Analysis Assistant

### Turn Raw CSV Data into Meaningful Business Insights with AI 🚀

An interactive, AI-powered data analytics application built with **Python, Streamlit, Pandas, Matplotlib, and Google Gemini**. Upload your CSV dataset, explore business performance, visualize trends, and generate AI-powered recommendations with downloadable PDF reports.

<p align="center">

  **📈 Analyze · 🧹 Clean · 📊 Visualize · 🤖 Understand · 📄 Report**

</p>

---

## 🌐 Live Demo

🚀 **[Try AI Data Analysis Assistant](https://ai-data-analysis-assistantapp-bkx.streamlit.app/)**

📂 **[View Source Code on GitHub](https://github.com/Bharath-4019/AI-Data-Analysis-Assistant_App)**

---

## ✨ Features

### 📁 1. CSV Dataset Upload
- Upload CSV datasets directly.
- Preview uploaded data.
- Automatically inspect dataset columns.
- Explore structured data using Pandas.

### 🧹 2. Data Cleaning
- Detect missing values.
- Handle missing data.
- Remove duplicate records.
- Generate a cleaned dataset for analysis.

### 📊 3. Exploratory Data Analysis
- Calculate total sales.
- Calculate average sales.
- Identify top-performing products or categories.
- Analyze monthly sales performance.

### 📈 4. Interactive Data Visualizations
- Product/category-wise bar charts.
- Monthly sales trend line charts.
- Automatic chart generation using Matplotlib.

### 🤖 5. AI-Powered Business Insights
Integrated with Google Gemini to generate:
- Sales performance summaries.
- Best-performing product/category insights.
- Business problem identification.
- Actionable business recommendations.

### 📄 6. PDF Report Generation
- Generate downloadable PDF reports.
- Include sales performance metrics.
- Include monthly sales information.
- Include AI-generated business insights.

---

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming |
| Streamlit | Web application interface |
| Pandas | Data processing and analysis |
| Matplotlib | Data visualization |
| Google Gemini API | AI-powered business insights |
| ReportLab | PDF report generation |
| Git & GitHub | Version control |
| Streamlit Cloud | Application deployment |

---

## 🏗️ Project Architecture

```text
                 USER
                   |
                   ▼
             CSV Upload
                   |
                   ▼
          Pandas Data Processing
                   |
                   ▼
              Data Cleaning
                   |
                   ▼
       Exploratory Data Analysis
                   |
          ┌────────┴────────┐
          ▼                 ▼
    Sales Metrics       Visualizations
          |                 |
          └────────┬────────┘
                   |
                   ▼
           Google Gemini AI
                   |
                   ▼
          Business Insights
                   |
                   ▼
           PDF Report Creation
                   |
                   ▼
             Final Output
```

---

## 📂 Project Structure

```text
AI_Data_Analysis_Assistant/
│
├── app.py
│
├── analysis.py
│
├── visualization.py
│
├── ai_analysis.py
│
├── report_generator.py
│
├── requirements.txt
│
├── README.md
│
├── charts/
│
└── reports/
```

---

## ⚙️ Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/Bharath-4019/AI-Data-Analysis-Assistant_App.git
```

### 2. Navigate to the project folder

```bash
cd AI-Data-Analysis-Assistant_App
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Gemini API Key

Create a `.streamlit/secrets.toml` file:

```toml
GEMINI_API_KEY = "your_api_key_here"
```

Keep your API key private. Never upload your secrets file to GitHub.

### 5. Run the application

```bash
streamlit run app.py
```

The application will open in your browser.

---

## 📸 Application Screenshots

Add your application screenshots here to showcase the dashboard.

| Dataset Preview | Sales Analysis |
|---|---|
| Add dataset screenshot | Add metrics screenshot |

| Sales Charts | AI Business Insights |
|---|---|
| Add charts screenshot | Add AI insights screenshot |

---

## 💡 Example Use Case

Upload a sales dataset containing:

- Order ID
- Amount
- Profit
- Quantity
- Category
- Sub-Category
- Order Date
- Customer Name
- State
- City

The application processes the dataset and generates:

- Total revenue and average transaction value.
- Best-performing category or product.
- Sales performance visualizations.
- AI-generated business recommendations.
- Downloadable PDF reports.

---

## 🎯 Project Objectives

- Simplify exploratory data analysis.
- Automate basic data cleaning operations.
- Transform raw datasets into meaningful visualizations.
- Use Generative AI to explain business performance.
- Generate professional analytical reports.

---

## 🔮 Future Enhancements

- [ ] Support Excel and JSON uploads.
- [ ] Dynamic column mapping and intelligent data detection.
- [ ] Advanced statistical analysis.
- [ ] Customer segmentation.
- [ ] Predictive sales forecasting.
- [ ] Interactive Plotly dashboards.
- [ ] Natural language data querying.
- [ ] Automated anomaly detection.

---

## 👨‍💻 Developer

**BHARATH KALYAN P**

Aspiring Data Analyst | Python Developer | AI Enthusiast

I built this project to explore the combination of data analytics, visualization, and Generative AI in solving real-world business problems.

### Connect With Me

- GitHub: [Bharath-4019](https://github.com/Bharath-4019)

---

## ❤️❤️❤️ 
