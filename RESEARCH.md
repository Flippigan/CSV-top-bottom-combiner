# Research: CSV Combiner/Joiner Tool

## Problem Statement
The goal is to create a standalone Windows executable (`.exe`) that accepts up to 6 CSV files and "combines (joins)" them.
The context suggests these files represent survey data ("Top" and "Bottom" measurements), likely matching on a unique identifier (UPN).

## Data Analysis
Examined files:
- `Finn_INV 21-Z02-S03_B.csv` (Bottom)
- `Finn_INV-21-Z-02-S03_T.csv` (Top)

**Schema:**
- `UPN`: Unique Point Number (Integer/String) - **Key Candidate**
- `N_Y`: Northing (Float)
- `E_X`: Easting (Float)
- `Elv_Z`: Elevation (Float) - **Primary Variable of Interest**
- `Source`: Filename/Source (String)
- `Date_Scanned`: Date

**Observation:**
- `UPN` 2172 exists in both files with different `Elv_Z` and slightly varying `N_Y`/`E_X`.
- "Join" likely implies merging these rows into a single row per `UPN` to compare Top vs Bottom, or simply aggregating them into a master list.

## Proposed Solution Design

### 1. Technology Stack
- **Language:** Python
- **Data Processing:** `pandas` (robust handling of CSVs, merges, and joins)
- **GUI Framework:** `tkinter` (Standard library, lightweight, perfect for simple file selection dialogs).
- **Distribution:** `PyInstaller` (To bundle Python + Pandas + Script into a single `.exe`).

### 2. User Experience (UX)
Since the user requested a `.exe`, they likely want a "double-click to run" experience.
**Workflow:**
1.  User launches `CombineTool.exe`.
2.  A file selection window opens allowing selection of multiple CSV files (Limit 6).
3.  User confirms selection.
4.  Program processes data.
5.  Program asks where to save the Result CSV.
6.  Success message.

### 3. Core Logic (The "Join")
Given the ambiguity of "combine (join)" vs "concatenate", and the specific "Top/Bottom" context, the tool should likely perform an **Outer Join** on the `UPN` column.

**Algorithm:**
1.  Initialize an empty list of DataFrames.
2.  Iterate through selected files:
    -   Read CSV.
    -   Clean column names (strip whitespace).
    -   Identify Key Column (`UPN`).
    -   Add a suffix to value columns (like `Elv_Z`) based on the filename or a "Top/Bottom" detection logic, OR simply suffix with `_1`, `_2`, etc. to avoid collisions.
3.  **Merge Strategy:**
    -   Start with the first dataframe.
    -   For each subsequent dataframe, merge it with the result on `UPN`.
    -   `how='outer'` ensures no data is lost if a point exists in one file but not others.
4.  **Output:**
    -   A single CSV file containing one row per unique `UPN`.
    -   Columns will include `UPN`, followed by the attributes from each file (e.g., `Elv_Z_File1`, `Elv_Z_File2`).

### 4. Implementation Steps (Mental Draft)
1.  **Environment Setup:** Create virtual env, install `pandas`, `pyinstaller`.
2.  **Prototype Script:** Write `combiner.py` that implements the logic above.
    -   Hardcode paths first for testing.
    -   Implement `tkinter` file dialogs.
3.  **Testing:** Run against provided data (`Data/` folder). Verify `UPN` matching works.
4.  **Build:** Use `pyinstaller --onefile --noconsole combiner.py`.
5.  **Deliver:** The exe file.

## Alternative Interpretation: Concatenation
If the user simply wants to stack files (e.g., merging daily logs), `pd.concat` is used.
*Decision:* Given "Top + Bottom" implies a relationship between the two files for the same points, **Merge (Join)** is the correct technical approach. I will implement a Merge on `UPN`.

## Handling "Up to 6 Files"
The merge logic must be iterative.
`merged_df = df1`
`for df in other_dfs: merged_df = merged_df.merge(df, on='UPN', how='outer', suffixes=('', '_next'))`
*Refinement:* Pandas `merge` only handles 2 DFs at a time. We will loop. To handle suffixes cleanly, we might rename columns *before* merging (e.g., `Elv_Z` -> `Elv_Z_filename`).

## File Output
`Combined_Result_[Timestamp].csv`

