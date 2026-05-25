## ADDED Requirements

### Requirement: 3-Item Daily Checklist
The system SHALL provide a list of exactly 3 daily tasks that can be marked as complete or incomplete.

#### Scenario: Marking a task complete
- **WHEN** the user toggles a task checkbox
- **THEN** the system updates the task status and persists this state across Streamlit reruns.

### Requirement: Task Customization
The system SHALL allow the user to edit the text for each of the 3 daily tasks.

#### Scenario: Editing task text
- **WHEN** the user inputs new text for a task
- **THEN** the task list updates to reflect the new text.
