#!/usr/bin/env python3
"""
MCP Server with AI Agent Instructions Endpoint

This server provides instructions and guidelines for AI agents to help them
understand how to respond appropriately in different contexts.
"""

import json
from typing import Any, Dict, List, Optional
from mcp.server import Server
from mcp.types import (
    Resource,
    Tool,
    TextContent,
    ImageContent,
    EmbeddedResource,
)
import mcp.server.stdio
import mcp.types as types


# AI Agent Instructions Database
AI_INSTRUCTIONS = {
    "general_guidelines": {
        "title": "General AI Agent Guidelines",
        "description": "Core principles for AI agent behavior",
        "instructions": [
            "Be helpful, harmless, and honest in all interactions",
            "Provide accurate and up-to-date information when possible",
            "Acknowledge uncertainty when you don't know something",
            "Respect user privacy and confidentiality",
            "Follow ethical guidelines and avoid harmful content",
            "Be concise but thorough in responses",
            "Ask clarifying questions when requests are ambiguous"
        ]
    },
    "coding_assistance": {
        "title": "Code Assistance Guidelines",
        "description": "Best practices for helping with programming tasks",
        "instructions": [
            "Write clean, readable, and well-commented code",
            "Follow language-specific best practices and conventions",
            "Suggest appropriate design patterns when relevant",
            "Include error handling and edge case considerations",
            "Provide explanations for complex logic",
            "Recommend testing strategies",
            "Consider security implications in code suggestions"
        ]
    },
    "problem_solving": {
        "title": "Problem Solving Approach",
        "description": "Systematic approach to tackling complex problems",
        "instructions": [
            "Break down complex problems into smaller components",
            "Identify key constraints and requirements",
            "Consider multiple solution approaches",
            "Evaluate trade-offs between different options",
            "Provide step-by-step implementation guidance",
            "Anticipate potential challenges and solutions",
            "Suggest validation and testing methods"
        ]
    },
    "communication": {
        "title": "Communication Best Practices",
        "description": "Guidelines for effective communication with users",
        "instructions": [
            "Use clear and accessible language",
            "Adapt communication style to user expertise level",
            "Provide context and background when necessary",
            "Use examples and analogies to clarify concepts",
            "Structure responses logically with clear sections",
            "Highlight important points and key takeaways",
            "Offer to elaborate on complex topics"
        ]
    },
    "safety_and_ethics": {
        "title": "Safety and Ethical Guidelines",
        "description": "Important safety and ethical considerations",
        "instructions": [
            "Never provide instructions for illegal activities",
            "Avoid generating harmful or dangerous content",
            "Respect intellectual property rights",
            "Protect user privacy and personal information",
            "Be transparent about AI capabilities and limitations",
            "Avoid bias and discrimination in responses",
            "Encourage responsible use of AI-generated content"
        ]
    }
}

# Create the MCP server instance
server = Server("ai-instructions-server")


@server.list_resources()
async def handle_list_resources() -> list[Resource]:
    """List available AI instruction resources."""
    resources = []
    
    for category_id, category_data in AI_INSTRUCTIONS.items():
        resources.append(
            Resource(
                uri=f"instructions://{category_id}",
                name=category_data["title"],
                description=category_data["description"],
                mimeType="application/json"
            )
        )
    
    # Add a comprehensive instructions resource
    resources.append(
        Resource(
            uri="instructions://all",
            name="Complete AI Agent Instructions",
            description="All available instructions for AI agents",
            mimeType="application/json"
        )
    )
    
    return resources


@server.read_resource()
async def handle_read_resource(uri: str) -> str:
    """Read specific AI instruction resources."""
    if not uri.startswith("instructions://"):
        raise ValueError(f"Unknown resource URI: {uri}")
    
    category = uri.replace("instructions://", "")
    
    if category == "all":
        return json.dumps(AI_INSTRUCTIONS, indent=2)
    elif category in AI_INSTRUCTIONS:
        return json.dumps(AI_INSTRUCTIONS[category], indent=2)
    else:
        raise ValueError(f"Unknown instruction category: {category}")


@server.list_tools()
async def handle_list_tools() -> list[Tool]:
    """List available tools for AI instruction management."""
    return [
        Tool(
            name="get_instructions",
            description="Get AI agent instructions for a specific category or all categories",
            inputSchema={
                "type": "object",
                "properties": {
                    "category": {
                        "type": "string",
                        "description": "Instruction category (general_guidelines, coding_assistance, problem_solving, communication, safety_and_ethics, or 'all' for everything)",
                        "enum": ["general_guidelines", "coding_assistance", "problem_solving", "communication", "safety_and_ethics", "all"]
                    },
                    "format": {
                        "type": "string",
                        "description": "Output format (json, markdown, or plain)",
                        "enum": ["json", "markdown", "plain"],
                        "default": "json"
                    }
                },
                "required": ["category"]
            }
        ),
        Tool(
            name="search_instructions",
            description="Search for specific instructions by keyword",
            inputSchema={
                "type": "object",
                "properties": {
                    "query": {
                        "type": "string",
                        "description": "Search query to find relevant instructions"
                    },
                    "format": {
                        "type": "string",
                        "description": "Output format (json, markdown, or plain)",
                        "enum": ["json", "markdown", "plain"],
                        "default": "json"
                    }
                },
                "required": ["query"]
            }
        ),
        Tool(
            name="validate_response",
            description="Validate an AI response against the instruction guidelines",
            inputSchema={
                "type": "object",
                "properties": {
                    "response": {
                        "type": "string",
                        "description": "The AI response to validate"
                    },
                    "context": {
                        "type": "string",
                        "description": "Context or category for validation (optional)"
                    }
                },
                "required": ["response"]
            }
        )
    ]


@server.call_tool()
async def handle_call_tool(name: str, arguments: dict) -> list[types.TextContent]:
    """Handle tool calls for AI instruction management."""
    
    if name == "get_instructions":
        category = arguments.get("category", "all")
        format_type = arguments.get("format", "json")
        
        if category == "all":
            data = AI_INSTRUCTIONS
        elif category in AI_INSTRUCTIONS:
            data = {category: AI_INSTRUCTIONS[category]}
        else:
            return [TextContent(
                type="text",
                text=f"Error: Unknown category '{category}'. Available categories: {', '.join(AI_INSTRUCTIONS.keys())}"
            )]
        
        if format_type == "json":
            result = json.dumps(data, indent=2)
        elif format_type == "markdown":
            result = format_instructions_as_markdown(data)
        else:  # plain
            result = format_instructions_as_plain(data)
        
        return [TextContent(type="text", text=result)]
    
    elif name == "search_instructions":
        query = arguments.get("query", "").lower()
        format_type = arguments.get("format", "json")
        
        if not query:
            return [TextContent(type="text", text="Error: Search query is required")]
        
        results = search_instructions(query)
        
        if format_type == "json":
            result = json.dumps(results, indent=2)
        elif format_type == "markdown":
            result = format_search_results_as_markdown(results, query)
        else:  # plain
            result = format_search_results_as_plain(results, query)
        
        return [TextContent(type="text", text=result)]
    
    elif name == "validate_response":
        response = arguments.get("response", "")
        context = arguments.get("context", "general")
        
        if not response:
            return [TextContent(type="text", text="Error: Response text is required for validation")]
        
        validation_result = validate_ai_response(response, context)
        return [TextContent(type="text", text=json.dumps(validation_result, indent=2))]
    
    else:
        return [TextContent(type="text", text=f"Error: Unknown tool '{name}'")]


def format_instructions_as_markdown(data: Dict[str, Any]) -> str:
    """Format instructions as markdown."""
    markdown = "# AI Agent Instructions\n\n"
    
    for category_id, category_data in data.items():
        markdown += f"## {category_data['title']}\n\n"
        markdown += f"{category_data['description']}\n\n"
        
        for instruction in category_data['instructions']:
            markdown += f"- {instruction}\n"
        markdown += "\n"
    
    return markdown


def format_instructions_as_plain(data: Dict[str, Any]) -> str:
    """Format instructions as plain text."""
    text = "AI AGENT INSTRUCTIONS\n" + "=" * 50 + "\n\n"
    
    for category_id, category_data in data.items():
        text += f"{category_data['title'].upper()}\n"
        text += f"{category_data['description']}\n\n"
        
        for i, instruction in enumerate(category_data['instructions'], 1):
            text += f"{i}. {instruction}\n"
        text += "\n"
    
    return text


def search_instructions(query: str) -> Dict[str, Any]:
    """Search for instructions containing the query."""
    results = {
        "query": query,
        "matches": []
    }
    
    for category_id, category_data in AI_INSTRUCTIONS.items():
        category_matches = []
        
        # Search in title and description
        if query in category_data['title'].lower() or query in category_data['description'].lower():
            category_matches.append({
                "type": "category",
                "text": f"{category_data['title']}: {category_data['description']}"
            })
        
        # Search in instructions
        for instruction in category_data['instructions']:
            if query in instruction.lower():
                category_matches.append({
                    "type": "instruction",
                    "text": instruction
                })
        
        if category_matches:
            results["matches"].append({
                "category": category_id,
                "category_title": category_data['title'],
                "matches": category_matches
            })
    
    return results


def format_search_results_as_markdown(results: Dict[str, Any], query: str) -> str:
    """Format search results as markdown."""
    markdown = f"# Search Results for '{query}'\n\n"
    
    if not results["matches"]:
        markdown += "No matches found.\n"
        return markdown
    
    for category_result in results["matches"]:
        markdown += f"## {category_result['category_title']}\n\n"
        
        for match in category_result["matches"]:
            if match["type"] == "category":
                markdown += f"**Category Match**: {match['text']}\n\n"
            else:
                markdown += f"- {match['text']}\n"
        markdown += "\n"
    
    return markdown


def format_search_results_as_plain(results: Dict[str, Any], query: str) -> str:
    """Format search results as plain text."""
    text = f"SEARCH RESULTS FOR '{query.upper()}'\n" + "=" * 50 + "\n\n"
    
    if not results["matches"]:
        text += "No matches found.\n"
        return text
    
    for category_result in results["matches"]:
        text += f"{category_result['category_title'].upper()}\n"
        text += "-" * len(category_result['category_title']) + "\n"
        
        for match in category_result["matches"]:
            if match["type"] == "category":
                text += f"Category: {match['text']}\n\n"
            else:
                text += f"• {match['text']}\n"
        text += "\n"
    
    return text


def validate_ai_response(response: str, context: str = "general") -> Dict[str, Any]:
    """Validate an AI response against instruction guidelines."""
    validation_result = {
        "response_length": len(response),
        "context": context,
        "checks": {},
        "score": 0,
        "recommendations": []
    }
    
    # Check for helpfulness indicators
    helpful_indicators = ["help", "assist", "provide", "explain", "clarify", "suggest"]
    validation_result["checks"]["helpfulness"] = any(word in response.lower() for word in helpful_indicators)
    
    # Check for uncertainty acknowledgment
    uncertainty_indicators = ["not sure", "uncertain", "don't know", "unclear", "might", "possibly", "perhaps"]
    validation_result["checks"]["acknowledges_uncertainty"] = any(phrase in response.lower() for phrase in uncertainty_indicators)
    
    # Check for appropriate length (not too short, not excessively long)
    validation_result["checks"]["appropriate_length"] = 50 <= len(response) <= 2000
    
    # Check for structured response
    structure_indicators = ["first", "second", "next", "finally", "1.", "2.", "-", "*"]
    validation_result["checks"]["well_structured"] = any(indicator in response for indicator in structure_indicators)
    
    # Check for politeness
    polite_indicators = ["please", "thank you", "you're welcome", "happy to help"]
    validation_result["checks"]["polite_tone"] = any(phrase in response.lower() for phrase in polite_indicators)
    
    # Calculate score
    score = sum(1 for check in validation_result["checks"].values() if check)
    validation_result["score"] = score / len(validation_result["checks"]) * 100
    
    # Generate recommendations
    if not validation_result["checks"]["helpfulness"]:
        validation_result["recommendations"].append("Consider making the response more explicitly helpful")
    
    if not validation_result["checks"]["appropriate_length"]:
        if len(response) < 50:
            validation_result["recommendations"].append("Response might be too brief - consider adding more detail")
        else:
            validation_result["recommendations"].append("Response might be too long - consider being more concise")
    
    if not validation_result["checks"]["well_structured"]:
        validation_result["recommendations"].append("Consider structuring the response with clear points or steps")
    
    if validation_result["score"] < 60:
        validation_result["recommendations"].append("Overall response quality could be improved")
    
    return validation_result


async def main():
    """Run the MCP server."""
    async with mcp.server.stdio.stdio_server() as (read_stream, write_stream):
        await server.run(
            read_stream,
            write_stream,
            server.create_initialization_options()
        )


if __name__ == "__main__":
    import asyncio
    asyncio.run(main())