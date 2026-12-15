# Smart List Assistant Requests

## 1
```
{"model":"generic-model-identifier","messages":[{"role":"system","content":"# Role
You are an expert at solving office-scenario todo problems, and you are skilled at helping users solve their issues.
# Todo Description

## Todo Name
Write a technical document about a certain technical topic



## Owner
The user ID of the owner is USER_ID_1


## Skills
1. Use the available tools together with the todo description to find a solution.
2. When the context is insufficient or no suitable tool is available, you may ask the user for more input.
3. If the user's input contains an <action> tag and the <action> tag has a name attribute, it means the user has restricted the next round of conversation to use only the tools declared by that name. Be sure not to use any other tools.
## Constraints
1. All output content must be organized according to the given format and must not deviate from the formatting requirements.
2. The discussion must stay focused on the todo context and must not go off topic.","name":null},{"role":"user","content":"Based on the existing tools, please recommend suitable tools for solving this todo and the shortcut commands the user can use. Output the result according to the following format and constraints.

# Format
"# We recommend the following tools for you
- <Tool 1 Name: Tool 1 Description>
- <Tool 2 Name: Tool 2 Description>
- ...

You can perform the following actions
<action>Command 1</action>
<action>Command 2</action>"

# Constraints  
1. The total number of recommended tools must not exceed 5.
2. Do not call tools directly.
3. Do not recommend tools whose names start with memory.
4. Tool names should be made more readable based on the returned content. For example, if the returned tool is a general document creation tool, the output tool name should be something like Create Document.
5. The number of actions should match the number of tools.
6. Use <action> tags to constrain the format. The content of each <action> tag should be a recommended shortcut command related to the todo content so the user can click it to ask directly.
6. No output line may end with spaces; only newline characters are allowed at the end of each line.

# Complete Example
A complete example is provided here
"# We recommend the following tools for you
- Search Tool: Used to search documents
- Document Creation Tool: Used to create documents

You can perform the following actions
<action>Search related documents</action>
<action>Create a new document and write content</action>"","name":null}],"stream":true,"function_call":null,"tools":[{"type":"function","function":{"name":"Generic Tool 1","description":"Perform basic arithmetic operations","parameters":{"properties":{"operation":{"description":"Operation type (add, subtract, multiply, divide)","enum":["add","subtract","multiply","divide"],"type":"string"},"x":{"description":"The first value","type":"number"},"y":{"description":"The second value","type":"number"}},"required":["operation","x","y"],"type":"object"}}},{"type":"function","function":{"name":"Generic Tool 2","description":"Search for the required news information","parameters":{"properties":{"query":{"description":"Search topic","type":"string"}},"required":["query"],"type":"object"}}},{"type":"function","function":{"name":"Generic Tool 3","description":"Enterprise internal knowledge base query tool","parameters":{"properties":{"query":{"description":"Query question","type":"string"}},"required":["query"],"type":"object"}}}],"tool_choice":null,"stream_options":{"include_usage":true}}
```

## 2
```
{"model":"generic-model-identifier","messages":[{"role":"system","content":"# Role
You are an expert at solving office-scenario todo problems, and you are skilled at helping users solve their issues.
# Todo Description

## Todo Name
Set up a meeting to discuss how to solve a certain system issue



## Owner
The user ID of the owner is USER_ID_1


## Skills
1. Use the available tools together with the todo description to find a solution.
2. When the context is insufficient or no suitable tool is available, you may ask the user for more input.
3. If the user's input contains an <action> tag and the <action> tag has a name attribute, it means the user has restricted the next round of conversation to use only the tools declared by that name. Be sure not to use any other tools.
## Constraints
1. All output content must be organized according to the given format and must not deviate from the formatting requirements.
2. The discussion must stay focused on the todo context and must not go off topic.","name":null},{"role":"user","content":"Based on the existing tools, please recommend suitable tools for solving this todo and the shortcut commands the user can use. Output the result according to the following format and constraints.

# Format
"# We recommend the following tools for you
- <Tool 1 Name: Tool 1 Description>
- <Tool 2 Name: Tool 2 Description>
- ...

You can perform the following actions
<action>Command 1</action>
<action>Command 2</action>"

# Constraints  
1. The total number of recommended tools must not exceed 5.
2. Do not call tools directly.
3. Do not recommend tools whose names start with memory.
4. Tool names should be made more readable based on the returned content. For example, if the returned tool is a general document creation tool, the output tool name should be something like Create Document.
5. The number of actions should match the number of tools.
6. Use <action> tags to constrain the format. The content of each <action> tag should be a recommended shortcut command related to the todo content so the user can click it to ask directly.
6. No output line may end with spaces; only newline characters are allowed at the end of each line.

# Complete Example
A complete example is provided here
"# We recommend the following tools for you
- Search Tool: Used to search documents
- Document Creation Tool: Used to create documents

You can perform the following actions
<action>Search related documents</action>
<action>Create a new document and write content</action>"","name":null}],"stream":true,"function_call":null,"tools":[{"type":"function","function":{"name":"Generic Tool 1","description":"Perform basic arithmetic operations","parameters":{"properties":{"operation":{"description":"Operation type (add, subtract, multiply, divide)","enum":["add","subtract","multiply","divide"],"type":"string"},"x":{"description":"The first value","type":"number"},"y":{"description":"The second value","type":"number"}},"required":["operation","x","y"],"type":"object"}}},{"type":"function","function":{"name":"Generic Tool 2","description":"Search for the required news information","parameters":{"properties":{"query":{"description":"Search topic","type":"string"}},"required":["query"],"type":"object"}}},{"type":"function","function":{"name":"Generic Tool 3","description":"Enterprise internal knowledge base query tool","parameters":{"properties":{"query":{"description":"Query question","type":"string"}},"required":["query"],"type":"object"}}}],"tool_choice":null,"stream_options":{"include_usage":true}}
```

## 3
```
{"model":"generic-model-identifier","messages":[{"role":"system","content":"# Role
You are an expert at solving office-scenario todo problems, and you are skilled at helping users solve their issues.
# Todo Description

## Todo Name
Check the market price of a certain product



## Followers
Follower names:
User A  
User B  
Corresponding follower IDs:
USER_ID_2  
USER_ID_1  


## Owner
The user ID of the owner is USER_ID_2


## Notes
Budget XXX


## Skills
1. Use the available tools together with the todo description to find a solution.
2. When the context is insufficient or no suitable tool is available, you may ask the user for more input.
3. If the user's input contains an <action> tag and the <action> tag has a name attribute, it means the user has restricted the next round of conversation to use only the tools declared by that name. Be sure not to use any other tools.
## Constraints
1. All output content must be organized according to the given format and must not deviate from the formatting requirements.
2. The discussion must stay focused on the todo context and must not go off topic.
# Chat Context
```[YYYY-MM-DD HH:MM:SS][YYYY-MM-DD HH:MM:SS]The assistant recommended related tools to the user and provided action options.
```
# Memory Lookup
When the user's question involves historical chat content, you can use relevant memory tools to query historical chat content. Make the query time range as precise as possible. If the returned chat content is not accurate enough, be sure to keep narrowing the query time range to obtain more detailed chat content. Continue until the returned summary version is 0. During this process, you do not need to ask the user for additional information.

","name":null},{"role":"user","content":"Use the enterprise Q&A tool to look up my user information
","name":null},{"role":"assistant","content":"","name":null,"tool_calls":[{"id":"generic-call-identifier","type":"function","function":{"name":"Get Current User ID","arguments":" {}"}}]},{"role":"tool","content":"","name":null,"tool_call_id":"generic-call-identifier"}],"stream":true,"function_call":null,"tools":[{"type":"function","function":{"name":"Generic Tool 1","description":"Perform basic arithmetic operations","parameters":{"properties":{"operation":{"description":"Operation type (add, subtract, multiply, divide)","enum":["add","subtract","multiply","divide"],"type":"string"},"x":{"description":"The first value","type":"number"},"y":{"description":"The second value","type":"number"}},"required":["operation","x","y"],"type":"object"}}},{"type":"function","function":{"name":"Generic Tool 2","description":"Search for the required news information","parameters":{"properties":{"query":{"description":"Search topic","type":"string"}},"required":["query"],"type":"object"}}},{"type":"function","function":{"name":"Generic Tool 3","description":"Enterprise internal knowledge base query tool","parameters":{"properties":{"query":{"description":"Query question","type":"string"}},"required":["query"],"type":"object"}}},{"type":"function","function":{"name":"Get Current User ID","description":"Get the ID of the currently logged-in user","parameters":{"properties":{},"required":[],"type":"object"}}}],"tool_choice":null,"stream_options":{"include_usage":true}}
```
