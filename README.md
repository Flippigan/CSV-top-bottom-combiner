# CSV Combine Tool

This tool combines multiple survey CSV files by stacking them vertically (Concatenation) and sorting them by `UPN`.
This ensures that data for the same `UPN` from different files (e.g., Top and Bottom) appear next to each other.

## Features
-   Accepts up to 6 CSV files.
-   Stacks files vertically (concatenation).
-   Sorts the result by `UPN`.
-   Outputs a single `Combined_Result.csv`.

## How to Download the Windows Executable (.exe)

This project uses **GitHub Actions** to automatically build the Windows `.exe` file whenever code is pushed.

1.  Go to the **Actions** tab in this GitHub repository.
2.  Click on the most recent workflow run.
3.  Scroll down to the **Artifacts** section.
4.  Click on **CombineTool-Windows** to download a zip file containing `CombineTool.exe`.

## Manual Build (Optional)

If you need to build it locally on Windows:
1.  Install Python.
2.  `pip install -r requirements.txt`
3.  `pyinstaller --onefile --noconsole --name CombineTool combiner.py`
4.  The executable will be in the `dist/` folder.