import sys
from pathlib import Path
import pandas as pd


file = Path(sys.argv[1])

if file.is_file():
    print(f"{file} exists")

    df = pd.read_csv(file)
    print("Total no of lines: ",len(df))
    
    print("No of students in CSE department: ", len(df[df["Department"] == "CSE"]))
    print("No of students in EE department: ", len(df[df["Department"] == "EE"]))

else:
    print(f"${file} not exists")

print("Analysis Completed")