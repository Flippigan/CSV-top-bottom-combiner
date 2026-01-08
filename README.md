# CSV Combine Tool

This tool combines (joins) multiple survey CSV files based on a unique 'UPN' identifier. It is designed to merge "Top" and "Bottom" survey data into a single row for analysis.

## Features
-   Accepts up to 6 CSV files.
-   Outer joins data on the `UPN` column.
-   Automatically suffixes columns with the source filename to avoid collisions.
-   Outputs a single `Combined_Result.csv`.

## How to Download the Windows Executable (.exe)

This project uses **GitHub Actions** to automatically build the Windows `.exe` file whenever code is pushed.

1.  Go to the **Actions** tab in this GitHub repository.
2.  Click on the most recent workflow run (usually named "Build Windows Exe" or matching your commit message).
3.  Scroll down to the **Artifacts** section.
4.  Click on **CombineTool-Windows** to download a zip file containing `CombineTool.exe`.

## Manual Build (Optional)

If you need to build it locally on Windows:
1.  Install Python.
2.  `pip install -r requirements.txt`
3.  `pyinstaller --onefile --noconsole --name CombineTool combiner.py`
4.  The executable will be in the `dist/` folder.
