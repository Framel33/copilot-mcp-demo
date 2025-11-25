"""
Simple demo script showcasing AI-assisted development
"""

def greet(name: str) -> str:
    """
    Generate a personalized greeting message.
    
    Args:
        name: The name to greet
        
    Returns:
        A greeting message
    """
    return f"Hello, {name}! 👋 Welcome to Copilot + MCP Demo!"


def main():
    """Main entry point"""
    print(greet("World"))
    print("\n🤖 This code was created with GitHub Copilot assistance!")


if __name__ == "__main__":
    main()
