# Smart List Feature Optimization Requirements

# Requirement Background
The todo extraction feature of Smart List has already been optimized and has shown clear improvement, but there are still several detailed interaction issues at the product layer. These require unified optimization to keep improving the user experience.

# Requirement Description

## Story 1: Guidance Prompt When the Feature Toggle Is Disabled

| Requirement Description | Illustration |
| --- | --- |
| When the system detects that the user has not enabled the smart item extraction toggle, it should display a reminder dialog guiding the user to enable it. If the user closes the dialog, the reminder should not be shown again within the configured validity period; after the validity period ends or when the user switches devices, the reminder may be triggered again. If the user clicks "Enable Now," the dialog closes and the toggle is enabled automatically, while the user receives a success message confirming the operation. |  |


## Story 2: Add Select-All for Unscheduled Items

| Requirement Description | Illustration |
| --- | --- |
| When the user selects items, in addition to checking them one by one, the user can click the select-all checkbox on the left side of the unscheduled area to select items in bulk. This select-all action is not affected by the current selection state: clicking it performs select-all, and clicking it again clears the selection. In the select-all state, the bottom action bar adds a "Complete" option; clicking "Complete" marks all selected items as completed. Other actions such as merge, delete, and close remain unchanged. |  |


## Story 3: One-Click AI Scheduling of Unscheduled Items to Today's Calendar

| Requirement Description | Illustration |
| --- | --- |
| After the user selects items, add a new "Smart Schedule to Today's Calendar" option to the action menu. Clicking it schedules the selected items to today's calendar in batch. The specific scheduling logic is as follows:<br>1. Schedulable time range: Based on the user's schedule data from the past month, use the earliest and latest schedule times as today's schedulable window;<br>2. Rest-period filtering: Automatically exclude common rest periods (such as lunch breaks and evening meal/rest time), but still allow non-work items (such as meals or naps) to be scheduled;<br>3. Time validity: Only schedule time slots after the current time;<br>4. Smart inference logic: Recall the user's historical scheduling records for similar items (time slots and duration), and combine them with currently free calendar slots (no schedule, or unconfirmed/tentative schedule periods) to infer suitable time slots and duration for the items;<br>5. Short-item handling: Very short items (such as quick confirmation or follow-up tasks) are shown directly at the top of the calendar and do not occupy a specific time slot;<br>6. Capacity limit: If some items cannot be scheduled because the calendar is full, display a prompt describing how many were scheduled successfully and how many were not, and guide the user to adjust manually;<br>7. Workflow: After submission, show a "Smart scheduling in progress" state and support cancellation; when scheduling is completed, show the result. Items are displayed in the calendar with dashed borders, and the user can choose to confirm or cancel the arrangement;<br>8. Conflict handling: If schedule conflicts occur during scheduling, ignore the conflicts and continue. |  |


## Story 4: Optimize the AI Tool Interaction Experience

| Requirement Description | Illustration |
| --- | --- |
| Optimize the effectiveness of the AI tool recommendation feature and add the following interaction improvements:<br>1. Pinned recommendations at the top: Recommended tools are pinned at the top of the dialog box and selected by default, with priority given to solving the user's conversational needs;<br>2. Tool management: Users can unselect or remove pinned recommended tools, and can also choose more tools through the tool entry point. Selected tools are pinned at the top, and left-right switching is supported when there are many tools;<br>3. Invocation visualization: During response loading, show the name of the tool currently being called by the model and a brief description of the operation (without detailed steps);<br>4. Background generation: Automatically start the recommended tool generation flow when the item details page is opened. Generation continues in the background after the page is closed, and the latest result is displayed when the page is reopened. |  |
