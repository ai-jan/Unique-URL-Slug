#!/usr/bin/env python3
"""
Example MCP Client for AI Instructions Server

This script demonstrates how to interact with the MCP AI Instructions Server
from a client application.
"""

import json
import asyncio
from mcp_server import (
    handle_list_resources,
    handle_read_resource,
    handle_call_tool
)


async def example_usage():
    """Demonstrate various ways to use the MCP server."""
    
    print("🤖 MCP AI Instructions Server - Example Usage")
    print("=" * 60)
    
    # Example 1: Get all available instruction categories
    print("\n📋 Example 1: List all instruction categories")
    print("-" * 40)
    resources = await handle_list_resources()
    for resource in resources:
        if resource.uri != "instructions://all":
            print(f"• {resource.name}")
    
    # Example 2: Get specific instructions in different formats
    print("\n📖 Example 2: Get coding instructions in markdown format")
    print("-" * 40)
    result = await handle_call_tool("get_instructions", {
        "category": "coding_assistance",
        "format": "markdown"
    })
    print(result[0].text)
    
    # Example 3: Search for specific topics
    print("\n🔍 Example 3: Search for 'security' related instructions")
    print("-" * 40)
    result = await handle_call_tool("search_instructions", {
        "query": "security",
        "format": "plain"
    })
    print(result[0].text)
    
    # Example 4: Validate different AI responses
    print("\n✅ Example 4: Validate AI responses")
    print("-" * 40)
    
    # Good response example
    good_response = """I'd be happy to help you debug that code! Let me break down the problem step by step:

1. First, let's identify the error message
2. Then we'll check the syntax and logic
3. Finally, I'll suggest some improvements

Could you please share the specific error you're encountering?"""
    
    result = await handle_call_tool("validate_response", {
        "response": good_response,
        "context": "coding_assistance"
    })
    validation = json.loads(result[0].text)
    print(f"Good Response Score: {validation['score']:.1f}%")
    print("✓ Well-structured, helpful, asks clarifying questions")
    
    # Poor response example
    poor_response = "Fix it."
    
    result = await handle_call_tool("validate_response", {
        "response": poor_response,
        "context": "coding_assistance"
    })
    validation = json.loads(result[0].text)
    print(f"\nPoor Response Score: {validation['score']:.1f}%")
    print("✗ Too brief, not helpful, lacks structure")
    if validation['recommendations']:
        print("Recommendations:")
        for rec in validation['recommendations']:
            print(f"  • {rec}")
    
    # Example 5: Get instructions for different contexts
    print("\n🎯 Example 5: Context-specific instructions")
    print("-" * 40)
    
    contexts = ["communication", "safety_and_ethics"]
    for context in contexts:
        result = await handle_call_tool("get_instructions", {
            "category": context,
            "format": "plain"
        })
        lines = result[0].text.split('\n')
        title = lines[0] if lines else context.replace('_', ' ').title()
        print(f"\n{title}:")
        # Show first 3 instructions
        instruction_lines = [line for line in lines if line.strip().startswith(('1.', '2.', '3.'))]
        for line in instruction_lines[:3]:
            print(f"  {line.strip()}")
        if len(instruction_lines) > 3:
            print(f"  ... and {len(instruction_lines) - 3} more")
    
    print("\n" + "=" * 60)
    print("🎉 Example completed! The MCP server is ready for integration.")
    print("\nTo use this server in your MCP client:")
    print("1. Add it to your MCP configuration")
    print("2. Use the tools to get instructions and validate responses")
    print("3. Integrate the guidelines into your AI agent's behavior")


if __name__ == "__main__":
    asyncio.run(example_usage())