# Hotel CRM - AI Voice Assistant

An intelligent hotel customer relationship management system powered by AI voice interactions. This project combines cutting-edge technologies to create a seamless, conversational experience for hotel guests and staff.

## 🌟 Features

- **Real-time Voice Interactions**: Powered by LiveKit with Google Gemini Live model for natural, conversational AI
- **Visual Avatar Interface**: Integration with Tavus AI avatars for engaging visual communication
- **Workflow Automation**: n8n MCP (Model Context Protocol) server integration for complex business logic
- **AI Agent System**: Custom agent architecture for handling hotel operations
- **Knowledge Management**: Built-in KMS for hotel information and guest services

## 🛠️ Technologies

- **[LiveKit](https://livekit.io/)**: Real-time audio/video communication infrastructure
- **[Google Gemini Live](https://ai.google.dev/)**: Advanced AI model for natural language understanding
- **[Tavus](https://www.tavus.io/)**: AI-powered avatar generation and interaction
- **[n8n MCP Server](https://n8n.io/)**: Workflow automation and integration platform
- **Python**: Core programming language for the agent system

## 📋 Prerequisites

- Python 3.8 or higher
- LiveKit account and credentials
- Google AI API key
- Tavus API account
- n8n MCP server instance

## 🚀 Installation

1. Clone the repository:

```bash
git clone https://github.com/blazewild/Hotel-CRM.git
cd Hotel-CRM
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Configure environment variables:

   - Copy `.env.example` to `.env`
   - Fill in your API keys and credentials

4. Run the server:

```bash
python server.py
```

## ⚙️ Configuration

All configuration is managed through environment variables. See `.env.example` for required variables:

- **LiveKit**: Connection URL, API key, and secret
- **Google AI**: API key for Gemini model access
- **Tavus**: API key, persona ID, and replica ID
- **n8n**: MCP server URL

## 📁 Project Structure

```
Hotel-CRM/
├── agent.py           # Core agent logic
├── server.py          # Main server application
├── tools.py           # Agent tools and utilities
├── prompts.py         # AI prompts and templates
├── mcp_client/        # MCP client implementation
│   ├── agent_tools.py
│   ├── server.py
│   └── util.py
├── KMS/               # Knowledge Management System
│   └── logs/
├── test/              # Test files
└── requirements.txt   # Python dependencies
```

## 🎯 Use Cases

- Guest check-in/check-out assistance
- Room service requests
- Hotel information and amenities
- Booking management
- Concierge services
- Automated customer support

## 🔒 Security

- All sensitive credentials are stored in `.env` file (not committed to repository)
- API keys should be kept secure and rotated regularly
- Follow best practices for production deployment

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 👤 Author

**blazewild**

- GitHub: [@blazewild](https://github.com/blazewild)

## 🙏 Acknowledgments

- LiveKit team for real-time communication infrastructure
- Google for the Gemini AI model
- Tavus for avatar technology
- n8n community for workflow automation tools
