# 🏛️ Multilingual Government Schemes Chatbot

An AI-powered chatbot that helps rural and illiterate users access information about government schemes, policies, and benefits in their native language. Built with voice support, RAG-based search, and multilingual capabilities.

## 🎯 What Does This Project Do?

- **Multilingual Support**: Supports 10+ Indian languages (Hindi, English, Bengali, Telugu, Marathi, Tamil, Gujarati, Kannada, Malayalam, Punjabi)
- **Voice Enabled**: Complete speech-to-text and text-to-speech functionality for illiterate users
- **Smart Search**: Uses RAG (Retrieval-Augmented Generation) to provide accurate scheme information
- **Government Schemes Database**: Comprehensive coverage of Indian government programs:
  - Agriculture (PM-KISAN)
  - Employment (MGNREGA)
  - Health Insurance (Ayushman Bharat)
  - Housing (PM Awas Yojana)
  - Education & Women Welfare programs
  - Senior citizen & Banking schemes
- **Admin Dashboard**: Analytics and user management for administrators
- **Telegram Bot**: Access chatbot directly from Telegram
- **Mobile Friendly**: Optimized for smartphones and rural user needs

## 🚀 Quick Clone

### Prerequisites
- Git installed on your system
- GitHub account (for forking the repository)

### Clone Steps

**Option 1: Clone with HTTPS**
```bash
git clone https://github.com/your-username/chatbot-project.git
cd chatbot-project
```

**Option 2: Clone with SSH** (if SSH key is configured)
```bash
git clone git@github.com:your-username/chatbot-project.git
cd chatbot-project
```

**Option 3: Fork then Clone** (recommended for contributors)
1. Click **Fork** button on GitHub repository
2. Clone your forked repository:
   ```bash
   git clone https://github.com/your-username/chatbot-project.git
   cd chatbot-project
   ```

That's it! You now have the project on your local machine.

## 📂 Project Structure

```
project/
├── main.py                           # Main application entry point
├── telegram_bot.py                   # Telegram bot runner
├── requirements.txt                  # Python dependencies
├── .env.example                      # Environment variables template
├── README.md                         # This file
├── SECURITY.md                       # Security guidelines
├── CONTRIBUTING.md                   # Contributing guide
├── pages/                            # Streamlit pages
│   ├── chatbot.py
│   ├── login.py
│   ├── admin_dashboard.py
│   └── ...
├── components/                       # Core functionality
│   ├── chatbot.py
│   ├── supabase.py
│   ├── telegram_bot_service.py
│   ├── speech_handler.py
│   └── ...
├── scripts/                          # Setup & utility scripts
│   └── admin_supabase_schema.sql
└── utils/                            # Helper utilities
    ├── helpers.py
    └── text_processing.py
```

## 🔧 Technology Stack

- **Frontend**: Streamlit
- **Backend**: Python 3.8+
- **AI/ML**: HuggingFace Transformers, Sentence Transformers
- **Vector DB**: FAISS (Fast Similarity Search)
- **Database**: Supabase (PostgreSQL)
- **LLM**: Groq API
- **Speech**: Google Speech Recognition, gTTS
- **Bot**: Telegram Bot API

## 📚 Next Steps

After cloning:

1. **Read the Documentation**:
   - [SECURITY.md](SECURITY.md) - Security best practices
   - [CONTRIBUTING.md](CONTRIBUTING.md) - How to contribute
   - [GITHUB_SETUP_GUIDE.md](GITHUB_SETUP_GUIDE.md) - Detailed setup instructions

2. **Setup Environment** (see GITHUB_SETUP_GUIDE.md):
   ```bash
   python -m venv venv
   source venv/bin/activate  # or venv\Scripts\activate on Windows
   pip install -r requirements.txt
   cp .env.example .env
   ```

3. **Add Your API Keys**:
   - Supabase: https://supabase.com
   - Groq: https://console.groq.com
   - Telegram (optional): @BotFather

4. **Run the Application**:
   ```bash
   streamlit run main.py
   ```

## 🔐 Security & Privacy

- ✅ No API keys in code
- ✅ All secrets in `.env` (not committed to Git)
- ✅ Comprehensive `.gitignore` coverage
- ✅ Environment-based configuration
- 📖 See [SECURITY.md](SECURITY.md) for detailed guidelines

## 📖 Documentation

- **[SECURITY.md](SECURITY.md)** - Credentials management and security best practices
- **[CONTRIBUTING.md](CONTRIBUTING.md)** - How to contribute to the project
- **[GITHUB_SETUP_GUIDE.md](GITHUB_SETUP_GUIDE.md)** - Complete setup and deployment guide
- **.env.example** - Configuration template with all required variables

## 🤝 Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for detailed guidelines on how to contribute.

## 📝 License

MIT License - See LICENSE file for details

## 💬 Support

For questions and issues:
- Check existing issues on GitHub
- Read the documentation files
- Create a new issue with detailed description

---

**Built with ❤️ to empower rural India with digital government services**
