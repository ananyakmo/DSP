# University Management System

**Efficient University Management Using Data Structures and Algorithms in Python**

---

## 1. Project Overview

This is a University Management System that manages Students, Faculty,
Courses, Marks, Attendance, Timetables, and Service Requests.

**This is not merely a CRUD application.** Every module is built on top
of a manually implemented data structure or algorithm chosen because
it genuinely fits the operation it supports — a Dictionary for direct
ID lookup, a BST for ordered search, a Graph for prerequisite
relationships, a Stack for undo, a Queue and a Priority Queue for two
different kinds of request fairness, and four sorting algorithms used
interchangeably across every ranking/report feature.

The application is a Python console (CLI) system — there is no web
frontend, GUI framework, or database. Data is held in memory for the
duration of a run.

## 2. Project Objectives

- Apply core Python data structures to a real, multi-module problem.
- Implement Stack, Queue, Priority Queue, Singly Linked List, Binary
  Search Tree, and Graph entirely from scratch (no library stand-ins).
- Implement Linear Search, Binary Search, Bubble/Selection/Insertion/
  Merge Sort from scratch, with honest, verified complexity.
- Integrate those structures into real university operations: undo,
  fair queuing, urgent-request prioritization, ordered ID search,
  course prerequisite chains, and sortable reports.
- Keep every data structure synchronized across the modules that
  share it (e.g. Dictionary + List + BST all referencing the same
  Student object).
- Provide a dedicated, interactive DSA Lab that demonstrates every
  structure/algorithm against live project data.

## 3. Key Features

**Academic Management**
- Student Management (add/update/delete/search/sort/statistics,
  `app/services/student_manager.py`)
- Faculty & Course Management, including prerequisites and enrollment
  (`course_manager.py`, `faculty_manager.py`)
- Marks Management with grading scale and ranking
  (`marks_manager.py`)
- Attendance Management with chronological history and eligibility
  (`attendance_manager.py`)
- Timetable Management with conflict detection
  (`timetable_manager.py`)

**Service Management**
- Request submission, routing to Queue or Priority Queue by priority
- Request status workflow and cancellation
- Undo for add/update/delete across Students, Marks, Attendance,
  Timetable entries, and Requests
  (`request_manager.py`, `undo_manager.py`)

**DSA Laboratory**
- Live, interactive demonstrations of List, Dictionary, Set, Linked
  List, Stack, Queue, Priority Queue, BST, and Graph, plus Searching
  and Sorting algorithms, all against real or representative project
  data (`app/services/dsa_lab.py`)

**Dashboard**
- Live statistics (students, faculty, courses, pending requests,
  average attendance/marks, timetable entries) computed from the
  actual managers, never hard-coded (`app/services/dashboard.py`)

## 4. Data Structures Used

| Data Structure | Principle | Project Usage | Key Operations | Complexity |
|---|---|---|---|---|
| List (`UniversityList`) | Ordered, index-accessible, duplicates allowed | Student/course/faculty/timetable collections | add, get, remove, update | Access O(1), append O(1) amortized, search O(n) |
| Dictionary (`KeyValueDirectory`/`StudentDirectory`) | Hash-table key→value map | ID-based lookup across every module | insert, get, remove, contains | Average O(1) |
| Set (`UniversitySet`) | Unique elements, no order | Departments, enrollment membership, overlap checks | add, contains, union, intersection | Average O(1) membership |
| Singly Linked List (`SinglyLinkedList`) | Node chain, `next`-linked | Academic history, attendance history, request lifecycle | insert_at_end, search, reverse | Insert at end O(1), search O(n) |
| Stack (`Stack`) | LIFO | Undo for Student/Marks/Attendance/Timetable/Request ops | push, pop, peek | O(1) |
| Queue (`Queue`, deque-backed) | FIFO | Normal (Medium/Low) service requests | enqueue, dequeue, peek | O(1) |
| Priority Queue (`PriorityQueue`, heapq-backed min-heap) | Priority-first, FIFO among ties | Urgent (Critical/High) requests | enqueue, dequeue, peek | O(log n) enqueue/dequeue, O(1) peek |
| Binary Search Tree (`BinarySearchTree`) | Ordered binary tree | Student ID organization/search | insert, search, delete, inorder | Average O(log n), worst O(n) (unbalanced) |
| Graph (`Graph`, directed adjacency list) | Vertices + directed edges | Course prerequisites, timetable conflict graph | add_edge, bfs, dfs, has_cycle | O(V+E) for BFS/DFS/cycle check |

## 5. How Data Structures Power the University System

- **List** → every student/course/faculty/timetable collection the
  rest of the system iterates, sorts, and reports from.
- **Dictionary** → the authoritative O(1)-average lookup for every ID
  (student, course, faculty, mark, timetable entry, request).
- **Set** → unique departments, enrolled-student membership (which
  also makes duplicate enrollment impossible by construction).
- **Linked List** → chronological history: a student's academic
  record, a student's per-course attendance log, a request's
  lifecycle trace.
- **Stack** → undo, across five different modules, all sharing the
  same `UndoManager`/`Stack` pattern.
- **Queue** → routine service requests, processed fairly in the order
  they arrived.
- **Priority Queue** → urgent requests, where severity must override
  arrival time.
- **BST** → a second, ordered way to organize and search Student IDs,
  whose inorder traversal yields a sorted directory for free.
- **Graph** → course prerequisite chains (directed, cycle-checked) and
  the timetable's conflict graph.
- **Searching** → Linear Search (any data) and Binary Search (sorted
  data only) used throughout Student/Course/Faculty/Marks/Attendance/
  Timetable/Request search.
- **Sorting** → Bubble/Selection/Insertion/Merge Sort, selectable by
  the caller, driving every ranking and report in the project.

## 6. Algorithms Used

**Searching** (`app/algorithms/linear_search.py`, `binary_search.py`)
| Algorithm | Purpose | Requires Sorted Data | Complexity |
|---|---|---|---|
| Linear Search | Sequential scan | No | O(n) |
| Binary Search | Halve a sorted range each step | Yes | O(log n) |

**Sorting** (`bubble_sort.py`, `selection_sort.py`, `insertion_sort.py`, `merge_sort.py`)
| Algorithm | Idea | Best | Average | Worst | Space |
|---|---|---|---|---|---|
| Bubble Sort | Swap adjacent out-of-order pairs; early-stop on a clean pass | O(n) | O(n²) | O(n²) | O(1) |
| Selection Sort | Repeatedly select the minimum of the unsorted remainder | O(n²) | O(n²) | O(n²) | O(1) |
| Insertion Sort | Insert each element into the sorted prefix | O(n) | O(n²) | O(n²) | O(1) |
| Merge Sort | Divide, recursively sort, merge | O(n log n) | O(n log n) | O(n log n) | O(n) |

All four accept a `key` function and `reverse` flag, and always return
a new list — the input is never mutated, and none of them use Python's
`sorted()`/`.sort()` internally.

## 7. Complexity Analysis

| Structure/Algorithm | Best | Average | Worst | Space |
|---|---|---|---|---|
| List access by index | O(1) | O(1) | O(1) | — |
| List search by value | O(1) | O(n) | O(n) | — |
| Dictionary lookup | O(1) | O(1) | O(n)* | — |
| Set membership | O(1) | O(1) | O(n)* | — |
| Linked List search | O(1) | O(n) | O(n) | — |
| Stack push/pop | O(1) | O(1) | O(1) | — |
| Queue enqueue/dequeue | O(1) | O(1) | O(1) | — |
| Priority Queue enqueue/dequeue | O(log n) | O(log n) | O(log n) | — |
| BST search | O(1) | O(log n) | O(n) (skewed) | — |
| Graph BFS/DFS | O(V+E) | O(V+E) | O(V+E) | O(V) |
| Linear Search | O(1) | O(n) | O(n) | O(1) |
| Binary Search | O(1) | O(log n) | O(log n) | O(1) |
| Bubble/Selection/Insertion Sort | O(n) or O(n²) | O(n²) | O(n²) | O(1) |
| Merge Sort | O(n log n) | O(n log n) | O(n log n) | O(n) |

*Worst case for Dictionary/Set is a rare hash-collision scenario, not
something the project's normal operation triggers.

Quick reference: **O(1)** constant, independent of size — **O(log n)**
grows by one step each time size doubles — **O(n)** grows directly
with size — **O(n log n)** slightly worse than linear — **O(n²)**
grows with the square of size, the costliest here.

## 8. Project Architecture

```
USER (console input)
      ↓
CONSOLE UI  (app/services/*_console.py, app_shell.py)
      ↓
MANAGEMENT MODULES  (StudentManager, CourseManager, FacultyManager,
                      MarksManager, AttendanceManager,
                      TimetableManager, RequestManager, DSALab)
      ↓
DATA STRUCTURES  (app/data_structures/*)
      ↓
ALGORITHMS  (app/algorithms/*)
      ↓
IN-MEMORY UNIVERSITY DATA  (app/models/*)
```

Each layer only talks to the layer directly below it — console modules
never touch a data structure directly, and managers never reimplement
one.

## 9. Project Folder Structure

```
university_management_system/
├── main.py                       (Step 1 welcome window — see Known Limitations)
├── requirements.txt
├── README.md
├── docs/
│   ├── PROJECT_DOCUMENTATION.md
│   └── VIVA_PREPARATION.md
├── app/
│   ├── config.py
│   ├── ui/
│   │   └── welcome_window.py
│   ├── models/                   Student, Faculty, Course, Department,
│   │                              AcademicRecord, AttendanceRecord,
│   │                              ServiceRequest, TimetableEntry,
│   │                              Action, MarkRecord, AttendanceEntry,
│   │                              ScheduleEntry
│   ├── data_structures/          university_list.py, university_dict.py,
│   │                              university_set.py, node.py,
│   │                              singly_linked_list.py, academic_history.py,
│   │                              notification_history.py, stack.py,
│   │                              queue.py, priority_queue.py, bst_node.py,
│   │                              binary_search_tree.py, graph.py
│   ├── algorithms/                linear_search.py, binary_search.py,
│   │                              bubble_sort.py, selection_sort.py,
│   │                              insertion_sort.py, merge_sort.py,
│   │                              search_result.py, sort_result.py
│   └── services/                  student_manager.py, course_manager.py,
│                                  faculty_manager.py, marks_manager.py,
│                                  attendance_manager.py, timetable_manager.py,
│                                  request_manager.py, undo_manager.py,
│                                  course_prerequisite_manager.py, dsa_lab.py,
│                                  app_context.py, dashboard.py, app_shell.py,
│                                  console_style.py, *_console.py, *_demo.py
└── tests/                         test_models.py, test_step3..test_step18
```

## 10. Module Description

| Module | Purpose | DSA/Algorithm Used |
|---|---|---|
| Student Management | CRUD, search, sort, statistics, academic history, undo | Dictionary, List, Set, BST, Linked List, Stack, Linear/Binary Search, all four sorts |
| Faculty & Course Management | CRUD, prerequisites, enrollment, assignment | Dictionary, List, Set, Graph (prereqs) |
| Marks | Per-assessment records, grading, ranking | Dictionary, List, ranking via sorting algorithms |
| Attendance | Chronological records, eligibility | Dictionary, Singly Linked List |
| Timetable | Scheduling, conflict detection | Dictionary, List, Set (per-day), Graph (conflict graph) |
| Request Management | Submission, routing, processing, undo | Dictionary (authoritative store), Queue, Priority Queue, Linked List (history), Stack (undo) |
| Dashboard | Live summary statistics | Reads from all managers above |
| DSA Demonstration | Interactive, live demos of every structure/algorithm | All of the above, directly |

## 11. Request Processing System

```
Normal request  → Queue (deque-backed)        → FIFO processing
Urgent request  → Priority Queue (heapq-backed min-heap) → priority-first processing
Any operation   → Stack (via UndoManager)      → undo reverses most-recent-first
Lookup          → Dictionary (requests_by_id)  → O(1) average retrieval
History         → Singly Linked List           → chronological lifecycle trace
```

Each request is stored exactly once, in the Dictionary; the Queue and
Priority Queue hold only its ID, so cancelling a request can never
leave two conflicting copies of its data — `process_next_request()`/
`process_urgent_request()` check the authoritative status at pop-time
and skip anything no longer `Pending` (lazy deletion).

## 12. Course Prerequisite Graph

A directed graph where an edge `A → B` means "A is a prerequisite for
B." Vertices are course IDs; edges are added via
`CoursePrerequisiteManager.add_prerequisite()`, which rejects
self-prerequisites, duplicate edges, and anything that would create a
cycle (checked via DFS before the edge is added — `Graph.would_create_cycle()`).
BFS (`Graph.bfs()`) powers `show_learning_path()`; DFS (`Graph.dfs()`)
powers the explicit cycle check.

## 13. Searching

- **Linear Search**: checks elements sequentially; works on any data,
  sorted or not; O(n).
- **Binary Search**: repeatedly halves a sorted range; O(log n); used
  throughout the project only after explicitly confirming/producing
  sorted data (never applied to unsorted input, and never sorts
  silently inside itself, so the requirement stays visible to callers).

Binary Search requires sorted data because its correctness depends on
comparing against a middle element and discarding one whole half —
that logic is only valid if everything on each side is guaranteed
smaller/larger, which only holds for sorted data.

## 14. Sorting

Bubble, Selection, Insertion, and Merge Sort were each implemented
from scratch — rather than relying solely on `sorted()` — specifically
to demonstrate and compare their actual behavior: Bubble/Insertion
adapt to already-sorted data and finish faster; Selection Sort's cost
is constant regardless of input order; Merge Sort guarantees O(n log n)
regardless of input shape, at the cost of O(n) extra space. All four
are genuinely interchangeable in every ranking feature in the project
via a shared `key`/`reverse` interface.

## 15. Technologies Used

| Category | Technology |
|---|---|
| Programming Language | Python 3.9+ |
| Interface | Console / CLI (`input()`/`print()`) |
| Storage | In-memory (no database) |
| Libraries | Python standard library only (`collections.deque`, `heapq`, `dataclasses`, `re`, `datetime`) |
| Testing | `unittest` (standard library) |
| Version Control | Git (if applicable to your submission) |

No frontend framework, backend framework, or database is used.

## 16. Installation / Setup

```
python -m venv venv
venv\Scripts\activate          (Windows)
source venv/bin/activate       (macOS/Linux)
pip install -r requirements.txt
```

**To run the full, functional system:**
```
python -m app.services.app_shell
```

See "Known Limitations" below — `python main.py` currently opens only
the Step 1 welcome screen, not the full system.

## 17. Usage Guide

From the main menu (`app_shell.py`):
- **Dashboard** — live statistics, request summary, today's timetable.
- **Students / Faculty / Courses** — add, view, update, delete,
  search, sort, enroll, assign.
- **Marks & Attendance** — record marks, mark attendance, view
  reports, check eligibility.
- **Timetable** — add entries, check conflicts, view by day/faculty/
  room, generate the weekly report.
- **Requests** — submit, process (normal or urgent), search, sort,
  view statistics.
- **Data Structures & Algorithms Lab** — pick any structure or
  algorithm to see a live, explained demonstration.
- **Quick Actions** — shortcuts into the same menus above.

## 18. Testing

Each step (Step 3 through Step 18) has its own `unittest` suite under
`tests/`, and all of them pass as of the last run recorded in this
conversation:
```
python -m unittest discover -s tests -v
```
This covers CRUD operations, validation, data-structure-specific
behavior (LIFO/FIFO ordering, cycle detection, BST deletion cases,
stability of sorts), undo/redo consistency, and several end-to-end
integration scenarios per module.

**Honest status**: this is per-step unit testing accumulated across
development, not a separate, dedicated final regression pass (no
"Step 19" testing session actually occurred in this project's build
history, despite being listed as complete). No known blocking issues
remain in the tests that do exist. A final full-suite run before
submission is recommended.

## 19. Edge Cases Handled

Empty Stack/Queue/BST/Graph/Linked List operations (no crash, return
`None`/raise a controlled exception); duplicate student/course/
faculty/request IDs rejected; missing-record lookups return `None`
rather than raising; invalid marks (negative, over maximum) rejected;
timetable faculty/room/section conflicts detected and rejected before
being saved; duplicate/self/cyclic prerequisites rejected; invalid
request status transitions rejected; cancelled requests are never
processed even if still sitting in a queue (lazy deletion).

## 20. Screenshots

> **TODO before submission** — capture and add these, then update the
> paths below. No screenshot files currently exist in this project.

- Dashboard — `screenshots/dashboard.png`
- Student Management — `screenshots/students.png`
- Request Management — `screenshots/requests.png`
- DSA Lab — `screenshots/dsa-lab.png`

## 21. Learning Outcomes

Practical implementation of nine data structures and six algorithms
from scratch; honest complexity analysis distinguishing best/average/
worst case; synchronizing one logical record across multiple
structures (Dictionary + List + BST) without drift; choosing the
right structure per problem rather than one structure for everything;
building a layered architecture where UI, business logic, and data
structures stay cleanly separated; writing and maintaining a growing
`unittest` suite across 16+ incremental steps.

## 22. Future Scope

- Persistent storage (file-based or database)
- A graphical or web interface
- Role-based authentication
- Automated final/regression test suite (the gap noted in Testing)
- Self-balancing BST (AVL/Red-Black) to remove the worst-case O(n) risk
- Topological sort for a complete, guaranteed-valid course ordering

These are explicitly future scope — none of them exist in the current
project.

## 23. Author / Academic Information

```
Student:        [Your Name]
Course:         BCA
Specialization: AIML
Subject:        Data Structures with Python
Project:        University Management System
```

## Known Limitations

- `main.py` currently only opens the Step 1 CustomTkinter welcome
  window and is not wired to the functional system built in later
  steps. Run `python -m app.services.app_shell` for the real
  application. (Connecting the two is a one-line change if you'd like
  it made before submission — ask and it will be done as its own,
  explicit step.)
- No persistence: all data is lost when the program exits.
- The BST does not self-balance, so worst-case search is O(n) under
  adversarial insertion order (documented honestly in Step 8).

---
University Management System • Built with Python Data Structures & Algorithms