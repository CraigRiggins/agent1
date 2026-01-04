# Claude Chat Agent

Two Python scripts for creating chat agents using the Claude API.

## Setup

### 1. Install the Anthropic SDK

```bash
pip install anthropic
```

### 2. Get your API key

- Sign up at https://console.anthropic.com/
- Navigate to API Keys section
- Create a new API key

### 3. Set your API key as an environment variable

**Linux/Mac:**
```bash
export ANTHROPIC_API_KEY='your-api-key-here'
```

**Windows (Command Prompt):**
```cmd
set ANTHROPIC_API_KEY=your-api-key-here
```

**Windows (PowerShell):**
```powershell
$env:ANTHROPIC_API_KEY='your-api-key-here'
```

## Usage

### Simple Chat Agent

Basic chat interface with conversation history:

```bash
python simple_chat_agent.py
```

Features:
- Maintains conversation context
- Simple command-line interface
- Type 'quit' or 'exit' to end

### Advanced Chat Agent

Enhanced version with additional features:

```bash
python advanced_chat_agent.py
```

Features:
- **Model selection**: Choose between Claude Sonnet and Opus
- **System prompts**: Define Claude's behavior and role
- **Conversation management**: Save and load conversations
- **Token tracking**: Monitor API usage
- **Commands**:
  - `/quit` or `/exit` - End conversation
  - `/clear` - Reset conversation history
  - `/save` - Save conversation to JSON file
  - `/tokens` - View token usage

## Example System Prompts

### Customer Support Agent
```
You are a helpful customer support agent for a tech company. 
Be friendly, patient, and always try to solve the customer's problem. 
Ask clarifying questions when needed.
```

### Code Reviewer
```
You are an experienced software engineer conducting code reviews.
Provide constructive feedback on code quality, best practices, 
and potential bugs. Be specific and educational in your comments.
```

### Writing Assistant
```
You are a professional writing assistant. Help users improve their 
writing by suggesting better word choices, fixing grammar, and 
enhancing clarity while maintaining their voice and intent.
```

## Using as a Python Module

You can also import and use the ClaudeChatAgent class in your own code:

```python
from advanced_chat_agent import ClaudeChatAgent

# Create agent with custom system prompt
agent = ClaudeChatAgent(
    model="claude-sonnet-4-20250514",
    system_prompt="You are a helpful coding assistant."
)

# Send messages
response = agent.chat("How do I reverse a list in Python?")
print(response)

# Continue conversation with context
response = agent.chat("What about in JavaScript?")
print(response)

# Save conversation
agent.save_conversation("my_conversation.json")
```

## Available Models

- `claude-sonnet-4-20250514` - Claude Sonnet 4 (recommended for most uses)
- `claude-opus-4-20250514` - Claude Opus 4 (most capable)
- `claude-haiku-4-5-20251001` - Claude Haiku 4.5 (fastest, most cost-effective)

## Tips for Better Conversations

Based on the Claude prompting guide:

1. **Be clear and specific** - Provide context and details
2. **Use examples** - Show Claude what you're looking for
3. **Break down complex tasks** - Work through problems step-by-step
4. **Iterate** - Refine responses by asking for adjustments
5. **Use system prompts** - Define Claude's role and behavior upfront

## Error Handling

If you encounter errors:

- **Authentication Error**: Check that your API key is set correctly
- **Rate Limit Error**: You may need to slow down requests
- **Invalid Model**: Verify you're using a valid model name
- **Network Error**: Check your internet connection

## Cost Considerations

Token usage affects API costs:
- Track usage with the `/tokens` command
- Use shorter conversations for simple queries
- Consider using Claude Haiku for cost-effective applications

## Learn More

- [Anthropic API Documentation](https://docs.anthropic.com/)
- [Claude API Reference](https://docs.anthropic.com/en/api/messages)
- [Prompting Guide](https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering/overview)
