# Contributing to Government Schemes Chatbot

Thank you for your interest in contributing! This document provides guidelines for contributing securely and effectively to this project.

## 🔐 Security First

### Before You Start
- Read [SECURITY.md](SECURITY.md) thoroughly
- Never hardcode API keys, tokens, or credentials
- Always use environment variables
- Keep your local `.env` file private

### Code Review Checklist
Before submitting a pull request:
- [ ] No hardcoded API keys or credentials
- [ ] No `.env` file included
- [ ] All environment variables documented in `.env.example`
- [ ] Error messages don't expose sensitive information
- [ ] No secrets in git logs or comments
- [ ] `.gitignore` is properly configured

## 🚀 Development Workflow

### Setup
1. Fork the repository
2. Clone your fork: `git clone https://github.com/your-username/repo.git`
3. Create a virtual environment: `python -m venv venv`
4. Activate it: `source venv/bin/activate` (or `venv\Scripts\activate` on Windows)
5. Install dependencies: `pip install -r requirements.txt`
6. Copy `.env.example` to `.env` and fill in your test credentials

### Making Changes
1. Create a feature branch: `git checkout -b feature/your-feature`
2. Make your changes
3. Test thoroughly: `streamlit run main.py`
4. Commit with clear messages: `git commit -m "Add feature X"`
5. Push to your fork: `git push origin feature/your-feature`
6. Create a Pull Request

### Important: Secret Prevention
```bash
# Before pushing, verify no secrets in diff:
git diff origin/main | grep -i "api_key\|token\|password"

# Verify .env is not staged:
git status | grep ".env"
```

## 🧪 Testing

- Test with multiple languages if modifying language support
- Test voice features with different audio devices
- Test on mobile view if modifying UI
- Include test cases for new features

## 📝 Code Standards

- Follow PEP 8 for Python code
- Add docstrings to functions and classes
- Add type hints where applicable
- Comment complex logic
- Use meaningful variable names

## 🎯 Types of Contributions

### Bug Reports
Include:
- Clear description of the issue
- Steps to reproduce
- Expected vs actual behavior
- Screenshots/logs if applicable
- Your environment (OS, Python version, etc.)

### Feature Requests
Include:
- Clear use case and benefit
- Proposed implementation (if possible)
- Any security implications
- Alternative solutions considered

### Documentation
- Fix typos and unclear explanations
- Add missing setup steps
- Improve security documentation
- Add examples and use cases

### Code Contributions
- Fix bugs with test cases
- Add new features with documentation
- Improve performance
- Refactor for clarity

## ⚠️ Security Vulnerabilities

**DO NOT** open a public issue for security vulnerabilities.

Instead:
1. Email the maintainers privately
2. Include clear description of the vulnerability
3. Provide proof of concept if possible
4. Allow time for patching before public disclosure

## 📚 Resources

- [SECURITY.md](SECURITY.md) - Security guidelines
- [README.md](README.md) - Project documentation
- [.env.example](.env.example) - Environment configuration template
- [12 Factor App](https://12factor.net/) - Best practices

## 🙏 Thank You!

Your contributions help make this project better and more secure. We appreciate your effort to maintain high security and code quality standards.

---

**By contributing to this project, you agree to:**
- Follow these contributing guidelines
- Maintain security best practices
- Not introduce malicious code or vulnerabilities
- Allow your contributions to be under the same license as the project
