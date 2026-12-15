# Spreadsheet Layout Annotation Operating Guidelines [Basic Edition]

# Annotation Content

## Regions and Types

### Table Region (header + data only)
Single table
Multiple tables

### Table Header Region

### Table Description

### Form
KV key-value table

### Other
Single row or single column

## Grouping
Group related elements such as tables and headers

## Whether Transposition Is Supported
Whether tables and forms support transposition

# Data

# Annotation Method
Use the designated annotation template.
Basic requirements: It must include file identifier, file, worksheet identifier, and similar information. Multiple records from the same file must be grouped under the same parent record.
Data recording rules: Each row (child record) must record the position and type information of one region:
- Type
- `x1y1` is the coordinate of the top-left corner of the region
- `x2y2` is the coordinate of the bottom-right corner of the region
- Validation identifier: automated validation result
Notes:
1. Unhide rows and columns before annotation to avoid missing hidden content.
2. Hidden tables also need to be annotated.
3. Group identifier: group related regions according to the rules and use consecutive numbers as group IDs.

# Description of Complex Scenarios
Reference colors for different region types:
- Table: red
- Table header: green
- Table description: orange
- Form: blue
- Other: gray
Complex scenario example 1
