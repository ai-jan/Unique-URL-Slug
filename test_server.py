#!/usr/bin/env python3
"""
Test script for the MCP AI Instructions Server

This script demonstrates how to interact with the MCP server
and test its functionality.
"""

import json
import asyncio
from mcp_server import (
    handle_list_resources,
    handle_read_resource,
    handle_list_tools,
    handle_call_tool
)


async def test_resources():
    """Test resource listing and reading."""
    print("=== Testing Resources ===")
    
    # List resources
    resources = await handle_list_resources()
    print(f"Available resources ({len(resources)}):")
    for resource in resources:
        print(f"  - {resource.name}: {resource.uri}")
    
    print("\n--- Reading specific resource ---")
    # Read a specific resource
    instructions = await handle_read_resource("instructions://coding_assistance")
    data = json.loads(instructions)
    print(f"Coding assistance instructions:")
    for instruction in data['instructions']:
        print(f"  • {instruction}")


async def test_tools():
    """Test tool functionality."""
    print("\n=== Testing Tools ===")
    
    # List tools
    tools = await handle_list_tools()
    print(f"Available tools ({len(tools)}):")
    for tool in tools:
        print(f"  - {tool.name}: {tool.description}")
    
    print("\n--- Testing get_instructions tool ---")
    # Test get_instructions
    result = await handle_call_tool("get_instructions", {
        "category": "general_guidelines",
        "format": "markdown"
    })
    print("General guidelines (markdown format):")
    print(result[0].text[:300] + "..." if len(result[0].text) > 300 else result[0].text)
    
    print("\n--- Testing search_instructions tool ---")
    # Test search_instructions
    result = await handle_call_tool("search_instructions", {
        "query": "code",
        "format": "plain"
    })
    print("Search results for 'code':")
    print(result[0].text[:400] + "..." if len(result[0].text) > 400 else result[0].text)
    
    print("\n--- Testing validate_response tool ---")
    # Test validate_response
    test_response = "I'd be happy to help you with that coding problem. First, let's break it down into smaller parts. Please provide more details about what you're trying to achieve."
    result = await handle_call_tool("validate_response", {
        "response": test_response,
        "context": "coding_assistance"
    })
    validation = json.loads(result[0].text)
    print(f"Response validation score: {validation['score']:.1f}%")
    print("Checks passed:")
    for check, passed in validation['checks'].items():
        print(f"  - {check}: {'✓' if passed else '✗'}")


async def main():
    """Run all tests."""
    print("Testing MCP AI Instructions Server")
    print("=" * 50)
    
    await test_resources()
    await test_tools()
    
    print("\n" + "=" * 50)
    print("All tests completed!")


if __name__ == "__main__":
    asyncio.run(main())