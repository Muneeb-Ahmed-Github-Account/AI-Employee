"""
Orchestrator for AI Employee

This script manages the flow of tasks between different directories in the vault.
It checks for new items in Needs_Action and can trigger Claude Code processing.
"""
import time
import logging
from pathlib import Path
from datetime import datetime
import json

# Set up logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

class AI_Employee_Orchestrator:
    def __init__(self, vault_path: str = "AI_Employee_Vault"):
        self.vault_path = Path(vault_path)
        self.needs_action = self.vault_path / "Needs_Action"
        self.done = self.vault_path / "Done"
        self.plans = self.vault_path / "Plans"
        self.pending_approval = self.vault_path / "Pending_Approval"
        self.dashboard = self.vault_path / "Dashboard.md"

        # Create directories if they don't exist
        self.needs_action.mkdir(exist_ok=True)
        self.done.mkdir(exist_ok=True)
        self.plans.mkdir(exist_ok=True)
        self.pending_approval.mkdir(exist_ok=True)

    def check_needs_action(self):
        """Check for files in Needs_Action directory."""
        action_files = list(self.needs_action.glob("*.md"))
        return action_files

    def update_dashboard(self, activity_description):
        """Update the dashboard with recent activity."""
        if self.dashboard.exists():
            content = self.dashboard.read_text()
        else:
            content = f"""# Dashboard

## Business Overview

### Current Status
- **Date:** {datetime.now().strftime('%Y-%m-%d')}
- **Active Projects:** 0
- **Bank Balance:** $0.00
- **Pending Tasks:** 0
- **Completed Today:** 0

## Recent Activity
"""

        # Add new activity to the top of the Recent Activity section
        activity_line = f"- [{datetime.now().strftime('%Y-%m-%d %H:%M')}] {activity_description}\n"

        # Find the position to insert the new activity
        lines = content.split('\n')
        new_lines = []
        inserted = False

        for line in lines:
            new_lines.append(line)
            if line.startswith("## Recent Activity") and not inserted:
                # Add the activity after the header
                next_line_idx = lines.index(line) + 1
                # Skip any existing activity items
                while next_line_idx < len(lines) and lines[next_line_idx].startswith("- ["):
                    next_line_idx += 1
                # Insert our new activity
                new_lines.insert(next_line_idx, activity_line.rstrip())
                inserted = True

        # If no recent activity section was found, add it
        if not inserted:
            new_lines.extend(["", "## Recent Activity", activity_line.rstrip()])

        updated_content = '\n'.join(new_lines)
        self.dashboard.write_text(updated_content)
        logger.info(f"Dashboard updated with: {activity_description}")

    def process_needs_action_file(self, file_path):
        """Process a single file from Needs_Action."""
        logger.info(f"Processing file: {file_path.name}")

        # Read the file content
        content = file_path.read_text()

        # Update dashboard with processing activity
        self.update_dashboard(f"Started processing {file_path.name}")

        # For demo purposes, let's just move the file to Done after processing
        # In a real implementation, this would trigger Claude Code to process the file
        done_file = self.done / file_path.name
        file_path.rename(done_file)

        # Update dashboard with completion
        self.update_dashboard(f"Completed processing {file_path.name}")

        logger.info(f"Moved {file_path.name} to Done folder")

    def run_cycle(self):
        """Run one cycle of checking and processing."""
        logger.info("Starting orchestrator cycle")

        # Check for files in Needs_Action
        action_files = self.check_needs_action()

        if action_files:
            logger.info(f"Found {len(action_files)} files in Needs_Action")
            for file_path in action_files:
                self.process_needs_action_file(file_path)
        else:
            logger.info("No files in Needs_Action")

        # Update dashboard with cycle completion
        self.update_dashboard("Completed processing cycle")

        return len(action_files)

    def run_continuous(self, interval=30):
        """Run the orchestrator continuously."""
        logger.info(f"Starting continuous orchestrator (checking every {interval}s)")

        try:
            while True:
                processed_count = self.run_cycle()

                if processed_count > 0:
                    logger.info(f"Processed {processed_count} files, continuing...")
                else:
                    logger.info(f"No files to process, sleeping for {interval}s...")

                time.sleep(interval)

        except KeyboardInterrupt:
            logger.info("Orchestrator stopped by user")


def main():
    """Main function to run the orchestrator."""
    orchestrator = AI_Employee_Orchestrator()

    print("AI Employee Orchestrator")
    print("1. Run single cycle")
    print("2. Run continuously")

    choice = input("Select option (1 or 2): ")

    if choice == "1":
        print("Running single cycle...")
        orchestrator.run_cycle()
        print("Cycle completed.")
    elif choice == "2":
        interval = input("Enter check interval in seconds (default 30): ")
        try:
            interval = int(interval) if interval else 30
        except ValueError:
            interval = 30
        print(f"Running continuously with {interval}s interval...")
        orchestrator.run_continuous(interval)
    else:
        print("Invalid choice")


if __name__ == "__main__":
    main()