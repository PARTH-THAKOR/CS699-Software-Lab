#!/bin/zsh

project_directory="../Assignment2"

if [ -d "$project_directory" ]
then
    echo "$project_directory exists"

    echo "total number of files"
    find "$project_directory" -type f | wc -l

    echo "total disk usage"
    du -sh "$project_directory"

    echo "all files sorted by modification time"
    ls -lt "$project_directory"

    echo "Analysis Completed"
else 
    echo "$project_directory not exists"
fi