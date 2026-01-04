#!/usr/bin/env python3
"""
Simple Chat Agent using Claude API

This script creates a basic chat interface where you can have a conversation
with Claude. It maintains conversation history for context.
"""

import anthropic
import os

def main():
    # Initialize the Anthropic client
    # Make sure to set your API key as an environment variable: ANTHROPIC_API_KEY
    client = anthropic.Anthropic(
        api_key=os.environ.get("ANTHROPIC_API_KEY")
    )
    
    # Conversation history
    conversation_history = []
    
    print("Claude Chat Agent")
    print("=" * 50)
    print("Type 'quit' or 'exit' to end the conversation")
    print("=" * 50)
    print()
    
    while True:
        # Get user input
        user_input = input("You: ").strip()
        
        # Check for exit commands
        if user_input.lower() in ['quit', 'exit']:
            print("Goodbye!")
            break
        
        # Skip empty inputs
        if not user_input:
            continue
        
        # Add user message to history
        conversation_history.append({
            "role": "user",
            "content": user_input
        })
        
        try:
            # Send message to Claude
            response = client.messages.create(
                model="claude-sonnet-4-20250514",  # Latest Claude Sonnet model
                max_tokens=1024,
                messages=conversation_history
            )
            
            # Extract Claude's response
            assistant_message = response.content[0].text
            
            # Add assistant response to history
            conversation_history.append({
                "role": "assistant",
                "content": assistant_message
            })
            
            # Display Claude's response
            print(f"\nClaude: {assistant_message}\n")
            
        except Exception as e:
            print(f"\nError: {e}\n")
            # Remove the last user message if there was an error
            conversation_history.pop()

if __name__ == "__main__":
    main()
