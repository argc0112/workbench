# VC Image Output Evaluation Annotation SOP

# Background
Based on previous annotations, add an image-importance ranking dimension to indicate each image's importance ranking within the entire meeting. In the first phase, annotate 33 meeting records only; more data will be added later.

# Annotation Method
For each image in a meeting record, identify the top ten most important images and rank them from 1 to 10.
Notes:
If a meeting record's document contains fewer than ten images, annotate as many as there are; if there are more than 10, annotate at most 10. You may refer to the previous annotation results:
1. Images recommended for the summary are usually ranked higher.
2. Images discussed multiple times are generally more important.
3. The judgment should be made in combination with the overall meeting content and document context.
ps: If you encounter a borderline case, multiple annotators may label it to verify consistency.

| Meeting Record Link | Meeting Record Name | Document Title | Document Link | Image ID | Block ID | Image | Discussion Time Range | Is the Image Highly Recommended for Summary Output | Image Importance Rank |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [Internal Meeting Record Link] | Algorithm Proposal Review Meeting Minutes | Algorithm Proposal Document | [Internal Document Link] | ABC123 | 10 | image.png | [Time Range 1] |  | 9 |
| [Internal Meeting Record Link] | Algorithm Proposal Review Meeting Minutes | Algorithm Proposal Document | [Internal Document Link] | DEF456 | 15 | image.png | [Time Range 1] |  | 10 |
| [Internal Meeting Record Link] | Algorithm Proposal Review Meeting Minutes | Algorithm Proposal Document | [Internal Document Link] | GHI789 | 20 | image.png | [Time Range 2] |  | 6 |
| [Internal Meeting Record Link] | Algorithm Proposal Review Meeting Minutes | Algorithm Proposal Document | [Internal Document Link] | JKL012 | 25 | image.png | [Time Range 3] |  | 5 |
| [Internal Meeting Record Link] | Algorithm Proposal Review Meeting Minutes | Algorithm Proposal Document | [Internal Document Link] | MNO345 | 30 | image.png | [Time Range 4] |  | 7 |
| [Internal Meeting Record Link] | Algorithm Proposal Review Meeting Minutes | Algorithm Proposal Document | [Internal Document Link] | PQR678 | 35 | image.png | [Time Range 5] |  | 8 |
| [Internal Meeting Record Link] | Algorithm Proposal Review Meeting Minutes | Algorithm Proposal Document | [Internal Document Link] | STU901 | 40 | image.png | [Time Range 6, Time Range 7, Time Range 8] |  | 3 |
| [Internal Meeting Record Link] | Algorithm Proposal Review Meeting Minutes | Algorithm Proposal Document | [Internal Document Link] | VWX234 | 45 | image.png | [Time Range 9, Time Range 10, Time Range 11] | Yes | 1 |
| [Internal Meeting Record Link] | Algorithm Proposal Review Meeting Minutes | Algorithm Proposal Document | [Internal Document Link] | YZA567 | 50 | image.png | [Time Range 12] |  | 4 |
| [Internal Meeting Record Link] | Algorithm Proposal Review Meeting Minutes | Algorithm Proposal Document | [Internal Document Link] | BCD890 | 55 | image.png | [Time Range 13, Time Range 14] |  | 2 |
