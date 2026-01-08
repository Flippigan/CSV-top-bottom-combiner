import pandas as pd
import sys
import os
import argparse
# tkinter imports are handled inside launch_gui or wrapped to prevent CLI crash on systems without tk

def process_files(file_paths):
    if not file_paths:
        print("No files selected.")
        return

    if len(file_paths) > 6:
        msg = "Please select up to 6 files only."
        print(msg)
        if not sys.argv[1:]: # Only show GUI message if not CLI
             try:
                 from tkinter import messagebox
                 messagebox.showerror("Error", msg)
             except:
                 pass
        return

    print(f"Processing {len(file_paths)} files...")
    
    dfs = []
    
    # Read all files
    for fp in file_paths:
        try:
            # Detect filename for suffix
            base_name = os.path.basename(fp)
            name_no_ext = os.path.splitext(base_name)[0]
            
            # Simple cleanup of name for column suffix
            # e.g., "Finn_INV 21-Z02-S03_B" -> "_B" or full name if complex
            suffix = f"_{name_no_ext}"
            
            df = pd.read_csv(fp)
            
            # Strip whitespace from headers
            df.columns = df.columns.str.strip()
            
            # Identify Key Column
            # We assume 'UPN' is the key based on research
            if 'UPN' not in df.columns:
                # Try case insensitive search
                cols_upper = {c.upper(): c for c in df.columns}
                if 'UPN' in cols_upper:
                    df.rename(columns={cols_upper['UPN']: 'UPN'}, inplace=True)
                else:
                    msg = f"Column 'UPN' not found in {base_name}"
                    print(msg)
                    if not sys.argv[1:]:
                        try:
                            from tkinter import messagebox
                            messagebox.showerror("Error", msg)
                        except:
                            pass
                    return

            # Rename value columns to include source info, except UPN
            # This prevents collisions and identifies data source
            rename_map = {c: f"{c}{suffix}" for c in df.columns if c != 'UPN'}
            df.rename(columns=rename_map, inplace=True)
            
            dfs.append(df)
            
        except Exception as e:
            msg = f"Error reading {fp}: {str(e)}"
            print(msg)
            if not sys.argv[1:]:
                try:
                    from tkinter import messagebox
                    messagebox.showerror("Error", msg)
                except:
                    pass
            return

    if not dfs:
        return

    # Merge Logic
    # Start with the first DF
    final_df = dfs[0]
    
    for i in range(1, len(dfs)):
        # Outer merge on UPN to keep all data
        final_df = pd.merge(final_df, dfs[i], on='UPN', how='outer')

    # Output
    # Create output path. Defaults to directory of first file.
    first_dir = os.path.dirname(file_paths[0])
    output_path = os.path.join(first_dir, "Combined_Result.csv")
    
    # If file exists, append number
    counter = 1
    while os.path.exists(output_path):
        output_path = os.path.join(first_dir, f"Combined_Result_{counter}.csv")
        counter += 1
        
    try:
        final_df.to_csv(output_path, index=False)
        msg = f"Successfully combined files!\nSaved to: {output_path}"
        print(msg)
        if not sys.argv[1:]:
             try:
                 from tkinter import messagebox
                 messagebox.showinfo("Success", msg)
             except:
                 pass
    except Exception as e:
        msg = f"Error saving file: {str(e)}"
        print(msg)
        if not sys.argv[1:]:
             try:
                 from tkinter import messagebox
                 messagebox.showerror("Error", msg)
             except:
                 pass

def launch_gui():
    try:
        import tkinter as tk
        from tkinter import filedialog, messagebox
    except ImportError:
        print("Error: tkinter is not installed. Cannot launch GUI.")
        return

    root = tk.Tk()
    root.withdraw() # Hide main window
    
    # Prompt for files
    file_paths = filedialog.askopenfilenames(
        title="Select up to 6 CSV files to combine",
        filetypes=[("CSV Files", "*.csv")]
    )
    
    if file_paths:
        process_files(file_paths)
    else:
        print("No files selected.")

def main():
    parser = argparse.ArgumentParser(description="Combine up to 6 CSV files based on UPN.")
    parser.add_argument('files', metavar='F', type=str, nargs='*', help='CSV files to combine')
    args = parser.parse_args()
    
    if args.files:
        # CLI Mode
        process_files(args.files)
    else:
        # GUI Mode
        launch_gui()

if __name__ == "__main__":
    main()
