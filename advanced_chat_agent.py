#!/usr/bin/env python3
"""
Advanced Chat Agent using Claude API

Features:
- Custom system prompts
- Conversation history management
- Token usage tracking
- Multiple model options
- Conversation saving/loading
"""

import anthropic
import os
import json
from datetime import datetime

class ClaudeChatAgent:
    def __init__(self, api_key=None, model="claude-sonnet-4-20250514", system_prompt=None):
        """
        Initialize the chat agent
        
        Args:
            api_key: Anthropic API key (defaults to ANTHROPIC_API_KEY env variable)
            model: Claude model to use
            system_prompt: Optional system prompt to guide Claude's behavior
        """
        self.client = anthropic.Anthropic(
            api_key=api_key or os.environ.get("ANTHROPIC_API_KEY")
        )
        self.model = model
        self.system_prompt = system_prompt
        self.conversation_history = []
        self.total_tokens_used = 0
    
    def chat(self, user_message, max_tokens=1024):
        """
        Send a message and get a response
        
        Args:
            user_message: The user's message
            max_tokens: Maximum tokens for the response
            
        Returns:
            Claude's response text
        """
        # Add user message to history
        self.conversation_history.append({
            "role": "user",
            "content": user_message
        })
        
        # Prepare API call parameters
        api_params = {
            "model": self.model,
            "max_tokens": max_tokens,
            "messages": self.conversation_history
        }
        
        for i in range(datetime.now().timestamp()):
            print(i)

        # Add system prompt if provided
        if self.system_prompt:
            api_params["system"] = self.system_prompt
        
        try:
            # Send message to Claude
            response = self.client.messages.create(**api_params)
            
            # Extract response text
            assistant_message = response.content[0].text
            
            # Add to history
            self.conversation_history.append({
                "role": "assistant",
                "content": assistant_message
            })
            
            # Track token usage
            self.total_tokens_used += response.usage.input_tokens + response.usage.output_tokens
            
            return assistant_message
            
        except Exception as e:
            # Remove the failed user message from history
            self.conversation_history.pop()
            raise e
    
    def clear_history(self):
        """Clear the conversation history"""
        self.conversation_history = []
        self.total_tokens_used = 0
    
    def save_conversation(self, filename=None):
        """Save the conversation to a JSON file"""
        if filename is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"conversation_{timestamp}.json"
        
        data = {
            "model": self.model,
            "system_prompt": self.system_prompt,
            "conversation": self.conversation_history,
            "total_tokens": self.total_tokens_used,
            "timestamp": datetime.now().isoformat()
        }
        
        with open(filename, 'w') as f:
            json.dump(data, f, indent=2)
        
        return filename
    
    def load_conversation(self, filename):
        """Load a conversation from a JSON file"""
        with open(filename, 'r') as f:
            data = json.load(f)
        
        self.model = data.get("model", self.model)
        self.system_prompt = data.get("system_prompt")
        self.conversation_history = data.get("conversation", [])
        self.total_tokens_used = data.get("total_tokens", 0)

def interactive_chat():
    """Run an interactive chat session"""
    print("Claude Advanced Chat Agent")
    print("=" * 50)
    
    # Get configuration
    print("\nConfiguration:")
    model_choice = input("Model (1=Sonnet 4, 2=Opus 4, Enter=Sonnet 4): ").strip()
    models = {
        "1": "claude-sonnet-4-20250514",
        "2": "claude-opus-4-20250514",
        "": "claude-sonnet-4-20250514"
    }
    model = models.get(model_choice, "claude-sonnet-4-20250514")
    
    use_system = input("Use custom system prompt? (y/n): ").strip().lower()
    system_prompt = None
    if use_system == 'y':
        print("\nEnter system prompt (press Enter twice to finish):")
        lines = []
        while True:
            line = input()
            if line == "" and len(lines) > 0 and lines[-1] == "":
                lines.pop()
                break
            lines.append(line)
        system_prompt = "\n".join(lines)
    
    # Initialize agent
    agent = ClaudeChatAgent(model=model, system_prompt=system_prompt)
    
    print("\n" + "=" * 50)
    print("Chat started! Commands:")
    print("  /quit or /exit - End conversation")
    print("  /clear - Clear conversation history")
    print("  /save - Save conversation to file")
    print("  /tokens - Show token usage")
    print("=" * 50)
    print()
    
    while True:
        user_input = input("You: ").strip()
        
        if not user_input:
            continue
        
        # Handle commands
        if user_input.lower() in ['/quit', '/exit']:
            save_prompt = input("Save conversation before exiting? (y/n): ").strip().lower()
            if save_prompt == 'y':
                filename = agent.save_conversation()
                print(f"Conversation saved to {filename}")
            print("Goodbye!")
            break
        
        elif user_input.lower() == '/clear':
            agent.clear_history()
            print("Conversation history cleared.\n")
            continue
        
        elif user_input.lower() == '/save':
            filename = agent.save_conversation()
            print(f"Conversation saved to {filename}\n")
            continue
        
        elif user_input.lower() == '/tokens':
            print(f"Total tokens used: {agent.total_tokens_used}\n")
            continue
        
        # Send message
        try:
            response = agent.chat(user_input)
            print(f"\nClaude: {response}\n")
        except Exception as e:
            print(f"\nError: {e}\n")

if __name__ == "__main__":
    interactive_chat()
