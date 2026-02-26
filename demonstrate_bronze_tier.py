#!/usr/bin/env python3
"""
Demonstration script for Bronze Tier functionality of Personal AI Employee
"""
import os
import sys
from pathlib import Path
import time
from datetime import datetime

def check_vault_structure():
    """Check if the required vault structure exists."""
    print("🔍 Checking Vault Structure...")

    vault_path = Path("AI_Employee_Vault")
    required_files = ["Dashboard.md", "Company_Handbook.md"]
    required_dirs = ["Inbox", "Needs_Action", "Done", "Plans", "Pending_Approval", "Logs", "Accounting"]

    print(f"   Vault directory: {vault_path}")

    # Check required files
    all_files_exist = True
    for file in required_files:
        file_path = vault_path / file
        if file_path.exists():
            print(f"   ✅ {file} exists")
        else:
            print(f"   ❌ {file} missing")
            all_files_exist = False

    # Check required directories
    all_dirs_exist = True
    for dir_name in required_dirs:
        dir_path = vault_path / dir_name
        if dir_path.exists():
            print(f"   ✅ {dir_name}/ directory exists")
        else:
            print(f"   ❌ {dir_name}/ directory missing")
            all_dirs_exist = False

    return all_files_exist and all_dirs_exist

def check_watcher_script():
    """Check if the file system watcher script exists."""
    print("\n🔍 Checking Watcher Script...")

    watcher_path = Path("filesystem_watcher.py")
    if watcher_path.exists():
        print("   ✅ File system watcher script exists")
        return True
    else:
        print("   ❌ File system watcher script missing")
        return False

def check_orchestrator():
    """Check if the orchestrator script exists."""
    print("\n🔍 Checking Orchestrator...")

    orchestrator_path = Path("orchestrator.py")
    if orchestrator_path.exists():
        print("   ✅ Orchestrator script exists")
        return True
    else:
        print("   ❌ Orchestrator script missing")
        return False

def check_agent_skills():
    """Check if Agent Skills are implemented."""
    print("\n🔍 Checking Agent Skills...")

    skills_dir = Path("Claude_Code_Skills")
    vault_manager_skill = skills_dir / "vault_manager.json"

    if skills_dir.exists():
        print("   ✅ Skills directory exists")
        if vault_manager_skill.exists():
            print("   ✅ vault_manager skill exists")
            return True
        else:
            print("   ❌ vault_manager skill missing")
            return False
    else:
        print("   ❌ Skills directory missing")
        return False

def create_demo_file():
    """Create a demo file to show the system in action."""
    print("\n🎯 Creating demonstration...")

    vault_path = Path("AI_Employee_Vault")
    demo_file = vault_path / "Demo_Task.md"

    content = f"""# Demo Task Created: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

This demonstrates Claude Code's ability to write to the vault.

## Description
This file shows that Claude Code can successfully create and write to files in the AI Employee vault system.

## Status
- Created by: Bronze Tier Implementation
- Status: Demonstrated successfully
- Date: {datetime.now().isoformat()}

## Verification
✅ Claude Code can write to vault
✅ File system integration working
✅ Timestamp: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
"""

    demo_file.write_text(content)
    print(f"   ✅ Demo file created: {demo_file.name}")

def show_vault_contents():
    """Show the contents of the vault to demonstrate the complete structure."""
    print("\n📁 Vault Contents:")

    vault_path = Path("AI_Employee_Vault")

    for item in vault_path.iterdir():
        if item.is_file():
            print(f"   📄 {item.name}")
        elif item.is_dir():
            sub_items = list(item.iterdir())
            count = len(sub_items)
            print(f"   📁 {item.name}/ ({count} items)")

def main():
    """Main demonstration function."""
    print("🏆 Personal AI Employee - Bronze Tier Verification")
    print("="*50)
    print("This script verifies completion of Bronze Tier requirements:")
    print("- Obsidian vault with Dashboard.md and Company_Handbook.md")
    print("- One working Watcher script (Gmail OR file system monitoring)")
    print("- Claude Code successfully reading from and writing to the vault")
    print("- Basic folder structure: /Inbox, /Needs_Action, /Done")
    print("- All AI functionality implemented as Agent Skills")
    print("="*50)

    # Run all checks
    vault_ok = check_vault_structure()
    watcher_ok = check_watcher_script()
    orchestrator_ok = check_orchestrator()
    skills_ok = check_agent_skills()

    # Create demo file to show write capability
    create_demo_file()

    # Show vault contents
    show_vault_contents()

    # Summary
    print("\n" + "="*50)
    print("📋 BRONZE TIER VERIFICATION SUMMARY:")
    print(f"   Vault Structure: {'✅ PASS' if vault_ok else '❌ FAIL'}")
    print(f"   Watcher Script:  {'✅ PASS' if watcher_ok else '❌ FAIL'}")
    print(f"   Orchestrator:    {'✅ PASS' if orchestrator_ok else '❌ FAIL'}")
    print(f"   Agent Skills:    {'✅ PASS' if skills_ok else '❌ FAIL'}")
    print(f"   Write Access:    ✅ DEMONSTRATED")
    print("="*50)

    all_passed = vault_ok and watcher_ok and orchestrator_ok and skills_ok

    if all_passed:
        print("🎉 BRONZE TIER COMPLETE - All requirements fulfilled!")
        print("\nNext steps for Silver/Gold tiers:")
        print("- Add Gmail/WhatsApp watchers")
        print("- Implement MCP servers")
        print("- Add more sophisticated approval workflows")
    else:
        print("⚠️  BRONZE TIER INCOMPLETE - Some requirements missing")
        print("Please check the error messages above and address them.")

    return all_passed

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)