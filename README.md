# 🧠 DataViz — Play with Data and Enjoy Its Visuals  

**DataViz** is a full-featured **Streamlit web app** where you can explore data, gain **AI-powered insights**, visualize findings, and engage with a **data-loving community** — all in one place.  

It integrates **Power BI dashboards**, allows **dataset uploads** for analysis, and features an **interactive AI assistant** that guides users through their data journey, dashboard creation, and visualization design.  

> Empower your data experience — explore, learn, and enjoy the beauty of data visualization.

---

## 🚀 Key Features  

### 🏠 Dashboard  
- Explore a **Power BI reference dashboard** built using the **Income dataset**.  
- View the dataset used, along with **summary insights** and **design inspiration**.  
- Learn **practical visualization techniques** and get ideas for your own dashboards.  

### 📊 DataLens  
- Upload your **own CSV or Excel datasets** for quick analysis.  
- View dataset details: **shape, null counts, and column information**.  
- Generate **interactive visualizations** (histograms, scatter plots, heatmaps).  
- Get **AI-generated insights and visualization suggestions** using the OpenAI API.  
- Learn to **design dashboards from your data** with AI-powered step-by-step guidance.  

### 🎥 Media  
- Explore **dashboards uploaded by the community** (Power BI, Tableau, or screenshots).  
- **Like and comment** on other users’ dashboards.  
- Discover **trending and recent uploads** in an elegant, visual gallery layout.  

### 🎮 Games  
- Enjoy **interactive data-themed games and challenges** for fun learning.  
- Engage in **mini educational games** that make analytics exciting and memorable.  

### 💬 Feedback  
- Provide **feedback and suggestions** about your DataViz experience.  
- Rate dashboards and share your thoughts to improve the community experience.  
- Submit ideas or report issues to help enhance the app.  

### 👤 Profile  
- View and edit **personal information**.  
- Track **uploaded datasets, dashboards, likes, and comments**.  
- See your **contributions and activity summary** within the community.  

### 🤖 AI Chatbot (Available Throughout the App)  
- Integrated across all tabs for **seamless assistance**.  
- Helps you **analyze data, understand dashboards, and generate visualization ideas**.  
- Maintains **session-based chat history** for a smooth conversational experience.  

---

## 🗄️ Tech Stack  

| Layer | Technologies Used |
|-------|-------------------|
| **Frontend/UI** | Streamlit, Plotly, Seaborn |
| **Dashboard Visualization** | Power BI Embedded |
| **Backend** | Python, Streamlit |
| **Database** | SQLite |
| **AI Integration** | OpenAI API |
| **Authentication & Storage** | SQLite (Users, Datasets, Dashboards, Feedback) |

---

## 📁 Project Structure  
```DataViz/
│
├── data/                        
│   └── income_dataset.csv        # Dataset used for demo Power BI Dashboard
│
├── pages/
│   ├── AI_Chatbot.py             # Persistent AI assistant
│   ├── Dashboard.py              # Reference dashboard + dataset insights
│   ├── DataLens.py               # Upload & analyze user datasets
│   ├── Feedback.py               # Collect user feedback
│   ├── Game.py                   # Data learning games
│   ├── Home.py                   # Navigation cards (Dashboard, DataLens, etc.)
│   ├── Login.py                  # User login/signup
│   ├── Media.py                  # Community dashboard gallery
│   ├── Notifications.py          # Alerts or announcements
│   └── Profile.py                # User profile section
│
├── app.py                        # Main Streamlit entry point
├── auth.py                       # Handles authentication
├── db.py                         # Database functions
├── ui.py                         # UI components (cards, layout)
├── requirements.txt              # Dependencies
├── .gitignore                    # Ignore venv/__pycache__ files
└── README.md                     # Documentation
```


##⚙️ Installation
# Clone this repository
git clone https://github.com/mamathasara/DataViz.git

# Navigate into the folder
cd DataViz

# Install dependencies
pip install -r requirements.txt

# Run the app
streamlit run app.py

**🏁 Future Enhancements**

Real-time collaboration and chat rooms.

Direct Power BI/Tableau dashboard uploads.

Gamified leaderboard and achievements for learners.

**🧑‍💻 Author**

Mamatha Sara

B.Tech in Computer Science and Data Science

VNR Vignana Jyothi Institute of Engineering and Technology, Hyderabad

**📝 License**

This project is open-source and available under the MIT License.




