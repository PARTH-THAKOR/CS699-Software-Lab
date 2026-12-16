#!/bin/zsh

file="./students.csv"

if [ -f "$file" ]
then
    echo "$file exists"

    echo "total number of lines"
    wc -l "$file"

    echo "number of students belonging to the CSE department"
    grep -c "CSE" "$file"

    echo "number of students belonging to the EE department."
    grep -c "EE" "$file"

    echo "Analysis Completed"
else 
    echo "$file not exists"
    exit 1
fi