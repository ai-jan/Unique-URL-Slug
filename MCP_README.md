# MCP AI Instructions Server

This is a Model Context Protocol (MCP) server that provides instructions and guidelines for AI agents to help them understand how to respond appropriately in different contexts.

## Features

### Resources
The server provides access to categorized AI instruction sets:
- **General Guidelines**: Core principles for AI agent behavior
- **Coding Assistance**: Best practices for programming help
- **Problem Solving**: Systematic approach to complex problems  
- **Communication**: Guidelines for effective user interaction
- **Safety and Ethics**: Important safety and ethical considerations

### Tools
The server offers three main tools:

1. **get_instructions**: Retrieve instructions for specific categories
   - Supports multiple output formats (JSON, Markdown, Plain text)
   - Can fetch all instructions or specific categories

2. **search_instructions**: Search for instructions by keyword
   - Full-text search across all instruction categories
   - Multiple output format options

3. **validate_response**: Validate AI responses against guidelines
   - Checks for helpfulness, structure, appropriate length, politeness
   - Provides scoring and improvement recommendations

## Installation

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Run the server:
   ```bash
   python mcp_server.py
   ```

## Usage

### As an MCP Server
Configure your MCP client to use this server by adding it to your MCP configuration:

```json
{
  "mcpServers": {
    "ai-instructions": {
      "command": "python",
      "args": ["mcp_server.py"],
      "env": {}
    }
  }
}
```

### Testing
Run the test script to verify functionality:
```bash
python test_server.py
```

## Available Instruction Categories

### General Guidelines
Core principles including being helpful, honest, acknowledging uncertainty, and respecting privacy.

### Coding Assistance  
Best practices for code help including clean code principles, error handling, security considerations, and testing strategies.

### Problem Solving
Systematic approaches including breaking down problems, identifying constraints, evaluating trade-offs, and providing step-by-step guidance.

### Communication
Effective communication practices including clear language, appropriate expertise level, structured responses, and helpful examples.

### Safety and Ethics
Important safety guidelines including avoiding illegal content, protecting privacy, being transparent about limitations, and avoiding bias.

## API Examples

### Get All Instructions (JSON)
```python
await handle_call_tool("get_instructions", {
    "category": "all",
    "format": "json"
})
```

### Search for Coding-Related Instructions
```python
await handle_call_tool("search_instructions", {
    "query": "code",
    "format": "markdown"
})
```

### Validate an AI Response
```python
await handle_call_tool("validate_response", {
    "response": "Your AI response text here",
    "context": "coding_assistance"
})
```

## Resource URIs

- `instructions://general_guidelines` - General AI behavior guidelines
- `instructions://coding_assistance` - Programming help best practices  
- `instructions://problem_solving` - Problem-solving approaches
- `instructions://communication` - Communication guidelines
- `instructions://safety_and_ethics` - Safety and ethical considerations
- `instructions://all` - Complete instruction set

## Response Validation

The validation tool checks responses for:
- **Helpfulness**: Contains helpful language and assistance indicators
- **Uncertainty Acknowledgment**: Appropriately acknowledges when unsure
- **Appropriate Length**: Neither too brief nor excessively long
- **Structure**: Well-organized with clear points or steps
- **Politeness**: Uses courteous and professional tone

Scores are provided as percentages with specific recommendations for improvement.

## Contributing

To add new instruction categories or modify existing ones, update the `AI_INSTRUCTIONS` dictionary in `mcp_server.py`. Each category should include:
- `title`: Human-readable category name
- `description`: Brief description of the category
- `instructions`: List of specific instruction strings

## License

This MCP server is provided as-is for educational and development purposes.