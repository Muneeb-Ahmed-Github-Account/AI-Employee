# Personal AI Employee - Bronze Tier Implementation

This project implements the Bronze Tier requirements of the "Personal AI Employee Hackathon 0: Building Autonomous FTEs in 2026".

## Bronze Tier Requirements Completed

1. ✅ **Obsidian vault with Dashboard.md and Company_Handbook.md**
2. ✅ **One working Watcher script (File System Monitoring)**
3. ✅ **Claude Code successfully reading from and writing to the vault**
4. ✅ **Basic folder structure: /Inbox, /Needs_Action, /Done**
5. ✅ **All AI functionality implemented as Agent Skills**

## Project Structure

```
AI_Employee_Vault/
├── Dashboard.md
├── Company_Handbook.md
├── Inbox/
├── Needs_Action/
├── Done/
├── Plans/
├── Pending_Approval/
├── Logs/
├── Accounting/
└── Drop_Folder/ (for the file system watcher)
```

## Files Created

### Core Vault Files
- `Dashboard.md` - Main dashboard with business overview
- `Company_Handbook.md` - Rules of engagement and operating procedures
- `Test_Vault_Access.md` - Demonstrates vault integration

### Watcher System
- `filesystem_watcher.py` - Monitors file drops and creates action items
- `requirements.txt` - Dependencies for the watcher

### Orchestrator
- `orchestrator.py` - Manages task flow between directories
- `Claude_Code_Skills/vault_manager.json` - Agent Skills for Claude Code

## How to Run

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Start the File System Watcher
```bash
python filesystem_watcher.py
```

### 3. Run the Orchestrator
```bash
python orchestrator.py
# Choose option 1 for single cycle or option 2 for continuous operation
```

### 4. Test the System
1. Place a file in `AI_Employee_Vault/Drop_Folder/`
2. Watch as the filesystem watcher detects it
3. Check `Needs_Action` folder for the generated metadata file
4. Run the orchestrator to process the item

## Agent Skills

The vault_manager skill provides Claude Code with the following capabilities:
- Read and update the dashboard
- Create new tasks in Needs_Action
- Check for pending tasks
- Access company handbook

## Security & Privacy

- All data stored locally in the Obsidian vault
- No external services required for core functionality
- Human-in-the-loop approach for sensitive actions

## Next Steps

For Silver or Gold tier implementation, consider adding:
- Gmail watcher integration
- WhatsApp automation
- MCP servers for external actions
- More sophisticated approval workflows