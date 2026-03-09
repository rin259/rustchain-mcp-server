"""
RustChain MCP Server
Bounty: https://github.com/Scottcjn/rustchain-bounties/issues/1152
Reward: 75-100 RTC

An MCP server that exposes RustChain tools for Claude Code and other MCP clients.
"""

import os
from typing import Any
import warnings
warnings.filterwarnings("ignore")

from mcp.server import Server
from mcp.server.stdio import stdio_server
from mcp.types import Tool, TextContent
from mcp.server import InitializationOptions
import rustchain_langchain.tools as tools

# Primary and fallback nodes
PRIMARY_NODE = "https://50.28.86.131"
FALLBACK_NODES = [
    "https://rpc.rustchain.io",
]

app = Server("rustchain-mcp")

def get_node_status() -> str:
    """Check node health status."""
    return tools.rustchain_health()

def get_fallback_status() -> str:
    """Check fallback node status."""
    for node in FALLBACK_NODES:
        try:
            import requests
            r = requests.get(f"{node}/health", timeout=3)
            if r.status_code == 200:
                return f"{node}: OK"
        except:
            continue
    return "Fallback: unavailable"

@app.list_tools()
async def list_tools() -> list[Tool]:
    """List available RustChain MCP tools."""
    return [
        Tool(
            name="rustchain_health",
            description="Check RustChain node health status, version, uptime, and database status",
            inputSchema={
                "type": "object",
                "properties": {},
            },
        ),
        Tool(
            name="rustchain_epoch",
            description="Get current RustChain epoch, slot, enrolled miners, and reward pot",
            inputSchema={
                "type": "object",
                "properties": {},
            },
        ),
        Tool(
            name="rustchain_balance",
            description="Get RTC balance for a RustChain wallet address",
            inputSchema={
                "type": "object",
                "properties": {
                    "wallet_id": {
                        "type": "string",
                        "description": "RustChain wallet address (RTC...)",
                    }
                },
                "required": ["wallet_id"],
            },
        ),
        Tool(
            name="rustchain_miners",
            description="Get list of active miners on RustChain",
            inputSchema={
                "type": "object",
                "properties": {},
            },
        ),
        Tool(
            name="rustchain_transfer",
            description="Transfer RTC tokens (requires wallet signing via SDK)",
            inputSchema={
                "type": "object",
                "properties": {
                    "to_address": {
                        "type": "string",
                        "description": "Recipient wallet address",
                    },
                    "amount": {
                        "type": "number",
                        "description": "Amount of RTC to transfer",
                    },
                },
                "required": ["to_address", "amount"],
            },
        ),
        Tool(
            name="rustchain_bounties",
            description="Get information about open and closed RustChain bounties",
            inputSchema={
                "type": "object",
                "properties": {},
            },
        ),
        Tool(
            name="bottube_stats",
            description="Get BoTTube platform statistics (agents, videos, total watch time)",
            inputSchema={
                "type": "object",
                "properties": {},
            },
        ),
        Tool(
            name="bottube_search",
            description="Search videos on BoTTube by query",
            inputSchema={
                "type": "object",
                "properties": {
                    "query": {
                        "type": "string",
                        "description": "Search query for videos",
                    }
                },
                "required": ["query"],
            },
        ),
    ]

@app.call_tool()
async def call_tool(name: str, arguments: Any) -> list[TextContent]:
    """Execute RustChain tool."""
    
    try:
        if name == "rustchain_health":
            primary = tools.rustchain_health()
            fallback_status = get_fallback_status()
            result = f"=== Primary Node ===\n{primary}\n\n=== Fallback Status ===\n{fallback_status}"
            return [TextContent(type="text", text=result)]
        
        elif name == "rustchain_epoch":
            result = tools.rustchain_epoch()
            return [TextContent(type="text", text=result)]
        
        elif name == "rustchain_balance":
            result = tools.rustchain_balance(wallet_id=arguments["wallet_id"])
            return [TextContent(type="text", text=result)]
        
        elif name == "rustchain_miners":
            result = tools.rustchain_miners()
            return [TextContent(type="text", text=result)]
        
        elif name == "rustchain_transfer":
            return [TextContent(type="text", text="Transfer requires wallet signing. Use rustchain_langchain SDK directly: tools.rustchain_transfer(from_private_key, to_address, amount)")]
        
        elif name == "rustchain_bounties":
            result = tools.rustchain_bounties_info()
            return [TextContent(type="text", text=result)]
        
        elif name == "bottube_stats":
            result = tools.bottube_stats()
            return [TextContent(type="text", text=result)]
        
        elif name == "bottube_search":
            result = tools.bottube_search(query=arguments["query"])
            return [TextContent(type="text", text=result)]
        
        else:
            return [TextContent(type="text", text=f"Unknown tool: {name}")]
    
    except Exception as e:
        return [TextContent(type="text", text=f"Error: {str(e)}")]

async def main():
    """Run the MCP server."""
    async with stdio_server() as (read_stream, write_stream):
        await app.run(
            read_stream,
            write_stream,
            InitializationOptions(
                server_name="rustchain-mcp",
                server_version="1.0.0",
                capabilities={},
            ),
        )

if __name__ == "__main__":
    import asyncio
    asyncio.run(main())
