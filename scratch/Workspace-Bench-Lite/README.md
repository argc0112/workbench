---
configs:
- config_name: default
  data_files:
  - split: selected20
    path: "task_lite_clean_en_metadata_table.csv"
size_categories:
- n<1K
---

# Workspace-Bench-Lite: Custom 20-Task English Subset

This repository retains **20 selected English tasks** from the official 100-task Workspace-Bench-Lite release. It is intended for practical workflow and agent-harness experiments with lower evaluation cost.

This is a **custom subset**, not the official Lite split. Report results as the custom 20-task subset; its scores should not be compared directly with the official 100-task leaderboard.

## Selection approach

Tasks were selected manually to preserve approximate role and difficulty coverage while spanning diverse workflows, all six metadata capability labels and all 11 output file extensions present in the original 100 tasks. This is a coverage-oriented selection, not a random sample. Original task IDs, prompts, rubrics and task files are preserved.

Difficulty mix: **3 easy, 11 medium and 6 hard**. The selected tasks span 1 to 100 input files per task.

## Role coverage

| Metadata role | Original 100 | Selected 20 |
|---|---:|---:|
| Backend Developer | 11 | 2 |
| Researcher | 17 | 4 |
| Product Manager | 10 | 2 |
| Logistics Manager | 30 | 6 |
| Operations Manager | 32 | 6 |

## Difficulty coverage

| Difficulty | Original 100 | Selected 20 |
|---|---:|---:|
| Easy | 14 | 3 |
| Medium | 54 | 11 |
| Hard | 32 | 6 |

## Retained tasks

| ID | Task | Role | Difficulty | Selection reason |
|---:|---|---|---|---|
| [3](task_lite_clean_en/3/metadata.json) | Dependency inventory | Backend Developer | medium | Extract and deduplicate dependencies across 37 JSON, XML and Markdown files. |
| [23](task_lite_clean_en/23/metadata.json) | Inventory anomaly analysis | Logistics Manager | hard | Join stocktaking, inventory and movement logs; explain discrepancies. |
| [44](task_lite_clean_en/44/metadata.json) | Development dashboard | Product Manager | medium | Combine 120 development tasks from spreadsheets into an HTML dashboard. |
| [83](task_lite_clean_en/83/metadata.json) | Employee conduct handbook | Logistics Manager | easy | Combine policy fragments into a complete legacy Word document. |
| [108](task_lite_clean_en/108/metadata.json) | Regional sales analysis | Operations Manager | medium | Join regional CSV data with JSON catalogs; calculate grouped sales and profit. |
| [115](task_lite_clean_en/115/metadata.json) | Paper deduplication | Researcher | easy | Organize PDF papers and document duplicate removal. |
| [124](task_lite_clean_en/124/metadata.json) | Screenshot-to-paper lookup | Researcher | hard | Use screenshots to identify a PDF paper and extract its abstract. |
| [137](task_lite_clean_en/137/metadata.json) | Partner agreement extraction | Operations Manager | medium | Find and compare structured information across 40 partner documents. |
| [143](task_lite_clean_en/143/metadata.json) | Social media performance | Operations Manager | hard | Analyze a large collection of JSON records and compare platforms and content. |
| [152](task_lite_clean_en/152/metadata.json) | Visual icon organization | Researcher | hard | Recognize image contents, rename the files and organize PNG assets. |
| [154](task_lite_clean_en/154/metadata.json) | Workspace template organization | Operations Manager | easy | Classify and move files into six workflow folders with an operation log. |
| [159](task_lite_clean_en/159/metadata.json) | Spreadsheet repair | Operations Manager | hard | Reconcile a spreadsheet against 60 source plans and correct missing or wrong values. |
| [274](task_lite_clean_en/274/metadata.json) | Manufacturing payroll and quality | Logistics Manager | medium | Join multi-sheet production, quality and employee data; calculate pay and write DOCX. |
| [286](task_lite_clean_en/286/metadata.json) | Integration-test refactoring | Backend Developer | medium | Refactor five Java test files into a base class and differentiated test suites. |
| [314](task_lite_clean_en/314/metadata.json) | Meeting-action traceability | Logistics Manager | medium | Trace chronological metrics, corrective actions and decisions into two PDFs. |
| [328](task_lite_clean_en/328/metadata.json) | Recruitment briefing | Logistics Manager | medium | Combine PPTX and DOCX sources into a department-specific CSV briefing. |
| [337](task_lite_clean_en/337/metadata.json) | Attendance and performance reconciliation | Logistics Manager | medium | Link legacy DOC/XLS and XLSX sources with attendance and payroll rules. |
| [346](task_lite_clean_en/346/metadata.json) | Asset lifecycle management | Operations Manager | medium | Reconcile asset disposal, update the ledger and summarize overdue items. |
| [363](task_lite_clean_en/363/metadata.json) | LLM memory literature review | Researcher | medium | Read four research PDFs, compare their findings and produce a cited PDF review. |
| [386](task_lite_clean_en/386/metadata.json) | Strategic decision package | Product Manager | hard | Combine transcripts, surveys and business data into PPTX, XLSX and a lineage JSON graph. |

## Capability coverage

A task may carry multiple capability labels.

| Capability label | Tasks |
|---|---:|
| Heterogeneous File Understanding | 10 |
| Lineage Tracing | 7 |
| Result-Providing Files Utilization | 10 |
| Semantic Content Relations Understanding | 15 |
| Task-Providing File Utilization | 14 |
| Workspace Exploration | 12 |

## Files and evaluation

- `task_lite_clean_en/<original_id>/metadata.json`: original English task and scoring rubrics.
- `task_lite_clean_en/<original_id>/data/`: retained task input files.
- `task_lite_clean_en_metadata_table.csv`: exactly the same 20 tasks, with the original columns.
- `assets/`: illustrations from the upstream release; these describe the original benchmark.

Output extensions covered: `.csv`, `.doc`, `.docx`, `.html`, `.json`, `.md`, `.pdf`, `.png`, `.pptx`, `.txt`, `.xlsx`.

Use each task's `data_manifest` to map stored filenames to the filenames referenced by its prompt. Treat `task_diff` and `tested_capabilities` as upstream annotations. Task 386 includes ASR transcripts in the supplied files; the retained snapshot does not include the audio recordings mentioned in its prompt.

Setup and evaluation guidance: [official Workspace-Bench repository](https://github.com/OpenDataBox/Workspace-Bench).

## Source and history

- Source dataset: [Workspace-Bench-Lite](https://huggingface.co/datasets/Workspace-Bench/Workspace-Bench-Lite).
- Original benchmark: [Workspace-Bench](https://github.com/OpenDataBox/Workspace-Bench).
- Source snapshot before this reduction: [`638aa483aabbf57384d4f4bab634e60cba87df92`](https://github.com/argc0112/workbench/tree/638aa483aabbf57384d4f4bab634e60cba87df92/scratch/Workspace-Bench-Lite).
- 2026-12-16: retained the selected 20 English tasks; removed the other 80 task folders and filtered the metadata table. The Chinese split was removed earlier.

## Citation

If you use Workspace-Bench-Lite in your research, please cite the Workspace-Bench paper:

```bibtex
@misc{tang2026workspacebench10benchmarkingai,
  title={Workspace-Bench 1.0: Benchmarking AI Agents on Workspace Tasks with Large-Scale File Dependencies},
  author={Zirui Tang and Xuanhe Zhou and Yumou Liu and Linchun Li and Weizheng Wang and Hongzhang Huang and Jun Zhou and Jiachen Song and Shaoli Yu and Jinqi Wang and Zihang Zhou and Hongyi Zhou and Yuting Lv and Jinyang Li and Jiashuo Liu and Ruoyu Chen and Chunwei Liu and GuoLiang Li and Jihua Kang and Fan Wu},
  year={2026},
  eprint={2605.03596},
  archivePrefix={arXiv},
  primaryClass={cs.AI},
  url={https://arxiv.org/abs/2605.03596}
}
```
