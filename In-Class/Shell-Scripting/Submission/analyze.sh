#!/bin/bash

file="$1"

if [ -f $file ]; then
    echo "file exists"

else 
    echo "file no exists"
    exit 1
fi

echo "no of lines in this file"
cat $file | wc -l

echo "no of students in CSE department"
awk -F, '$2 == "CSE"' $file

echo "no of students in EE department"
awk -F, '$2 == "EE"' $file

echo "Analysis Completed"