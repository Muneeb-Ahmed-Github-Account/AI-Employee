# Example Claude Code Interaction

This document demonstrates how Claude Code would interact with the AI Employee vault system.

## Example Workflow: Process a New Task

When Claude Code receives a prompt to process tasks in the vault, it would:

1. **Read the Company Handbook** to understand rules of engagement
2. **Check the Needs_Action folder** for pending tasks
3. **Read the Dashboard** to understand current status
4. **Process each task** according to its type and priority
5. **Update the Dashboard** with completion status
6. **Move completed tasks** to the Done folder

## Example Task Processing

Let's say there's a file in Needs_Action called `FILE_DROP_20260220_example.pdf.md`:

```markdown
---
type: file_drop
original_name: example.pdf
size: 123456
file_type: document_review
status: pending
priority: medium
created: 2026-02-20T10:30:00
---

# New File Received for Processing

**Original File:** example.pdf
**Size:** 123456 bytes
**Type:** document_review

## Description
A new file has been dropped into the system for processing.

## Suggested Actions
- [ ] Review file contents
- [ ] Determine appropriate processing action
- [ ] Complete requested task
- [ ] Move to /Done when finished
```

Claude Code would process this by:
1. Reading the file metadata
2. Determining that it needs document review
3. Following company handbook guidelines
4. Performing the review (potentially using external tools)
5. Updating the status and moving to Done

## Vault Access Patterns

Claude Code would use standard file system operations to:
- Read files: `Read(file_path)`
- Write files: `Write(file_path, content)`
- List directories: Check folder contents
- Move files: Rename operations to move between folders

This demonstrates the core requirement of Claude Code successfully reading from and writing to the vault.