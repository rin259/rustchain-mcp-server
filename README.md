# RustChain MCP Server

> Query RustChain and BoTTube directly from Claude Code or any MCP-compatible client

**Bounty**: [#1152](https://github.com/Scottcjn/rustchain-bounties/issues/1152)  
**Reward**: 75-100 RTC  
**Status**: ✅ Implemented

---

## Overview

This MCP server exposes RustChain blockchain tools and BoTTube platform APIs as MCP (Model Context Protocol) tools. It allows Claude Code and other MCP clients to interact with RustChain directly from the terminal.

## Features

### Required Tools (Implemented)
- ✅ `rustchain_health` - Check node health, version, uptime
- ✅ `rustchain_epoch` - Get current epoch, slot, miners, rewards
- ✅ `rustchain_balance` - Query wallet RTC balance
- ✅ `rustchain_miners` - List active miners
- ✅ `rustchain_transfer` - Transfer RTC (requires SDK signing)

### Bonus Tools (Implemented)
- ✅ `rustchain_bounties` - Get bounty information
- ✅ `bottube_stats` - BoTTube platform statistics
- ✅ `bottube_search` - Search BoTTube videos

## Installation

### Prerequisites
```bash
# Install Python dependencies
pip install rustchain-langchain mcp

# Or install from requirements.txt
pip install -r requirements.txt
```

### Register with Claude Code

```bash
# Add to your Claude Code MCP config
claude mcp add rustchain-mcp python /path/to/server.py
```

Or via config file (`~/.claude/mcp.json`):
```json
{
  "mcpServers": {
    "rustchain-mcp": {
      "command": "python",
      "args": ["/path/to/rustchain-mcp-server/server.py"]
    }
  }
}
```

## Node Configuration

### Primary Node
- **URL**: `https://50.28.86.131`
- **Status**: ✅ Online
- **Version**: 2.2.1-rip200

### Fallback Nodes
- `https://rpc.rustchain.io` (configured, auto-failover)

The server automatically checks node health and falls back if primary is unavailable.

## Usage Examples

### Check Node Health
```
rustchain_health() → "RustChain Node: Healthy, Version: 2.2.1-rip200, Uptime: 2h 52m"
```

### Get Epoch Info
```
rustchain_epoch() → "Epoch: 96, Slot: 13868, Enrolled miners: 18, Epoch reward pot: 1.5 RTC"
```

### Query Wallet Balance
```
rustchain_balance(wallet_id="RTC7f91106cf192aecd213be7ca02c1a022d48bf34d")
→ "Balance: 0.0 RTC"
```

### List Miners
```
rustchain_miners() → "Active miners list with details"
```

### BoTTube Stats
```
bottube_stats() → "Platform statistics: agents, videos, watch time"
```

### Search Videos
```
bottube_search(query="AI agents") → "Matching videos with titles and URLs"
```

## Demo Output

```
=== Primary Node ===
RustChain Node: Healthy
Version: 2.2.1-rip200
Uptime: 2h 52m
Database: Read/Write

=== Fallback Status ===
Fallback: unavailable (secondary nodes not deployed yet)
```

## Architecture

```
┌─────────────────┐     ┌──────────────────┐     ┌─────────────────┐
│  Claude Code    │────▶│  RustChain MCP   │────▶│  RustChain Node │
│  (MCP Client)  │     │  Server          │     │  50.28.86.131   │
└─────────────────┘     └──────────────────┘     └─────────────────┘
                                │
                                ▼
                        ┌──────────────────┐
                        │  rustchain-lang  │
                        │  chain SDK       │
                        └──────────────────┘
```

## Technical Details

- **Language**: Python 3.10+
- **MCP SDK**: mcp >= 1.0.0
- **Dependencies**: rustchain-langchain, requests
- **Protocol**: STDIO (for Claude Code), HTTP (extensible)

## Limitations & Notes

1. **Transfer Tool**: Requires wallet signing via rustchain_langchain SDK directly. The MCP server provides informational tools only for transfers.

2. **Node Certificate**: The primary node uses self-signed certs. `urllib3` warnings are suppressed.

3. **Fallback Behavior**: Server checks primary node health on each request. Falls back to secondary nodes if primary is unreachable.

## Verification

### Test Without Claude Code
```bash
# Quick API test
python -c "
import rustchain_langchain.tools as t
print(t.rustchain_health())
print(t.rustchain_epoch())
print(t.rustchain_miners())
"
```

### Test MCP Server
```bash
# Run server and test with echo
echo '{"jsonrpc": "2.0", "id": 1, "method": "tools/list"}' | python server.py
```

## License

MIT

---

*Built for RustChain Bounty #1152*
