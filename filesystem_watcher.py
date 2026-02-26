"""
File System Watcher for AI Employee

This script monitors a designated drop folder and creates action files
in the /Needs_Action directory when new files are detected.
"""
import time
import logging
from pathlib import Path
import shutil
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
from datetime import datetime

# Set up logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('watcher.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

class DropFolderHandler(FileSystemEventHandler):
    """Handler for file system events in the drop folder."""

    def __init__(self, vault_path: str):
        self.vault_path = Path(vault_path)
        self.needs_action = self.vault_path / 'Needs_Action'
        self.inbox = self.vault_path / 'Inbox'
        self.drop_folder = self.vault_path / 'Drop_Folder'  # Where files are dropped for processing

        # Create folders if they don't exist
        self.needs_action.mkdir(exist_ok=True)
        self.inbox.mkdir(exist_ok=True)
        self.drop_folder.mkdir(exist_ok=True)

        logger.info(f"Drop folder handler initialized")
        logger.info(f"Drop folder: {self.drop_folder}")
        logger.info(f"Needs Action: {self.needs_action}")

    def on_created(self, event):
        """Handle file creation events."""
        if event.is_directory:
            return

        source = Path(event.src_path)
        logger.info(f"New file detected: {source.name}")

        # Create metadata file in Needs_Action
        self.create_metadata_file(source)

        # Also copy original file to Inbox for reference
        dest_inbox = self.inbox / source.name
        shutil.copy2(source, dest_inbox)
        logger.info(f"File copied to Inbox: {dest_inbox}")

    def on_moved(self, event):
        """Handle file move events."""
        if event.is_directory:
            return

        source = Path(event.src_path)
        logger.info(f"File moved: {source.name}")

        # Create metadata file in Needs_Action
        self.create_metadata_file(source)

    def create_metadata_file(self, source: Path):
        """Create a markdown file with metadata about the detected file."""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        meta_filename = f"FILE_DROP_{timestamp}_{source.name}.md"
        meta_path = self.needs_action / meta_filename

        file_size = source.stat().st_size

        # Determine file type based on extension
        file_ext = source.suffix.lower()
        if file_ext in ['.pdf', '.doc', '.docx']:
            action_type = "document_review"
        elif file_ext in ['.csv', '.xlsx', '.xls']:
            action_type = "data_processing"
        elif file_ext in ['.jpg', '.jpeg', '.png', '.gif']:
            action_type = "image_processing"
        else:
            action_type = "general_processing"

        content = f"""---
type: file_drop
original_name: {source.name}
size: {file_size}
file_type: {action_type}
status: pending
priority: medium
created: {datetime.now().isoformat()}
---

# New File Received for Processing

**Original File:** {source.name}
**Size:** {file_size} bytes
**Type:** {action_type}

## Description
A new file has been dropped into the system for processing.

## Suggested Actions
- [ ] Review file contents
- [ ] Determine appropriate processing action
- [ ] Complete requested task
- [ ] Move to /Done when finished

## File Details
- Location: {source.parent}
- Created: {datetime.fromtimestamp(source.stat().st_ctime)}
- Modified: {datetime.fromtimestamp(source.stat().st_mtime)}
"""

        meta_path.write_text(content)
        logger.info(f"Metadata file created: {meta_path}")


def main():
    """Main function to run the file system watcher."""
    vault_path = Path("AI_Employee_Vault")

    # Ensure vault directory exists
    vault_path.mkdir(exist_ok=True)

    # Create the handler
    event_handler = DropFolderHandler(str(vault_path))

    # Create the observer
    observer = Observer()
    observer.schedule(event_handler, str(event_handler.drop_folder), recursive=False)

    # Start the observer
    observer.start()
    logger.info(f"File System Watcher started. Monitoring: {event_handler.drop_folder}")
    logger.info("Press Ctrl+C to stop the watcher")

    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()
        logger.info("File System Watcher stopped by user")

    observer.join()
    logger.info("File System Watcher exited cleanly")


if __name__ == "__main__":
    main()