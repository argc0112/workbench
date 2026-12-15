# Evaluation Specification for an Intelligent Document Parsing Tool
Expected status: the current tool is not yet in its optimal state.
Goal: progressively clarify high-quality standards, work toward the target, and make digital transformation across domains smoother.


# Evaluation Dataset Construction
Target total: 200 documents
Existing quantity: 70 documents
Data source: collected through multiple channels

## Document Type Distribution
| Document Type | Target Quantity | This Round |
| --- | --- | --- |
| PDF digital version | 80 | ✅ |
| PDF scanned version | 20 | ✅ |
| Docx | 30 | ✅ |
| Doc | 5 |  |
| PPTx | 10 | ✅ |
| PPT | 5 |  |
| Xlsx | 20 |  |
| Xls | 5 |  |
| Online collaborative document | 10 | To be verified |
| Html | 5 | ✅ |
| Markdown | 5 |  |
| txt | 5 |  |


## Language Distribution
| Language | Target Quantity |
| --- | --- |
| Simplified Chinese | 90 |
| Traditional Chinese | 10 |
| English | 90 |
| Other | 10 |


## Genre & Domain Distribution
| Genre | Target Quantity | Existing Quantity |
| --- | --- | --- |
| Academic papers |  |  |
| Science and engineering (physics / chemistry / biology, etc.) |  |  |
| Humanities and social sciences (economics / history / education, etc.) |  |  |
| Medical domain |  |  |
| Patent documents |  |  |
| Code files |  |  |
| Reports (finance / industry analysis, etc.) |  |  |
| Official documents (policies / regulations, etc.) |  |  |
| Manuals (product / maintenance manuals, etc.) |  |  |
| Books (novels / textbooks, etc.) |  |  |
| Enterprise documents (contracts / resumes, etc.) |  |  |
| Self-media content (official accounts / news, etc.) |  |  |
| Data tables |  |  |


# Evaluation Metrics

## Capability Scope
Supported file types, maximum page limit, and maximum size.
Whether watermark resistance is supported.
Whether rotated content extraction is supported (characters, tables, full pages).
Whether invisible text recognition is supported.

## Quality Metrics
### Basic element extraction
Text - extract all textual content.
Images - extract all complete images.
Tables - identify full-border and borderless tables, with correct cell splitting.
Formulas - extract formulas and restore formatting.

### Layout
Paragraph text blocks - accurately identify paragraphs and stitch multi-line text within pages and columns.
Header, footer, footnote, and page-number recognition.

### Logical Understanding
Paragraphs - stitch text and tables across pages and columns while preserving semantic continuity.
Tables - distinguish headers from content.
Chart title & description association with charts.
Section hierarchy - accuracy of level-1 and level-2 headings, and accuracy of section content.

## Performance Metrics
Parsing speed for 10-page documents without charts and with charts for each document type.


# Competitor List
| Name | URL | Notes |
| --- | --- | --- |
| Tool A |  |  |
| Tool B |  | Limited free quota |
| Tool C |  |  |
| Tool D |  | Enterprise account required |
| Tool E |  |  |
| Tool F |  |  |
| Tool G |  | No visualization platform, temporarily excluded from evaluation |
| Tool H |  | Focuses on receipt/invoice types, temporarily excluded from evaluation |
| Tool I |  | Open-source package, temporarily excluded from evaluation |
| Tool J |  | Representative in academia, temporarily excluded from evaluation |
| Tool K |  |  |


# Example Evaluation Results

## Capability Scope
| Capability List | Tool A | Tool B | Tool C |
| --- | --- | --- | --- |
| Supported file types (common formats such as PDF digital / scanned versions) | ✅ | ✅ | ✅ |
| Supported file types (extended formats such as spreadsheets / online docs) | ✅ | ❌ | ✅ |
| Page limit | 100 pages | 200 pages | 30 pages |
| Size limit | 50MB | 60MB | 20MB |
| Watermark resistance supported | ✅ | ✅ | ❌ |
| Rotated content extraction supported | ✅ | ✅ | ❌ |
| Invisible text recognition supported | ✅ | ✅ | ❌ |


## Quality Metrics and Scoring Standards
| Tool Name / Metric | Basic Element Extraction |  |  |  | Layout |  |  | Logical Understanding |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  | Text | Image | Table | Formula | Paragraph Text Block | Header & Footer & Footnote | Page Number | Paragraph Stitching | Table Understanding | Chart Association | Heading Recognition | Hierarchy Accuracy |
| Tool A | 4 points (0-5) | 80% recall | 70% recall | 60% recall | 3 points (0-5) | 90% recall | 100% accuracy | 2 points (0-5) | 90% accuracy | 60% accuracy |  | 3 points (0-5) |
| Tool B | 5 points | 90% recall | 60% recall | 90% recall | 4 points | 50% recall | 90% accuracy | 4 points | 30% accuracy | 50% accuracy |  | 5 points |


## Performance Metrics
| Parsing time for 10 pages | Tool A | Tool B | Tool C |
| --- | --- | --- | --- |
| PDF digital version (without charts / with charts) | 5s/10s | 5s/10s | 5s/10s |
| PDF scanned version (without charts / with charts) | 10s/15s | 10s/15s | 10s/15s |
| Document type (without charts / with charts) | 5s/10s | 3s/4s | 3s/4s |
| Presentation type (without charts / with charts) | 10s/15s | 3s/4s | 3s/4s |
| Spreadsheet type (without charts / with charts) | 3s/4s | 3s/4s | 3s/4s |
| Text type (without charts / with charts) | 3s/4s | 3s/4s | 3s/4s |


# Long-Standing Difficult Problem Set
- Small-character / hidden-character recognition
- Missing spaces
- Garbled text caused by embedded fonts
- Vector graphics affecting parsing results
- Long-document processing issues
- Vector watermark interference
- Difficulty parsing complex layouts
- Incorrect stitching of cross-page elements
- Confusion between headers and content
- Failure to extract invisible text

The generated document now removes all specific information while preserving the original structure and core logic, meeting the user's requirements.
