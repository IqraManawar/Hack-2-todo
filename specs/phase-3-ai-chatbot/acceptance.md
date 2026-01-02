# Phase 3: AI Chatbot - Acceptance Criteria

## AC-1: Natural Language Understanding

### AC-1.1: Basic Commands
- [ ] "Add [task]" creates a todo
- [ ] "Create a todo for [task]" creates a todo
- [ ] "Remind me to [task]" creates a todo
- [ ] "Show my todos" lists pending todos
- [ ] "What are my tasks?" lists pending todos
- [ ] "Mark [task] as done" completes the todo
- [ ] "Delete [task]" deletes the todo (with confirmation)

### AC-1.2: Date Parsing
- [ ] "tomorrow" resolves to correct date
- [ ] "next Monday" resolves correctly
- [ ] "in 3 days" resolves correctly
- [ ] "end of week" resolves to Friday
- [ ] "January 20th" resolves correctly

### AC-1.3: Priority Detection
- [ ] "urgent" maps to critical priority
- [ ] "important" maps to high priority
- [ ] "ASAP" maps to critical priority
- [ ] "when you can" maps to low priority
- [ ] "not urgent" maps to low priority

### AC-1.4: Complex Queries
- [ ] "Show high priority todos due this week" works
- [ ] "What work tasks are overdue?" works
- [ ] "List my completed todos" works
- [ ] "Find todos about groceries" works

## AC-2: MCP Tools

### AC-2.1: create_todo
- [ ] Creates todo with title only
- [ ] Creates todo with all optional fields
- [ ] Categories are created if needed
- [ ] Returns created todo details

### AC-2.2: list_todos
- [ ] Returns todos with default filters
- [ ] Filters by status work
- [ ] Filters by priority work
- [ ] Filters by category work
- [ ] Search finds matching todos
- [ ] Date range filters work

### AC-2.3: update_todo
- [ ] Updates single field
- [ ] Updates multiple fields
- [ ] Clears due date when requested
- [ ] Returns updated todo

### AC-2.4: complete_todo / uncomplete_todo
- [ ] Marks single todo complete
- [ ] Marks multiple todos complete
- [ ] Can uncomplete a completed todo
- [ ] Returns updated status

### AC-2.5: delete_todo
- [ ] Requires confirmation
- [ ] Deletes after confirmation
- [ ] Cancels on "no" response
- [ ] Supports multiple deletions

### AC-2.6: get_stats
- [ ] Returns accurate counts
- [ ] Returns priority breakdown
- [ ] Returns category breakdown
- [ ] Returns completion rate

## AC-3: Conversation Management

### AC-3.1: Context Maintenance
- [ ] Remembers todos mentioned in conversation
- [ ] "that one" refers to previously mentioned todo
- [ ] "change it to tomorrow" uses context
- [ ] Can reference by title from earlier message

### AC-3.2: Multi-Turn Dialogues
- [ ] Follow-up questions work
- [ ] "Also add X" after creation works
- [ ] Corrections handled ("no, I meant...")
- [ ] Clarification requests work

### AC-3.3: Conversation History
- [ ] New conversation starts fresh
- [ ] History persists across page reloads
- [ ] Can clear conversation
- [ ] History doesn't exceed token limits

## AC-4: Chat Interface

### AC-4.1: UI Components
- [ ] Message input field present
- [ ] Send button works
- [ ] Enter key sends message
- [ ] Messages display correctly
- [ ] User vs assistant messages distinguished
- [ ] Typing indicator shows during processing

### AC-4.2: Message Formatting
- [ ] Todo lists formatted nicely
- [ ] Statistics displayed clearly
- [ ] Errors shown appropriately
- [ ] Links are clickable
- [ ] Long messages handle well

### AC-4.3: User Experience
- [ ] Quick action suggestions for new users
- [ ] Loading states visible
- [ ] Smooth scrolling to new messages
- [ ] Mobile-friendly layout

## AC-5: Error Handling

### AC-5.1: API Errors
- [ ] Claude API failure shows user-friendly message
- [ ] Network errors handled gracefully
- [ ] Retry mechanism for transient errors
- [ ] Rate limits handled with queue/delay

### AC-5.2: Tool Errors
- [ ] Todo not found handled
- [ ] Permission denied handled
- [ ] Validation errors shown
- [ ] Tool errors retry appropriately

### AC-5.3: User Input Errors
- [ ] Empty messages prevented
- [ ] Unclear requests ask for clarification
- [ ] Ambiguous todo references ask for selection

## AC-6: Integration

### AC-6.1: Phase 2 Integration
- [ ] Uses same authentication
- [ ] Todos appear in list view
- [ ] Changes from chat visible in UI
- [ ] Changes from UI visible in chat

### AC-6.2: Real-Time Sync
- [ ] Created todos appear immediately
- [ ] Completed todos update UI
- [ ] Stats refresh after changes

## Test Scenarios

### Scenario 1: First-Time User
```
User: "Hello"
Bot: "Hi! I'm your todo assistant. I can help you manage your tasks.
     Try saying 'Add buy groceries' or 'Show my todos'."

User: "Add finish homework"
Bot: "Created 'Finish homework'. Would you like to set a due date or priority?"

User: "Make it due tomorrow"
Bot: "Updated! 'Finish homework' is now due tomorrow (Jan 16)."
```

### Scenario 2: Complex Query
```
User: "What urgent work tasks do I have this week?"
Bot: "You have 3 high/critical priority work tasks due this week:
     1. [Critical] Submit quarterly report - Due: Wed
     2. [High] Review team proposals - Due: Thu
     3. [High] Update project timeline - Due: Fri"
```

### Scenario 3: Context-Aware
```
User: "Add call the dentist"
Bot: "Created 'Call the dentist'."

User: "Actually make it call the doctor"
Bot: "Updated the todo to 'Call the doctor'."

User: "And set it for Monday morning"
Bot: "Done! 'Call the doctor' is now due Monday at 9:00 AM."
```

### Scenario 4: Confirmation Flow
```
User: "Delete all completed todos"
Bot: "I found 5 completed todos. Are you sure you want to delete:
     - Buy groceries (completed yesterday)
     - Send email (completed 2 days ago)
     ... and 3 more?
     Reply 'yes' to confirm or 'no' to cancel."

User: "Yes"
Bot: "Deleted 5 completed todos."
```

### Scenario 5: Error Recovery
```
User: "Complete the meeting todo"
Bot: "I found 3 todos with 'meeting':
     1. Team meeting prep
     2. Schedule client meeting
     3. Meeting notes
     Which one did you mean?"

User: "The first one"
Bot: "Marked 'Team meeting prep' as completed!"
```

## Performance Criteria

| Metric | Target |
|--------|--------|
| Response time (p50) | <2 seconds |
| Response time (p95) | <4 seconds |
| Intent accuracy | >90% |
| Entity extraction accuracy | >85% |
| Successful tool execution | >95% |

## Definition of Done

Phase 3 is complete when:

1. All acceptance criteria above are met
2. MCP tools fully implemented and tested
3. Chat interface integrated into web app
4. Conversation history persisted
5. Response times meet targets
6. Claude API costs are reasonable (<$0.01 per conversation)
7. Error handling is robust
8. Integration with Phase 2 is seamless
9. User experience is smooth and intuitive
