# Security Guidelines

## 🔐 Sensitive Data Protection

This project handles API keys and credentials. Follow these guidelines to keep the project secure:

### Environment Variables

All sensitive information should be stored in environment variables, not in code:

```env
# .env (NOT COMMITTED TO GIT)
SUPABASE_URL=https://your-project.supabase.co
SUPABASE_KEY=your_key
GROQ_API_KEY=your_key
TELEGRAM_BOT_TOKEN=your_token
```

### What NOT to Do

❌ **Never hardcode credentials** in Python files  
❌ **Never commit `.env` file** to Git  
❌ **Never share API keys** in issues or pull requests  
❌ **Never upload `.env` file** to GitHub, GitLab, or any public repository  
❌ **Never log sensitive information** to console or files

### What TO Do

✅ **Use `.env.example`** as a template  
✅ **Load credentials from environment variables** using `os.getenv()`  
✅ **Add `.env` to `.gitignore`**  
✅ **Rotate keys if accidentally exposed**  
✅ **Use separate keys for dev/staging/production**  

## 🛡️ If You Accidentally Exposed a Secret

1. **Immediately revoke the key** in the service dashboard
2. **Generate a new key** and update `.env` locally
3. **If pushed to public repo**:
   - Use [BFG Repo-Cleaner](https://rtyley.github.io/bfg-repo-cleaner/) to remove from Git history
   - Force push: `git push --force-with-lease`
   - Consider the key compromised and rotate across all environments

## 📝 API Key Management

### Supabase
- Keys should be rotated every 90 days
- Keep anon key separate from service role key
- Use row-level security (RLS) policies

### Groq API
- Monitor usage and set rate limits
- Rotate keys if suspicious activity detected

### Telegram Bot
- Use long, random bot tokens only
- Never share bot token in public channels

## 🚀 Deployment Checklist

Before deploying to production:

- [ ] `.env` file is in `.gitignore`
- [ ] No hardcoded secrets in code
- [ ] API keys are environment-specific
- [ ] Secrets manager is configured (GitHub Secrets, AWS Secrets Manager, etc.)
- [ ] Access logs are enabled
- [ ] Rate limiting is configured
- [ ] HTTPS is enforced
- [ ] Regular backups are scheduled

## 📖 References

- [OWASP - Secrets Management](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html)
- [GitHub - Removing sensitive data](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository)
- [12 Factor App - Config](https://12factor.net/config)

## 🤝 Reporting Security Issues

If you discover a security vulnerability, please **DO NOT** open a public issue.  
Instead, email the maintainers privately with details about the vulnerability.
