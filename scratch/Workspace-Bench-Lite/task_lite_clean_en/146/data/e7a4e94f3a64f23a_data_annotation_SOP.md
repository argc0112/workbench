# Data Annotation SOP

# Data
Corresponding markdown file:

# Annotation
There are the following 3 tasks:
Download missing images
Background: Some image types in the current online documents (such as visual charts and framework diagrams) do not yet support automatic loading and must be downloaded manually.
Detailed instructions:
Find the missing images:
Method 1: Find the corresponding markdown file (the markdown file is located in the designated location), where images that need to be downloaded manually are marked with "To Be Added"
Method 2: Directly check rows where the "Image" column is empty in the data table
Download the missing images
Method: Open the link to the corresponding online document, locate the image (confirm the position with the markdown file), download it locally, and save it as an image file in the required format (for example, a `.png` named with a unique identifier).
If the image cannot be downloaded directly (such as some special chart formats), you may use the system screenshot function instead.
Upload the downloaded image to the corresponding row in the data table.
Position of the image in the meeting discussion - annotate the timestamp
Open the corresponding meeting record link and check the time period during which the image was discussed in the meeting.
Annotation format: If it is mentioned multiple times, fill in one time range per line; if it is not mentioned, leave it blank.
Example:
[00:15, 00:30]
[01:05, 01:20]
Whether the image is highly recommended for inclusion in the summary
Based on the meeting record content, determine whether the image is recommended as a key chart in the final summary. As an initial interpretation, this refers to images that were discussed extensively during the meeting. Specific criteria will be refined later based on actual needs.
Annotation format: If it is recommended for summary output, write "Yes".
If all three tasks above have been completed, select "Yes" in the "Annotated" column.
